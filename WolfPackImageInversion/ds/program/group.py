"""实验组：按 实验组.json 依次新建并一键跑完一批实验，不用人守着。

  双击 实验组.bat                              正式跑（API key 读 key.txt 或环境变量 DEEPSEEK_API_KEY）
  python -I -X utf8 group.py --mock               模拟模式：不调用 API、不花钱，数据放在 data_mock
  python -I -X utf8 group.py --plan=别的.json     用别的计划文件

同一个进程里同时开着控制台网页（http://127.0.0.1:8765），只能看进度、点“停止”，不能新建或运行。
控制台窗口（启动.bat）和实验组窗口占同一个端口，所以两个不会同时开着，也就不会同时写同一场实验。

中途关掉窗口也没关系：再双击 实验组.bat 会接着跑。已跑完的场次跳过；跑到一半的那场从当前阶段继续，
已经交了的子代理不重跑（关窗口那一刻正在跑的会话会重跑，它们已经花掉的钱不会记进费用）。

每场跑完写一次 data/groups/<组名>.md（汇总表和日志）和 data/groups/<组名>.json（机器读的记录）。
"""
import os, sys, json, time, threading, datetime, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import app  # noqa: E402  设好数据目录（模拟模式用 data_mock）、读 key
engine = app.engine
MOCK = app.MOCK

PLAN = os.path.join(HERE, '实验组.json')
for a in sys.argv[1:]:
    if a.startswith('--plan='):
        PLAN = os.path.abspath(a.split('=', 1)[1])

FIXED_KEYS = ('model', 'effort', 'n', 'vision', 'persist', 'max_tool_calls', 'max_tokens')
WAITS = [120, 600, 1800]          # 一场出错后，等这么多秒再接着跑；三次都不行，实验组停下
if MOCK:
    WAITS = [0.2, 0.2, 0.2]


def local(t=None):
    return (t or datetime.datetime.now()).strftime('%m-%d %H:%M')


def say(text):
    print(f'[{local()}] {text}', flush=True)


# ---------------------------------------------------------------- 计划
def load_plan(path):
    with open(path, encoding='utf-8-sig') as f:
        p = json.load(f)
    need = ('组名', '题图组', '每格次数', '费用上限', '每场费用上限', '固定设置', '格')
    miss = [k for k in need if k not in p]
    if miss:
        raise ValueError('计划文件缺少：' + '、'.join(miss))
    g = int(p['题图组'])
    names = set()
    for c in p['格']:
        if c.get('mode') not in ('main', 'bonus'):
            raise ValueError(f"格 {c.get('名')} 的 mode 只能是 main 或 bonus")
        if c['mode'] == 'bonus' and g not in engine.BONUS:
            raise ValueError(f'第 {g} 组没有附加轮数据')
        if c['名'] in names:
            raise ValueError('格名重复：' + c['名'])
        names.add(c['名'])
    return p


def slots(p):
    """按“各格第 1 次 → 各格第 2 次 → …”排：中途停下时，各格的次数最多差 1。"""
    out = []
    for rep in range(1, int(p['每格次数']) + 1):
        for c in p['格']:
            out.append({'格': c['名'], '次': rep, 'mode': c['mode'], 'tools': bool(c['tools']),
                        'name': f"{p['组名']}-{c['名']}-{rep}"})
    return out


def cfg_of(p, sl):
    c = {k: v for k, v in p['固定设置'].items() if k in FIXED_KEYS}
    c['tools'] = sl['tools']
    return c


# ---------------------------------------------------------------- 记录
def gdir():
    d = engine.P('groups')
    os.makedirs(d, exist_ok=True)
    return d


def rec_path(p):
    return os.path.join(gdir(), p['组名'] + '.json')


def load_rec(p):
    try:
        with open(rec_path(p), encoding='utf-8') as f:
            return json.load(f)
    except OSError:
        return {'组名': p['组名'], 'created': engine.now(), 'runs': {}, 'log': [], 'status': '进行中'}


def save_rec(p, r):
    tmp = rec_path(p) + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False, indent=1)
    os.replace(tmp, rec_path(p))
    write_md(p, r)


def log(p, r, text):
    say(text)
    r['log'].append(f'[{engine.now()}] {text}')
    save_rec(p, r)


