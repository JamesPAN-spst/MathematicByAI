#!/bin/sh
set -eu
# 复现工作流论文的全部数字与图。依赖：Python 3、matplotlib、CJK 字体。
# 字体默认 /usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc（Noto Sans CJK SC），
# 可用环境变量 CJK_FONT（文件路径）与 CJK_FAMILY（字体名）改设；任何一步失败即退出并返回非零。
# 第一个参数可指定图的输出目录。
cd "$(dirname "$0")"
WS=../workspace
python3 -I compliance.py "$WS" out/mtimes.json
python3 -I links.py "$WS"
python3 -I qfeatures.py
python3 -I focus.py
python3 -I scores.py
FIGS=${1:-../paper/workflow/05-v4.1/figs}
python3 -I dataset_figs.py "$FIGS"
python3 -I checks_v3.py "$WS"
