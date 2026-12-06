"""校验外部模型回复并追加到日志。
用法: python3 -I tools/check_entries.py inbox/文件.md MODEL [--dry]
- 每条头必须匹配 ### [时间][模型][块][类型] #? ↩...（聊天界面复制时常丢掉 ###，也接受无 ### 的头）
- 模型字段必须等于 MODEL（防止替他人发言）；块 A/B/C 进 log/block-?.md，X 进 log/cross.md
- 分配编号；头部时间改为入库 UTC 时间，模型自报时间保留在注释里
"""
import sys, re, pathlib, datetime
W = pathlib.Path(__file__).resolve().parent.parent
TYPES = {"想法","提议","异议","问题","证明","数值","修订","决定"}
HDR = re.compile(r"^(?:### )?\[([^\]]*)\]\[([^\]]+)\]\[([ABCX])\]\[([^\]]+)\]\s*#\?\s*(↩\S+)?\s*$")
src, model = pathlib.Path(sys.argv[1]), sys.argv[2]; dry = "--dry" in sys.argv
lines = src.read_text().splitlines(); entries = []; cur = None; errs = []
for k, ln in enumerate(lines, 1):
    if ln.startswith("### [") or re.match(r"^\[\d{4}-\d\d-\d\dT", ln):
        m = HDR.match(ln)
        if not m: errs.append(f"第{k}行 头格式错误: {ln}"); cur = None; continue
        t, who, blk, typ, rep = m.groups()
        if who != model: errs.append(f"第{k}行 模型字段 {who} ≠ {model}")
        if typ not in TYPES: errs.append(f"第{k}行 类型 {typ} 不在允许列表")
        cur = dict(t=t, blk=blk, typ=typ, rep=rep or "", body=[]); entries.append(cur)
    elif cur is not None: cur["body"].append(ln)
    elif ln.strip(): errs.append(f"第{k}行 在条目之外: {ln[:60]}")
if errs or not entries:
    print("未入库，问题：", *(errs or ["没有条目"]), sep="\n  "); sys.exit(1)
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
def nxt(blk, text):
    ids = [int(x) for x in re.findall(rf"#{blk}-(\d{{3}})", text)]; return max(ids, default=-1) + 1
# 2026-12-06 冻结后修正：本批次的追加先在内存中累积，--dry 预览与实际入库的编号一致
texts = {}
for e in entries:
    f = W/("log/cross.md" if e["blk"] == "X" else f"log/block-{e['blk']}.md")
    text = texts.get(f) or f.read_text(); n = nxt(e["blk"], text)
    hdr = f"### [{now}][{model}][{e['blk']}][{e['typ']}] #{e['blk']}-{n:03d} {e['rep']}".rstrip()
    block = f"\n{hdr}\n<!-- 报: {e['t']} · 源: {src.name} -->\n" + "\n".join(e["body"]).rstrip() + "\n"
    print(("[dry] " if dry else "") + hdr)
    texts[f] = text.rstrip("\n") + "\n" + block
if not dry:
    for f, text in texts.items(): f.write_text(text)