def run_info(name):
    """一场实验的结果摘要（实验不存在时返回 None）。"""
    if not os.path.exists(engine.sp(name)):
        return None
    s = engine.load(name)
    rounds = s.get('rounds') or []
    n_code = sum(a.get('n_code', 0) for rd in rounds for ph in (rd.get('agents') or {}).values() for a in ph.values())
    pipe = ((s.get('final') or {}).get('pipeline')) or [e['step'] for e in s['stack'][1:] if e.get('step')]
    return {'done': s['done'], 'exact': s.get('truth_exact'), 'cost': round(s.get('cost', 0), 4), 'rounds': len(rounds),
            'retractions': s.get('retractions', 0), 'abstain': sum(len(rd.get('abstain') or []) for rd in rounds),
            'n_code': n_code, 'where': f"第 {s['round']} 轮{s['phase']}阶段",
            'pipeline': ' → '.join(f"{e.get('op')}{json.dumps(e.get('p'), ensure_ascii=False)}" for e in pipe if e)}


def spent(p):
    return round(sum((run_info(sl['name']) or {}).get('cost', 0) for sl in slots(p)), 4)


def write_md(p, r):
    fx = p['固定设置']
    L = [f"# 实验组 {p['组名']}", '',
         f"题图第 {p['题图组']} 组。固定设置：模型 `{fx.get('model')}`，effort `{fx.get('effort')}`，子代理 {fx.get('n')} 个，"
         f"图片{'开' if fx.get('vision') else '关'}，{'整场一个会话' if fx.get('persist') else '每阶段新开会话'}，每阶段最多调用 python {fx.get('max_tool_calls')} 次。"
         f"附加轮的子代理都是新开的，不接以前的对话。",
         f"每格 {p['每格次数']} 次，按“各格第 1 次 → 各格第 2 次 → …”的顺序跑。费用上限：全组 ${p['费用上限']}，每场 ${p['每场费用上限']}。"
         + ('只在 DeepSeek 非高峰时段开新阶段（半价）。' if offpeak_on(p) else ''),
         f"开始：{r['created']}。状态：{r['status']}。累计费用：${spent(p):.2f}。", '']
    if p.get('备注'):
        L += [p['备注'], '']
    L += ['## 各格', '', '| 格 | 公开信息 | python | 跑完 | 逐像素复原 | 平均费用 |', '|---|---|---|---|---|---|']
    for c in p['格']:
        infos = [run_info(sl['name']) for sl in slots(p) if sl['格'] == c['名']]
        done = [x for x in infos if x and x['done']]
        ok = [x for x in done if x['exact']]
        avg = f"${sum(x['cost'] for x in done) / len(done):.2f}" if done else '—'
        L.append(f"| {c['名']} | {'原图、f1 f2 精确值、f3 f4 名字' if c['mode'] == 'bonus' else '无'} | {'开' if c['tools'] else '关'} "
                 f"| {len(done)}/{p['每格次数']} | {len(ok)}/{len(done)} | {avg} |")
    L += ['', '## 逐场', '', '| 顺序 | 格 | 次 | 实验名 | 状态 | 逐像素复原 | 轮数 | 撤回 | 弃权票 | python 调用 | 费用 | 开始 | 结束 | 最终管线（f1 → f4） |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for i, sl in enumerate(slots(p), 1):
        x = run_info(sl['name'])
        rr = r['runs'].get(sl['name'], {})
        if not x:
            L.append(f"| {i} | {sl['格']} | {sl['次']} | {sl['name']} | 未开始 | | | | | | | | | |")
            continue
        st = '已结束' if x['done'] else (rr.get('status') or '进行中') + f"（{x['where']}）"
        ex = '' if x['exact'] is None else ('成功' if x['exact'] else '失败')
        L.append(f"| {i} | {sl['格']} | {sl['次']} | {sl['name']} | {st} | {ex} | {x['rounds']} | {x['retractions']} | {x['abstain']} "
                 f"| {x['n_code']} | ${x['cost']:.2f} | {rr.get('start', '')} | {rr.get('end', '')} | `{x['pipeline']}` |")
    L += ['', '## 日志', ''] + [f'- {x}' for x in r['log']]
    with open(os.path.join(gdir(), p['组名'] + '.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- 运行
def status_line(p, r, i=None, sl=None, extra=''):
    ss = slots(p)
    infos = [run_info(x['name']) for x in ss]
    done = sum(1 for x in infos if x and x['done'])
    ok = sum(1 for x in infos if x and x['done'] and x['exact'])
    head = f"实验组 {p['组名']}：共 {len(ss)} 场，已跑完 {done} 场（逐像素复原 {ok} 场），累计 ${spent(p):.2f} / 上限 ${p['费用上限']}。"
    now_ = f"\n正在跑第 {i}/{len(ss)} 场：{sl['name']}。" if sl else ''
    return head + now_ + (('\n' + extra) if extra else '') + '\n这个窗口只用来看进度；“停止”按钮会让整个实验组停下。'


def next_offpeak():
    """高峰时段里：返回高峰结束的本地时间（datetime）；不在高峰：None。"""
    if not engine.deepseek.is_peak():
        return None
    t = time.time()
    for _ in range(7 * 24 * 60):          # 最多往后找一周
        t += 60 - t % 60
        if not engine.deepseek.is_peak(t):
            break
    return datetime.datetime.fromtimestamp(t)


def offpeak_on(p):
    """“只在非高峰跑”每次都从计划文件重新读：窗口开着时改 实验组.json，下一个阶段开始前就生效。"""
    try:
        with open(PLAN, encoding='utf-8-sig') as f:
            return bool(json.load(f).get('只在非高峰跑'))
    except Exception:
        return bool(p.get('只在非高峰跑'))


def make_gate(p, r, i, sl, exempt=False):
    """只在非高峰时段开新阶段（计划里 只在非高峰跑 = true 时）。正在跑的阶段不打断。
    exempt：这个窗口启动时已经跑到一半的那场，先跑完，不等。"""
    if exempt:
        return None

    def gate(ev):
        told = False
        while not ev.is_set():
            until = next_offpeak() if offpeak_on(p) else None
            if not until:
                if told:
                    say('高峰时段过了，接着跑' if offpeak_on(p) else '“只在非高峰跑”已经关掉，接着跑')
                    app.GROUP.update(line=status_line(p, r, i, sl))
                return
            if not told:
                msg = f"现在是 DeepSeek 高峰时段（价格翻倍），等到 {local(until)} 再开下一个阶段"
                say(msg)
                app.GROUP.update(line=status_line(p, r, i, sl, msg + '。'))
                told = True
            ev.wait(1 if MOCK else 30)
    return gate


def keep_awake(on):
    """跑的时候别让电脑睡着（只管系统睡眠，不管屏幕；合上笔记本盖子另说）。"""
    if sys.platform != 'win32':
        return
    try:
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x00000001 if on else 0))
    except Exception:
        pass


def run_group(p):
    key = app.KEY['v']
    r = load_rec(p)
    r['status'] = '进行中'
    ss = slots(p)
    first = not r['log']
    resumed = None        # 这个窗口启动时跑到一半的那场：先跑完再按高峰时段等
    log(p, r, ('开始' if first else '接着跑') + f"：共 {len(ss)} 场，计划文件 {os.path.basename(PLAN)}{'（模拟模式）' if MOCK else ''}")
    keep_awake(True)
    try:
        for i, sl in enumerate(ss, 1):
            name = sl['name']
            info = run_info(name)
            if info and info['done']:
                continue
            if resumed is None:
                resumed = name if info else ''      # 第一场没跑完的如果是新建的，就没有要先跑完的
            used = spent(p)
            if used >= p['费用上限']:
                return finish(p, r, f"全组累计 ${used:.2f} 已到上限 ${p['费用上限']}，停下。还有 {len(ss) - i + 1} 场没跑完。")
            if not info:
                engine.new_exp(p['题图组'], cfg_of(p, sl), sl['mode'], False, name)
                r['runs'][name] = {'格': sl['格'], '次': sl['次'], 'start': engine.now(), 'end': '', 'status': '进行中'}
                log(p, r, f"第 {i}/{len(ss)} 场：新建 {name}")
            else:
                s = engine.load(name)
                want = cfg_of(p, sl)
                diff = [k for k, v in want.items() if s['cfg'].get(k) != v] + (['mode'] if s.get('mode', 'main') != sl['mode'] else [])
                if diff:
                    return finish(p, r, f"{name} 已经存在，但设置和计划不一样（{'、'.join(diff)}）。实验组停下：改计划的组名，或把这场挪走。")
                r['runs'].setdefault(name, {'格': sl['格'], '次': sl['次'], 'start': engine.now(), 'end': ''})['status'] = '进行中'
                log(p, r, f"第 {i}/{len(ss)} 场：接着跑 {name}（{info['where']}）"
                    + ('，先跑完这场，不等高峰时段过去' if resumed == name and offpeak_on(p) and next_offpeak() else ''))
            # 这场最多能花的钱：每场上限，和全组还剩的额度，取小的
            cap = min(float(p['每场费用上限']), (run_info(name)['cost']) + float(p['费用上限']) - spent(p))
            for attempt in range(len(WAITS) + 1):
                app.GROUP.update(active=True, current=name, line=status_line(p, r, i, sl))
                try:
                    engine.auto_run(name, key, MOCK, 2, cap, make_gate(p, r, i, sl, exempt=(name == resumed)))
                except Exception as ex:
                    msg = f'{type(ex).__name__}: {ex}'
                    traceback.print_exc()
                    if '已到上限' in msg:
                        used = spent(p)
                        why = (f"全组累计 ${used:.2f} 已到上限 ${p['费用上限']}" if used >= float(p['费用上限']) - 1e-6
                               else f"这场花了 ${run_info(name)['cost']:.2f}，到了每场上限 ${p['每场费用上限']}")
                        return finish(p, r, f'{name}：{why}，实验组停下。要接着跑，先在 实验组.json 里调高上限。')
                    if attempt == len(WAITS):
                        r['runs'][name]['status'] = '出错停下'
                        return finish(p, r, f'{name} 连续出错 {attempt + 1} 次，实验组停下。最后一次：{msg}')
                    w = WAITS[attempt]
                    log(p, r, f'{name} 出错（第 {attempt + 1} 次）：{msg}。{w // 60 if w >= 60 else w} {"分钟" if w >= 60 else "秒"}后接着跑。')
                    app.GROUP.update(line=status_line(p, r, i, sl, f'出错了，等一会儿接着跑：{msg}'))
                    time.sleep(w)
                    continue
                break
            info = run_info(name)
            if not info['done']:
                r['runs'][name]['status'] = '停下'
                return finish(p, r, f'{name} 在{info["where"]}停下（网页上点了“停止”）。实验组停下；再双击 实验组.bat 会从这里接着跑。')
            r['runs'][name].update(end=engine.now(), status='已结束')
            ex = '逐像素复原成功' if info['exact'] else ('没有复原' if info['exact'] is not None else '没有比对')
            log(p, r, f"{name} 跑完：{ex}，{info['rounds']} 轮，撤回 {info['retractions']} 次，${info['cost']:.2f}")
        return finish(p, r, '全部跑完。', done=True)
    except Exception as ex:
        traceback.print_exc()
        return finish(p, r, f'实验组程序出错，停下：{type(ex).__name__}: {ex}')
    finally:
        keep_awake(False)


def finish(p, r, text, done=False):
    r['status'] = '已完成' if done else '停下'
    log(p, r, text)
    app.GROUP.update(active=False, current=None, line=status_line(p, r, extra=text).rsplit('\n', 1)[0]
                     + '\n结果汇总在 data/groups/' + p['组名'] + '.md。现在可以在网页上操作，或者关掉窗口。')
    say('汇总：' + os.path.join(gdir(), p['组名'] + '.md'))
    return done


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    try:
        p = load_plan(PLAN)
    except Exception as ex:
        print(f'计划文件有问题：{ex}')
        return
    if not app.KEY['v'] and not MOCK:
        print('没有 API key：把 key 放进本文件夹的 key.txt（第一行），或设环境变量 DEEPSEEK_API_KEY。')
        return
    ss = slots(p)
    print(f"实验组 {p['组名']}：{len(ss)} 场（{len(p['格'])} 格 × {p['每格次数']} 次），全组费用上限 ${p['费用上限']}，每场 ${p['每场费用上限']}"
          + ('，只在非高峰时段跑（跑到一半的那场先跑完）。' if offpeak_on(p) else '。'))
    app.GROUP.update(active=True, current=None, line=f"实验组 {p['组名']} 准备开始……")

    def start():
        threading.Thread(target=run_group, args=(p,), daemon=True).start()
    if app.main(on_ready=start) is False:
        return


if __name__ == '__main__':
    main()
