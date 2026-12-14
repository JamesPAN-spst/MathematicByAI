#!/bin/sh
# 复现工作流论文的全部数字与图。依赖：Python 3、matplotlib、Noto CJK 字体。
cd "$(dirname "$0")"
WS=../workspace
python3 -I compliance.py "$WS" out/mtimes.json
python3 -I links.py "$WS"
python3 -I qfeatures.py
python3 -I focus.py
python3 -I scores.py
python3 -I dataset_figs.py ../paper/workflow/03-v3/figs
python3 -I checks_v3.py "$WS"
