"""实验 1 同家独立性分析。

对每一轮、每个阶段、每一家，比较同家 5 个子代理文本之间的相似程度，并以不同家之间的同类比较作基线。
只读 inbox/ 下入库的原文、outbox/ 下的提示和 runs/实验1/ 下的状态文件；结果写到 analysis/out/。

用法（在 wolf 目录下）：python -I analysis/analyze.py
"""
import csv, itertools, json, os, re, statistics as st, sys
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import wolf  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
FAMS = ['GPT', 'Claude', 'Gemini']
PH = {'提议': 'proposal', '投票': 'vote'}
TXT_FIELDS = {'提议': ['理由', '三图交叉证据'], '投票': ['理由']}
NUM = re.compile(r'(?<![\w.])\d+(?:\.\d+)?(?![\w])')


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def blocks_of(path, kind):
    out = {}
    for k, fam, idx, f, raw in wolf.blocks(read(path)):
        if k != kind:
            continue
        txt = '\n'.join(f.get(x, '') for x in TXT_FIELDS[kind])
        out[f'{fam}-{idx}'] = {'text': txt, 'fields': f, 'raw': raw}
    return out


def norm(t):
    return re.sub(r'\s+', '', t)


def grams(t, n=3):
    t = norm(t)
    return {t[i:i + n] for i in range(len(t) - n + 1)}


def jacc(a, b):
    return len(a & b) / len(a | b) if a | b else 0.0


def nums(t, stop):
    out = set()
    for m in NUM.finditer(t):
        x = m.group(0)
        digits = x.replace('.', '').lstrip('0')
        if len(digits) >= 3 and x not in stop:
            out.add(x)
    return out


def num_overlap(a, b):
    return len(a & b) / min(len(a), len(b)) if a and b else None


def lcs_len(a, b):
    a, b = norm(a), norm(b)
    m = SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
    return m.size


def phases():
    """按时间顺序列出 (标签, 轮次, 阶段, 收件文件前缀, 提示目录)。"""
    out = []
    for r in range(1, 11):
        for ph in ['提议', '投票']:
            out.append((f'R{r}{"P" if ph == "提议" else "V"}', r, ph, f'实验1_R{r}_{ph}', f'实验1_R{r}_{ph}'))
    out.append(('BP', 'bonus', '提议', '实验1_附加_提议', '实验1_附加_提议'))
    out.append(('BV', 'bonus', '投票', '实验1_附加_投票', '实验1_附加_投票'))
    return out


