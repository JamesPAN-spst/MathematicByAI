"""生成给外部模型粘贴的快照。
用法: python3 -I tools/snapshot.py MODEL PHASE BLOCK "ROLES"
  MODEL ∈ GPT|Gemini ; PHASE = prompts/ 下的提示词文件名（不含 .md，如 P1_leader） ; BLOCK ∈ A|B|C
例:  python3 -I tools/snapshot.py GPT P1_leader A "A 主管；B、C 组员"
输出: outbox/MODEL_PHASE_BLOCK_时间.md（时间精确到秒；同名文件已存在时加 -2、-3 …，绝不覆盖）
"""
import sys, pathlib, datetime
W = pathlib.Path(__file__).resolve().parent.parent
model, phase, block, roles = sys.argv[1:5]
sub = lambda s: s.replace("{MODEL}", model).replace("{PHASE}", phase).replace("{BLOCK}", block).replace("{ROLES}", roles)
parts = [sub((W/"prompts/common.md").read_text()), sub((W/f"prompts/{phase}.md").read_text()),
         "\n---\n# 工作区快照\n", "## goal.md\n" + (W/"goal.md").read_text()]
for f in ["log/block-A.md", "log/block-B.md", "log/block-C.md", "log/cross.md", "decisions.md"]:
    parts.append(f"\n---\n## {f}\n" + (W/f).read_text())
(W/"outbox").mkdir(exist_ok=True)
# 2026-12-06 冻结后修正：时间戳精确到秒，并以独占方式创建文件，不覆盖已有快照
ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
body, k = "\n".join(parts), 1
while True:
    out = W/"outbox"/(f"{model}_{phase}_{block}_{ts}" + (f"-{k}" if k > 1 else "") + ".md")
    try:
        with open(out, "x", encoding="utf-8") as fh: fh.write(body)
        break
    except FileExistsError: k += 1
print(out, len(body), "chars")
