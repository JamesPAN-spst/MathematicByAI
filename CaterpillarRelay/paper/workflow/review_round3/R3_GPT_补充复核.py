# -*- coding: utf-8 -*-
"""《毛虫模式》v3 第三轮复核，仅用 Python 3.9+ 标准库，在本地只读运行。

python -X utf8 R3_补充复核.py "CaterpillarRelay目录"
如需查看 29 个匹配式、具体行号和少量上下文，加 --details。
数据版本 JamesPAN-spst/MathematicByAI @ da386a890688bed931c90ad65127ebd34a8b6d97
目录需有 analysis/ 和 workspace/。不导入或运行被审稿件的分析代码。
两项匹配变动仅用于敏感性演示，不作为人工重新标注的结果。
"""
import argparse
import ast
import csv
import re
from collections import Counter
from decimal import Decimal, ROUND_HALF_EVEN
from fractions import Fraction
from math import sqrt
from pathlib import Path
from statistics import mean

AUTHORS = ("GPT", "Gemini", "Claude")


def read(path):
    return path.read_text(encoding="utf-8-sig")


def parse_rows(file, key):
    rows = list(csv.DictReader(read(file).splitlines()))
    by_id = {int(row[key]): row for row in rows}
    if len(rows) != 30 or set(by_id) != set(range(2, 32)):
        raise ValueError(f"{file} 需完整包含第 002 至 031 棒")
    return by_id


def target_table(source):
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "TARGET":
            return ast.literal_eval(node.value)
    raise ValueError("未找到 v3 的 TARGET 表")


def research(text):
    # 保留原行号。按原脚本剔除四节，其余文字（含文件标题）照录。
    sections = re.split(r"(?m)^(?=## )", text)
    return "".join("\n"*s.count("\n") if re.match(
        r"## (收到的问题|下一个问题|为什么从这里引出它|提醒)", s) else s for s in sections)


def show_counts(flags, authors, title):
    print(title)
    for author in AUTHORS:
        ids = sorted(n for n in flags if authors[n] == author)
        found = [n for n in ids if flags[n]]
        print(f"  {author}  命中 {len(found)}，未命中 {len(ids)-len(found)}，命中题号 {found}")


def check_objects(base, by_id, scores, details):
    targets = target_table(read(base/"analysis"/"dataset_figs.py"))
    if set(targets) != set(range(3, 32)):
        raise ValueError("目标表应有 Q003 至 Q031 共 29 个对象")
    hit, authors, bodies = {}, {}, {}
    for n, (label, pattern) in sorted(targets.items()):
        author = authors[n] = scores[n-1]["作者"]
        src = base/"workspace"/"relay"/f"{n-1:03d}_{author}.md"
        body = bodies[n] = research(read(src))
        found = list(re.finditer(pattern, body))
        hit[n] = bool(found)
        if (by_id[n]["对象来源"] != ("研" if found else "知")
                or by_id[n]["核心对象"] != label or by_id[n]["出题者"] != author):
            raise ValueError(f"Q{n:03} 与存档标签、对象或出题人不一致")
        if details or n in (5, 6, 9, 13, 28):
            print(f"Q{n:03}  {label}  /  {src.name}  /  {pattern}  /  命中 {len(found)} 次")
            terms = found if n != 9 else list(re.finditer("不能阅读", body))
            for m in terms:
                lineno = body.count("\n", 0, m.start()) + 1
                excerpt = body[max(0, m.start()-19):m.end()+32].replace("\n", " ")
                print(f"    L{lineno}  {excerpt}")
    show_counts(hit, authors, "原版关键词规则（29 项均与存档相符）")
    alternative = hit.copy()
    alternative[9] = bool(re.search(targets[9][1] + "|不能阅读", bodies[9]))
    alternative[28] = all(x in bodies[28] for x in ("Blair", "Chiafalo"))
    show_counts(alternative, authors, "仅演示改两项规则的影响（Q009 加同义词，Q028 要求两案均出现）")
    print("Q028 两案名称在第 027 棒研究部分的次数",
          {name: bodies[28].count(name) for name in ("Blair", "Chiafalo")})


def show_bias(scores):
    def contrast(evaluator, author, exact):
        def author_mean(a):
            per_text = []
            for row in scores.values():
                if row["作者"] != a:
                    continue
                v = [row[f"{evaluator}_D{d}"] for d in range(1, 7)]
                # 第 031 棒只计 D1–D4。各篇先求平均，再按作者分组等权。
                per_text.append(mean((Fraction if exact else float)(x)
                                     for x in v if x not in ("", "-", "NA")))
            return mean(per_text)
        return author_mean(author) - mean(author_mean(other) for other in AUTHORS if other != author)

    def difference(author, exact):
        return contrast(author, author, exact) - mean(
            contrast(e, author, exact) for e in AUTHORS if e != author)

    print("\n按 checks_v3.py 第 10 项定义复算 D1–D6 逐篇均分的自评差")
    for author in AUTHORS:
        frac = difference(author, True)
        dec = Decimal(frac.numerator)/Decimal(frac.denominator)
        floating = difference(author, False)
        print(f"  {author}  精确值 {frac} = {dec}，两位小数 "
              f"{dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)}，"
              f"浮点中间值 {floating!r}，原式显示 {floating:+.2f}")


def ranks(values):
    result, start = {}, 1
    for value, count in sorted(Counter(values).items()):
        result[value] = start + (count-1)/2
        start += count
    return [result[v] for v in values]


def corr(x, y, groups):
    def centred(values):
        r = ranks(values)
        centre = {g: mean(v for v, label in zip(r, groups) if g == label) for g in set(groups)}
        return [v-centre[g] for v, g in zip(r, groups)]
    a, b = centred(x), centred(y)
    return sum(u*v for u,v in zip(a,b))/sqrt(sum(u*u for u in a)*sum(v*v for v in b))


def show_lengths(base, by_id, scores):
    sizes, quality, authors = [], [], []
    for n, row in sorted(scores.items()):
        author = row["作者"]
        text = read(base/"workspace"/"relay"/f"{n:03d}_{author}.md")
        if len(text) != int(by_id[n]["字数"]):
            raise ValueError(f"第 {n:03d} 棒字符数与归档不同")
        sizes.append(len(text))
        quality.append(sum(int(row[e+"_D2"]) for e in AUTHORS))
        authors.append(author)
    print("\n篇幅与 D2 的等级相关。并列取平均秩，调整后用全体秩按作答者去均值。")
    print(f"  合并 {corr(sizes, quality, [0]*len(sizes)):.6f}  调整后 {corr(sizes, quality, authors):.6f}")
    for author in AUTHORS:
        i = [k for k, a in enumerate(authors) if a == author]
        r = corr([sizes[k] for k in i], [quality[k] for k in i], [0]*len(i))
        print(f"  {author}  组内单独排秩 {r:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path, help="含 analysis、workspace 的 CaterpillarRelay 目录")
    parser.add_argument("--details", action="store_true", help="列出 29 个对象的匹配行和上下文")
    args = parser.parse_args()
    pb = parse_rows(args.base/"analysis"/"out"/"per_baton.csv", "棒号")
    scores = parse_rows(args.base/"workspace"/"评价"/"汇总"/"三家评分合并.csv", "原棒号")
    check_objects(args.base, pb, scores, args.details)
    show_bias(scores)
    show_lengths(args.base, pb, scores)


if __name__ == "__main__":
    main()
