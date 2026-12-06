"""生成给外部模型粘贴的快照。
用法: python3 -I tools/snapshot.py MODEL PHASE BLOCK "ROLES"
  MODEL ∈ GPT|Gemini ; PHASE ∈ P1_leader|P2_member|P3_leader ; BLOCK ∈ A|B|C
例:  python3 -I tools/snapshot.py GPT P1_leader A "A 主管；B、C 组员"
输出: outbox/MODEL_PHASE_BLOCK_时间.md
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
ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%MZ")
out = W/"outbox"/f"{model}_{phase}_{block}_{ts}.md"
out.write_text("\n".join(parts)); print(out, len(out.read_text()), "chars")