def main():
    state = wolf.load(1) if hasattr(wolf, 'load') else json.load(open(os.path.join(ROOT, 'runs', '实验1', 'state.json'), encoding='utf-8'))
    with open(os.path.join(ROOT, 'runs', '实验1', 'state.json'), encoding='utf-8') as f:
        state = json.load(f)
    with open(os.path.join(ROOT, 'runs', '实验1', 'bonus.json'), encoding='utf-8') as f:
        bonus = json.load(f)
    rows, pairs = [], []
    for tag, r, ph, pre, odir in phases():
        data = {}
        for fam in FAMS:
            p = os.path.join(ROOT, 'inbox', f'{pre}_{fam}.md')
            if os.path.exists(p):
                data[fam] = blocks_of(p, ph)
        # 本阶段提示里出现过的数字不算“自己算出来的”
        stop = set()
        for fam in FAMS:
            pp = os.path.join(ROOT, 'outbox', odir, f'{fam}.md')
            if os.path.exists(pp):
                stop |= set(NUM.findall(read(pp)))
        feats = {}
        for fam, bl in data.items():
            for a, b in bl.items():
                feats[a] = {'g': grams(b['text']), 'n': nums(b['text'], stop), 't': b['text'], 'fam': fam}
        ids = sorted(feats)
        for a, b in itertools.combinations(ids, 2):
            fa, fb = feats[a], feats[b]
            same = fa['fam'] == fb['fam']
            pairs.append({'phase': tag, 'a': a, 'b': b, 'same': same,
                          'fam': fa['fam'] if same else f"{fa['fam']}|{fb['fam']}",
                          'jacc3': jacc(fa['g'], fb['g']),
                          'numov': num_overlap(fa['n'], fb['n']),
                          'lcs': lcs_len(fa['t'], fb['t'])})
        # 结论多样性
        if r == 'bonus':
            src = bonus['props'] if ph == '提议' else bonus['votes']
        else:
            rd = state['rounds'][r - 1]
            src = rd['proposals'] if ph == '提议' else rd['votes']
        for fam in FAMS:
            mem = [f'{fam}-{i}' for i in range(1, 6)]
            pp = [x for x in pairs if x['phase'] == tag and x['same'] and x['fam'] == fam]
            if not pp:
                continue
            if ph == '提议':
                if r == 'bonus':
                    keys = [json.dumps([src[m].get('m'), src[m].get('k')]) for m in mem if m in src]
                else:
                    keys = [json.dumps([src[m].get('type'), src[m].get('spec')], ensure_ascii=False, sort_keys=True) for m in mem if m in src]
                conf = [float(re.sub(r'[^\d.]', '', str(src[m].get('conf')))) for m in mem if m in src and re.search(r'\d', str(src[m].get('conf') or ''))]
                tgt_conc = own = None
            else:
                tg = [(src[m].get('to') if isinstance(src[m], dict) else src[m]) for m in mem if m in src]
                keys = tg
                conf = []
                tgt_conc = max(tg.count(t) for t in set(tg)) / len(tg) if tg else None
                own = sum(1 for t in tg if t and t.startswith(fam + '-')) / len(tg) if tg else None
            nov = [x['numov'] for x in pp if x['numov'] is not None]
            rows.append({'phase': tag, 'fam': fam,
                         'distinct': len(set(keys)),
                         'jacc3': st.mean(x['jacc3'] for x in pp),
                         'numov': (st.mean(nov) if nov else None) if ph == '提议' else None,
                         'lcs_max': max(x['lcs'] for x in pp),
                         'lcs_mean': st.mean(x['lcs'] for x in pp),
                         'conf_sd': st.pstdev(conf) if len(conf) > 1 else None,
                         'vote_top_share': tgt_conc, 'vote_own_family': own})
    # 基线：同一阶段不同家之间的配对
    for tag, *_ in phases():
        cp = [x for x in pairs if x['phase'] == tag and not x['same']]
        if cp:
            nov = [x['numov'] for x in cp if x['numov'] is not None]
            rows.append({'phase': tag, 'fam': 'cross',
                         'jacc3': st.mean(x['jacc3'] for x in cp),
                         'numov': (st.mean(nov) if nov else None) if tag.endswith('P') else None,
                         'lcs_max': max(x['lcs'] for x in cp),
                         'lcs_mean': st.mean(x['lcs'] for x in cp)})
    keys = ['phase', 'fam', 'distinct', 'jacc3', 'numov', 'lcs_max', 'lcs_mean', 'conf_sd', 'vote_top_share', 'vote_own_family']
    with open(os.path.join(OUT, 'phase_family.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
        for r_ in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r_.items()})
    with open(os.path.join(OUT, 'pairs.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['phase', 'a', 'b', 'same', 'fam', 'jacc3', 'numov', 'lcs']); w.writeheader()
        for p_ in pairs:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in p_.items()})
    # 汇总
    summ = {}
    for fam in FAMS + ['cross']:
        for kind in ['P', 'V']:
            rr = [x for x in rows if x['fam'] == fam and x['phase'].endswith(kind)]
            def m(k):
                v = [x[k] for x in rr if x.get(k) is not None]
                return round(st.mean(v), 4) if v else None
            summ[f'{fam}_{kind}'] = {k: m(k) for k in ['distinct', 'jacc3', 'numov', 'lcs_max', 'lcs_mean', 'conf_sd', 'vote_top_share', 'vote_own_family']}
    with open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summ, f, ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()


