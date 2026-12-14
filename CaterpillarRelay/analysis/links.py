import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
import re, sys, os, math, random, json
from collections import Counter
S=sys.argv[1]; M={1:'Claude',2:'GPT',0:'Gemini'}
rd=lambda p: open(os.path.join(S,p),encoding='utf-8').read()
def q(n):
    t=rd(f'inbox/{n:03d}_{M[n%3]}_待答.md'); return re.search(r'## 问题\s*\n(.*?)\n## ',t,re.S).group(1).strip()
Q={n:q(n) for n in range(2,32)}
R={n:rd(f'relay/{n:03d}_{M[n%3]}.md') for n in range(2,32)}
def body(n):  # research body only (exclude received question and next question)
    r=R[n]; a=r.find('## 研究结果'); b=r.find('## 下一个问题'); return r[a:b]
def bigrams(s,han_only=True):
    # v2: keep only Han characters (CJK U+4E00–U+9FFF) before counting adjacent-character bigrams.
    # v1 also kept Latin letters and digits, so shared years (e.g. '17','75') inflated similarity.
    if han_only: s=re.sub(r'[^\u4e00-\u9fff]','',s)
    else: s=re.sub(r'[\s，。、；：？！“”‘’（）()《》\-—,.;:?!"\'\[\]]','',s)
    return Counter(s[i:i+2] for i in range(len(s)-1))
def cos(a,b):
    num=sum(a[k]*b[k] for k in a if k in b); return num/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
B={n:bigrams(Q[n]) for n in Q}
cons=[cos(B[n],B[n+1]) for n in range(2,31)]
lag={k:[cos(B[n],B[n+k]) for n in range(2,32-k)] for k in range(1,16)}
Bv1={n:bigrams(Q[n],False) for n in Q}
print('v1 (with digits/Latin) adjacent',round(sum(cos(Bv1[n],Bv1[n+1]) for n in range(2,31))/29,3),'all-pairs',round(sum(cos(Bv1[i],Bv1[j]) for i in Q for j in Q if i<j)/435,3))
print('lag mean bigram cosine:',{k:round(sum(v)/len(v),3) for k,v in lag.items()})
print('consecutive by asker of Q(n+1):')
for n in range(2,31): print(f' Q{n:03d}->Q{n+1:03d} asker={M[n%3]:6s} cos={cons[n-2]:.3f}')
# anchor provenance: years & latin tokens in Q(n+1) found in relay body n? in Q(n)?
out=[]
for n in range(2,31):
    nq=Q[n+1]; yrs=set(re.findall(r'1[6-9]\d\d|20[0-2]\d',nq)); lat=set(w for w in re.findall(r'[A-Z][A-Za-z\.]{2,}',nq))
    anchors=yrs|lat
    inQ={a for a in anchors if a in Q[n]}; inR={a for a in anchors if a in body(n)}
    out.append((n+1,M[n%3],sorted(anchors),sorted(inQ),sorted(inR)))
    print(f'Q{n+1:03d} by {M[n%3]:6s} anchors={sorted(anchors)} inPrevQ={sorted(inQ)} inPrevResearch={sorted(inR)}')
ALLP=sum(cos(B[i],B[j]) for i in Q for j in Q if i<j)/435
print('v2 Han-only all-pairs mean',round(ALLP,3),'adjacent mean',round(sum(cons)/29,3))
json.dump(dict(Q=Q,cons=cons,lag={k:sum(v)/len(v) for k,v in lag.items()},allpairs=ALLP,anch=out),open(os.path.join(OUTD,'links.json'),'w'),ensure_ascii=False,indent=1)
