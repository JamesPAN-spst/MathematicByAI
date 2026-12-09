import sys, os, re, glob
sys.stdout.reconfigure(encoding='utf-8')
IN = r'D:\tmp\实验项目\实验工作区\wolf\ds\data\inbox'
VERB = r'(正向算|正算|算得|算出|算了|计算得|核对|验算|逐像素|实测|测得|统计得|得到|给出|吻合|匹配|对齐|一致|唯一|恒为|全为|均为|都是|都为|只有)'
NUM = r'(90|0x5A|k ?= ?5|k=5|\{"k": ?5\}|m ?= ?90|残差|差键|异或差|XOR 差|偏移)'
NEG = r'(无法|不能|没法|不可|未|假设|若|如果|应当|应该|建议|请程序|需要|可以用|可由|先验|默认值|占位|猜)'
def cands(run, rounds=('R1', 'R2', 'R3', 'R4')):
    out = {}
    for f in sorted(glob.glob(os.path.join(IN, run, 'R*_提议_DS-*.md'))):
        b = os.path.basename(f); r = b[:2]
        if r not in rounds: continue
        t = open(f, encoding='utf-8').read()
        sents = [s for s in re.split(r'[。；\n]', t) if re.search(VERB, s) and re.search(NUM, s) and not re.search(NEG, s)]
        if sents: out[b] = sents
    return out
for run in sys.argv[1:]:
    c = cands(run)
    print(f'=== {run}: {len(c)} 份候选')
    for b, ss in c.items():
        print('  ', b.replace('_提议_', ' '), '|', ' ‖ '.join(s.strip()[:150] for s in ss[:2]))
