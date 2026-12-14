# -*- coding: utf-8 -*-
"""《毛虫模式》v2 第二轮补充复核。Python 3.9+ 标准库，仅在本地读取并输出结果。
示例    python -X utf8 R2_补充复核.py /path/to/CaterpillarRelay
默认使用该目录下 workspace/ 及 analysis/out/ 的存档。若原始工作区另存，
可追加 --workspace 路径。无需重新运行原分析程序，也不需要安装字体或联网。
核对版本    JamesPAN-spst/MathematicByAI @ 1001909e0dd030923eb06ad9d1ea3da30fe479a1
脚本按已结束的实验做事后审查，仅读取文件，不修改、发布或触发任何实验活动。
"""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from statistics import mean, median, pvariance
from math import sqrt


def read(file):
    return file.read_text(encoding="utf-8-sig")


def part(doc, title):
    m = re.search(r"^## " + re.escape(title) + r"[ \t]*\n(.*?)(?=^## |\Z)", doc, re.M | re.S)
    if not m:
        raise ValueError(f"缺少小节 {title}")
    return m[1].strip()


def stripped(s):
    return re.sub(r"\s+", "", s).replace(chr(96), "")


def rank(v):
    start, values = 1, {}
    for key, count in sorted(Counter(v).items()):
        values[key] = start + (count - 1) / 2
        start += count
    return [values[x] for x in v]


def remove_means(v, groups):
    means = {g: mean(x for x, h in zip(v, groups) if g == h) for g in set(groups)}
    return [x - means[g] for x, g in zip(v, groups)]


def partial(x, y, groups):
    v = remove_means(rank(x), groups)
    w = remove_means(rank(y), groups)
    return sum(a*b for a,b in zip(v,w)) / sqrt(sum(a*a for a in v)*sum(b*b for b in w))


def check_raw(ws,ratings,names):
    """分别核对原始打分、匿名问题表。建图不使用棒号或作者，仅在完成后比对。"""
    folder = ws / "评价"
    checked = 0
    for rater in names:
        files = list((folder/"结果").glob(rater+"*评分.md"))
        if len(files)!=1:
            raise ValueError(f"{rater} 应对应一份原始评分表")
        raw = {v[0]:v[1:7] for v in csv.reader(read(files[0]).splitlines())
               if len(v)==8 and re.fullmatch(r"T\d\d",v[0])}
        assert len(raw)==30
        for r in ratings.values():
            for d, original in enumerate(raw[r["编号"]],start=1):
                val = r[f"{rater}_D{d}"]
                if (val or "-") != original:
                    raise ValueError(f"{rater} {r['编号']} D{d} 原分与汇总不同")
                checked += int(bool(val))
    print("匹配有效原评分数",checked)
    pairs = re.findall(r"^## (T\d+)\s*\n- 收到的问题：(.*?)\n- 提出的下一个问题：(.*?)$",
                       read(folder/"问题总表.md"),re.M)
    assert len(pairs)==30
    for clean in (False,True):
        def norm(t):
            return t.replace(chr(96),"") if clean else t
        nodes = {norm(q):tag for tag,q,_ in pairs}
        assert len(nodes)==len(pairs)
        edge = {tag:nodes[norm(a)] for tag,_,a in pairs if norm(a) in nodes}
        paths = []
        for start in set(nodes.values()) - set(edge.values()):
            path = [start]
            while path[-1] in edge:
                nxt = edge[path[-1]]
                if nxt in path:
                    raise ValueError("问题配对形成环")
                path.append(nxt)
            paths.append(path)
        assert sum(len(p) for p in paths)==len(pairs)
        print("问题总表去反引号" if clean else "问题总表逐字配对",
              "边数",len(edge),"各段长度",sorted(map(len,paths)))
    assert len(paths)==1 and paths[0]==[ratings[n]["编号"] for n in sorted(ratings)]