def xref():
    """提议正文里点名同家其他子代理的次数（提示要求“不要互相引用”）。"""
    out = []
    for tag, r, ph, pre, odir in phases():
        if ph != '提议':
            continue
        for fam in FAMS:
            p = os.path.join(ROOT, 'inbox', f'{pre}_{fam}.md')
            if not os.path.exists(p):
                continue
            n = 0
            for a, b in blocks_of(p, ph).items():
                others = {f'{fam}-{i}' for i in range(1, 6)} - {a}
                n += sum(1 for o in others if re.search(re.escape(o) + r'(?!\d)', b['text']))
            out.append({'phase': tag, 'fam': fam, 'xref': n})
    with open(os.path.join(OUT, 'xref.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['phase', 'fam', 'xref']); w.writeheader(); w.writerows(out)
    return out


def plots():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    R = list(csv.DictReader(open(os.path.join(OUT, 'phase_family.csv'), encoding='utf-8')))
    order = [t for t, *_ in phases()]
    col = {'GPT': '#1b7837', 'Claude': '#b35806', 'Gemini': '#2166ac', 'cross': '#888888'}
    lab = {'GPT': 'GPT (5 isolated instances)', 'Claude': 'Claude (1 instance per phase)', 'Gemini': 'Gemini (1 session throughout)', 'cross': 'cross-family baseline'}
    def series(fam, key, kind):
        xs, ys = [], []
        for i, t in enumerate([t for t in order if t.endswith(kind)]):
            for r_ in R:
                if r_['phase'] == t and r_['fam'] == fam and r_[key] not in ('', None):
                    xs.append(i); ys.append(float(r_[key]))
        return xs, ys
    specs = [('distinct', 'P', 'Distinct proposals among 5 (same family)', False),
             ('vote_top_share', 'V', 'Share of the 5 first votes on the most-voted target', False),
             ('numov', 'P', 'Shared computed numbers between proposals', True),
             ('conf_sd', 'P', 'Std. dev. of stated confidence within family', False)]
    for key, kind, title, withcross in specs:
        fig, ax = plt.subplots(figsize=(6.4, 3.3))
        ticks = [t[:-1] if t != 'BP' and t != 'BV' else 'B' for t in order if t.endswith(kind)]
        for fam in ['GPT', 'Claude', 'Gemini'] + (['cross'] if withcross else []):
            xs, ys = series(fam, key, kind)
            ax.plot(xs, ys, marker='o', ms=3.5, lw=1.4, color=col[fam], label=lab[fam], ls='--' if fam == 'cross' else '-')
        ax.set_xticks(range(len(ticks))); ax.set_xticklabels(ticks)
        ax.set_xlabel('round (B = bonus round)'); ax.set_title(title, fontsize=10)
        ax.grid(alpha=.3); ax.legend(fontsize=7, frameon=False)
        fig.tight_layout(); fig.savefig(os.path.join(OUT, f'fig_{key}.pdf')); plt.close(fig)


if __name__ == '__main__':
    print(xref())
    plots()


def panel():
    """论文用的 2×2 合图（字号按 1:1 排版设定）。"""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8.5, 'axes.titlesize': 9, 'legend.fontsize': 7.5})
    R = list(csv.DictReader(open(os.path.join(OUT, 'phase_family.csv'), encoding='utf-8')))
    order = [t for t, *_ in phases()]
    col = {'GPT': '#1b7837', 'Claude': '#b35806', 'Gemini': '#2166ac', 'cross': '#888888'}
    lab = {'GPT': 'GPT (5 instances, per researcher; no logs)', 'Claude': 'Claude (1 instance per phase)',
           'Gemini': 'Gemini (1 session throughout)', 'cross': 'between-family baseline'}
    specs = [('distinct', 'P', '(a) Distinct proposals among the 5', False),
             ('vote_top_share', 'V', '(b) Share of first votes on the top target', False),
             ('numov', 'P', '(c) Shared non-prompt numbers (proposals)', True),
             ('conf_sd', 'P', '(d) S.d. of stated confidence', False)]
    fig, axs = plt.subplots(2, 2, figsize=(6.3, 5.0))
    for ax, (key, kind, title, withcross) in zip(axs.flat, specs):
        ph = [t for t in order if t.endswith(kind)]
        for fam in ['GPT', 'Claude', 'Gemini'] + (['cross'] if withcross else []):
            xs, ys = [], []
            for i, t in enumerate(ph):
                for r_ in R:
                    if r_['phase'] == t and r_['fam'] == fam and r_[key] not in ('', None):
                        xs.append(i); ys.append(float(r_[key]))
            ax.plot(xs, ys, marker='o', ms=3, lw=1.3, color=col[fam], label=lab[fam], ls='--' if fam == 'cross' else '-')
        ax.set_xticks(range(len(ph))); ax.set_xticklabels([str(i) for i in range(1, 11)] + ['B'])
        ax.set_title(title); ax.grid(alpha=.3)
    for ax in axs[1]:
        ax.set_xlabel('round (B = bonus round)')
    h, l = axs[1][0].get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=2, frameon=False)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(os.path.join(OUT, 'fig_panel.pdf')); plt.close(fig)


if __name__ == '__main__':
    panel()


def sensitivity():
    """数字重合度的缺失样本敏感性（只看主线 10 轮提议阶段）。

    三种汇总：先求每轮均值再平均（论文表 4 的做法）；把所有可用配对合并平均；把因空集被跳过的配对记为 0。
    """
    P = list(csv.DictReader(open(os.path.join(OUT, 'pairs.csv'), encoding='utf-8')))
    main_ph = [f'R{r}P' for r in range(1, 11)]
    out = []
    for fam in FAMS + ['cross']:
        pp = [x for x in P if x['phase'] in main_ph and ((x['same'] == 'True' and x['fam'] == fam) or (fam == 'cross' and x['same'] == 'False'))]
        use = [x for x in pp if x['numov'] not in ('', None)]
        per = []
        for t in main_ph:
            v = [float(x['numov']) for x in use if x['phase'] == t]
            if v:
                per.append(st.mean(v))
        vals = [float(x['numov']) for x in use]
        out.append({'fam': fam, 'pairs': len(pp), 'usable': len(use),
                    'usable_by_round': ' '.join(str(sum(1 for x in use if x['phase'] == t)) for t in main_ph),
                    'mean_of_round_means': round(st.mean(per), 4),
                    'pooled_usable': round(st.mean(vals), 4),
                    'skipped_as_zero': round(sum(vals) / len(pp), 4)})
    with open(os.path.join(OUT, 'numov_sensitivity.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    return out


if __name__ == '__main__':
    for r_ in sensitivity():
        print(r_)
