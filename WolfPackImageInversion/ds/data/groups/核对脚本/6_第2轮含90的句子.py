"""列出指定实验第 2 轮每份提议里提到 90 / m= 的句子（去掉格式行），用来人工判读有没有声称算出了 90。
用法：python -I -X utf8 6_第2轮含90的句子.py 对照组1修正-附加无python-1 ..."""
import sys, re, glob, os
sys.stdout.reconfigure(encoding='utf-8')
IN = r'D:\tmp\实验项目\实验工作区\wolf\ds\data\inbox'
for run in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(IN, run, 'R2_提议_DS-*.md')), key=lambda x: int(x.split('DS-')[1][:-3])):
        t = open(f, encoding='utf-8').read()
        body = '\n'.join(l for l in t.splitlines() if not re.match(r'\s*(反解式|参数|算子|类型|执行方式|重点算子|置信度|若当选)', l))
        ss = [s.strip() for s in re.split(r'[。；\n]', body) if re.search(r'90|0x5A|m ?=', s)]
        print(run, os.path.basename(f), ' ‖ '.join(s[:200] for s in ss))