def run(base, ws):
    out = base / "analysis" / "out"
    times = json.loads(read(out / "mtimes.json"))
    batons = list(csv.DictReader(read(out / "per_baton.csv").splitlines()))
    batons = {int(r["棒号"]):r for r in batons}
    scores = list(csv.DictReader(read(ws / "评价" / "汇总" / "三家评分合并.csv").splitlines()))
    ratings = {int(r["原棒号"]):r for r in scores}
    if set(batons) != set(range(2,32)) or set(batons) != set(ratings):
        raise ValueError("此程序仅核对本轮 Q002 至 Q031 共 30 题")
    rows = sorted(batons)
    names = ("GPT", "Gemini", "Claude")
    A = {n:ratings[n]["作者"] for n in rows}
    articles = {n:f"relay/{n:03}_{A[n]}.md" for n in rows}
    inboxes = {n:f"inbox/{n:03}_{A[n]}_待答.md" for n in rows}
    texts = {n:read(ws/articles[n]) for n in rows}
    incoming = {n:read(ws/inboxes[n]) for n in rows}
    q = {n:part(incoming[n],"问题") for n in rows}
    print("一  评审材料、交接材料与原棒的比较")
    diff, sent, same, matched, match_clean = [], Counter(), Counter(), [], []
    for n in rows[:-1]:
        t = read(ws / "评价" / "材料" / (ratings[n]["编号"]+".md"))
        a, b, d = [part(s,"为什么从这里引出它") for s in (texts[n],t,incoming[n+1])]
        sent[A[n]] += 1
        same[A[n]] += int(a==b)
        if b != d:
            diff.append(n)
        if part(t,"下一个问题") == q[n+1]:
            matched.append(n)
        if stripped(part(t,"下一个问题")) == stripped(q[n+1]):
            match_clean.append(n)
    print("题面逐字一致、去空白与反引号后一致",len(matched),len(match_clean),"共 29 次")
    print("理由逐字比对，仅去小节首尾空白。差异不等于语义改变或违约。")
    for j in names:
        print(j,"总数",sent[j],"送评与产出一致",same[j],
              "送评和交接不同",sum(A[n]==j for n in diff))
    print("不同的出题棒号",diff)
    print("对应的下一题号",[n+1 for n in diff])

    print("\n二  归档的最后修改时间与标题自报时间。差异只用于核对字段。")
    utc = lambda k:datetime.fromtimestamp(times[k]/1000, tz=timezone.utc)
    for k in (articles[16],"协议.md",inboxes[17]):
        print(k,utc(k).isoformat(timespec="milliseconds"))
    print("按归档毫秒值，协议修改时间早于 017 交接文件",times[inboxes[17]]-times["协议.md"],"毫秒")
    offsets, minutes = {}, {}
    for n in rows:
        date = texts[n].splitlines()[0].split("·")[-1].strip()
        reported = datetime.fromisoformat(date.replace(" UTC","+00:00").replace("Z","+00:00"))
        offsets[n] = (reported-utc(articles[n])).total_seconds()
        minutes[n] = (times[articles[n]]-times[inboxes[n]])/60000
    print("标题时间晚于修改时间 6 分钟以上的棒号及时间差（秒）",
          {n:round(x,2) for n,x in offsets.items() if x>360})
    gpt = [n for n in rows if A[n]=="GPT"]
    normal = [minutes[n] for n in gpt if n not in (2,8)]
    print("GPT 全部 10 棒、排除 002 / 008 后 8 棒的中位数（分）",
          round(median(minutes[n] for n in gpt),4),round(median(normal),4))
    total = minutes[2]+minutes[8]
    print("两段合计及以两倍常规中位数为基准的超额时长（小时）",
          round(total/60,4),round((total-2*median(normal))/60,4))
    print("一次取整与先保留一位再取整不同的用时，依次为棒号、分钟、一次、两次")
    for n in rows:
        x = minutes[n]
        if round(x) != round(float(batons[n]["用时_分"])):
            print(n,round(x,5),round(x),round(float(batons[n]["用时_分"])))

    print("\n三  相邻国家标签、引出方式和年份变化")
    qf = out / "qfeatures.json"
    if qf.exists():
        countries = {int(k):v for k,v in json.loads(read(qf))["CTRY"].items()}
    else:
        # 归档若不含此衍生文件，按 qfeatures.py 第 10 行的编码重建。
        countries = {n:("AU/UK" if n==7 else "UK" if n<=9 else "US") for n in rows}
    switches = [n for n in rows[1:] if countries[n] != countries[n-1]]
    print("qfeatures.py 的相邻标签变化（题号、出题者）",[(n,A[n-1]) for n in switches])
    print("新引入国家的节点",[(n,A[n-1]) for n in switches
          if set(countries[n].split("/")) - set(countries[n-1].split("/"))])
    for year28 in (1952,2020):
        years = {n:int(batons[n]["年份"]) for n in rows}
        years[28] = year28
        print("Q028 取",year28)
        for group in (True,False):
            ii = [n for n in range(3,31) if A[n-1]=="Gemini" and A[n]=="Claude"
                  and (years[n]<years[n-1])==group]
            later = [n+1 for n in ii if years[n+1]>years[n]]
            forward = [n+1 for n in ii if batons[n+1]["问题来源方式"]=="顺推"]
            print("Gemini 出题年份回溯" if group else "Gemini 出题年份未回溯",ii,
                  "其后年份增加",later,"其中所在组编码为顺推的题号",forward)
    print("\n四  篇幅与 D2 的相关。各组单独取秩，调整后用全体秩分组去均值。")
    d2 = [sum(int(ratings[n][r+"_D2"]) for r in names) for n in rows]
    chars = [int(batons[n]["字数"]) for n in rows]
    print("合并、调整后",round(partial(chars,d2,[0]*len(rows)),4),
          round(partial(chars,d2,[A[n] for n in rows]),4))
    for j in names:
        idx = [i for i,n in enumerate(rows) if A[n]==j]
        print(j,round(partial([chars[i] for i in idx],[d2[i] for i in idx],[0]*len(idx)),4))
    for present in (False,True):
        group = [n for n in rows if (int(batons[n]["链接"])>0)==present]
        print("有链接" if present else "无链接",len(group),"D3 均分",
              round(mean(int(ratings[n][j+"_D3"]) for n in group for j in names),4))

    print("\n五  复算互评、问答配对、三问一组的计数。按表 6 的主题首字母归簇。")
    for d in range(1,7):
        ids = rows if d <= 4 else rows[:-1]
        ranks = [rank([int(ratings[n][f"{j}_D{d}"]) for n in ids]) for j in names]
        w = pvariance([sum(v) for v in zip(*ranks)])/(len(names)*sum(map(pvariance,ranks)))
        print(f"D{d} 并列校正的 Kendall W",round(w,5))
    for j in names:
        counts = [list(map(int,ratings[n][j+"_核查(共/实/出入/查不到/未核)"].split("/")))
                  for n in rows]
        total, ok, wrong, miss, unknown = map(sum,zip(*counts))
        assert total == ok + wrong + miss + unknown
        print(j,"核查问题数、已核数",wrong+miss,total-unknown)
        ids = [n for n in rows if A[n]==j]
        print(j,"研究分全评、仅他评",*[round(mean(int(ratings[n][f"{r}_D{d}"])
              for n in ids for r in panel for d in range(1,5)),5)
              for panel in (names,[r for r in names if r!=j])])
    def totals(dims):
        return [sum(int(ratings[n][f"{r}_D{d}"]) for r in names for d in dims)
                for n in (rows if max(dims)<=4 else rows[:-1])]
    def association(label,x,y,who):
        print(label,"总体、按作答者调整后",round(partial(x,y,[0]*len(x)),6),
              round(partial(x,y,[A[n] for n in who]),6))
    links = [int(batons[n]["链接"]) for n in rows]
    research = totals([1,2,3,4])
    association("链接与 D3",links,totals([3]),rows)
    association("链接与研究均分",links,research,rows)
    association("D5 与后棒研究分",totals([5]),research[1:],rows[1:])
    association("D5、D6 均分与后棒研究分",totals([5,6]),research[1:],rows[1:])
    strict, broad = [], []
    for n in range(3,30,3):
        if (batons[n]["主题"][0] != batons[n-1]["主题"][0]
                and batons[n+1]["问题来源方式"] in ("上推","溯源")):
            if batons[n+2]["问题来源方式"] == "顺推":
                strict.append(n)
            if int(batons[n+2]["年份"]) > int(batons[n+1]["年份"]):
                broad.append(n)
    print("九组三问，严格、放宽口径下符合的各组起始题号",strict,broad)
    print("\n六  原评分与匿名问题表独立核对")
    check_raw(ws,ratings,names)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base",type=Path,help="归档中含 workspace 与 analysis 的 CaterpillarRelay 目录")
    parser.add_argument("--workspace",type=Path,help="可选的原始工作区路径")
    args=parser.parse_args()
    run(args.base,args.workspace or args.base/"workspace")
