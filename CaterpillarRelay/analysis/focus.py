import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
import json,re,statistics as st
d=json.load(open(os.path.join(OUTD,'links.json'))); Q={int(k):v for k,v in d['Q'].items()}
f=json.load(open(os.path.join(OUTD,'qfeatures.json'))); Y={int(k):v for k,v in f['Y'].items()}
def rank(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x); i=0
    while i<len(x):
        j=i
        while j+1<len(x) and x[s[j+1]]==x[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2+1
        i=j+1
    return r
def rho(a,b):
    ra,rb=rank(a),rank(b); ma,mb=st.mean(ra),st.mean(rb)
    return sum((x-ma)*(y-mb) for x,y in zip(ra,rb))/((sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))**.5)
ns=list(range(2,32))
print('rho(baton,year)=',round(rho(ns,[Y[n] for n in ns]),2))
print('rho(baton,qlen)=',round(rho(ns,[len(Q[n]) for n in ns]),2))
legal=r'法|案|条|规则|宪法|修正案|法院|判例|议会|国会|委员会|证书|裁定|裁决'
print('legal/institutional terms:',sum(bool(re.search(legal,Q[n])) for n in ns),'/30')
named=r'《|法》|案|修正案|Act|v\.|规则》|判例|Rule'
print('names a statute/case/rule:',sum(bool(re.search(named,Q[n])) for n in ns),'/30')
soc=r'社会|经济|暴动|投票率|商|税|价格|工资|宗教'
print('social/economic terms (regex hits; the paper adds Q011 split-ticket voting by hand):',[n for n in ns if re.search(soc,Q[n])])
num=r'多少|几|得票|票数|投票率|量化|数据'
print('asks numbers:',[n for n in ns if re.search(num,Q[n])])
# random pair baseline similarity
import math
from collections import Counter
def bg(s):
    s=re.sub(r'[^\u4e00-\u9fff]','',s); return Counter(s[i:i+2] for i in range(len(s)-1))
B={n:bg(Q[n]) for n in ns}
def cos(a,b): return sum(a[k]*b[k] for k in a if k in b)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
allp=[cos(B[i],B[j]) for i in ns for j in ns if i<j]
print('all-pairs mean',round(st.mean(allp),3),' lag>=10 mean',round(st.mean([cos(B[i],B[j]) for i in ns for j in ns if j-i>=10]),3))
# within-theme vs cross-theme consecutive
TH={int(k):v[0] for k,v in f['TH'].items()}
w=[cos(B[n],B[n+1]) for n in range(2,31) if TH[n]==TH[n+1]]; c=[cos(B[n],B[n+1]) for n in range(2,31) if TH[n]!=TH[n+1]]
print('consecutive within theme',round(st.mean(w),3),len(w),' across theme',round(st.mean(c),3),len(c))
