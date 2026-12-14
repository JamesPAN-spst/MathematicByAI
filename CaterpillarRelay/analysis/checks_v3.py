"""v3 (review round 2): numbers that the paper reports but earlier scripts did not print.
Reads only the archived workspace and analysis/out. Usage: python3 checks_v3.py [workspace]"""
import os, re, sys, json, csv, statistics as st
from collections import Counter
from datetime import datetime, timezone
HERE=os.path.dirname(os.path.abspath(__file__))
WS=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
M={1:'Claude',2:'GPT',0:'Gemini'}; R=['GPT','Gemini','Claude']
rd=lambda p: open(os.path.join(WS,p),encoding='utf-8-sig').read()
def part(doc,t):
    m=re.search(r'^## '+re.escape(t)+r'[ \t]*\n(.*?)(?=^## |\Z)',doc,re.M|re.S); return m[1].strip()
rows=list(csv.DictReader(open(os.path.join(WS,'评价','汇总','三家评分合并.csv'),encoding='utf-8-sig')))
D={int(r['原棒号']):r for r in rows}
mt=json.load(open(os.path.join(OUTD,'mtimes.json')))
relay=lambda n: f'relay/{n:03d}_{M[n%3]}.md'; inbox=lambda n: f'inbox/{n:03d}_{M[n%3]}_待答.md'

print('1. Handoff reason: submitted for evaluation (anonymised material) vs. what the next baton received')
diff=Counter(); same=Counter(); tot=Counter(); dl=[]
for n in range(2,31):
    a=part(rd(relay(n)),'为什么从这里引出它'); b=part(rd(f"评价/材料/{D[n]['编号']}.md"),'为什么从这里引出它'); c=part(rd(inbox(n+1)),'为什么从这里引出它')
    tot[M[n%3]]+=1; same[M[n%3]]+=a==b
    if b!=c: diff[M[n%3]]+=1; dl.append(n+1)
for a in R: print(f'   {a}: handoffs {tot[a]}, material==relay {same[a]}, material!=handoff {diff[a]}')
print('   questions whose received reason differs from the evaluated one:',dl)

print('2. Cap timing (archived last-write times, UTC, ms)')
f=lambda k: datetime.fromtimestamp(mt[k]/1000,tz=timezone.utc).strftime('%H:%M:%S.%f')[:-3]
for k in (relay(16),'协议.md',inbox(17)): print('  ',k,f(k))
print('   protocol before inbox/017 by',mt[inbox(17)]-mt['协议.md'],'ms')

print('3. Self-reported header time vs file mtime (> 6 min later)')
late={}
for n in range(2,32):
    h=rd(relay(n)).splitlines()[0].split('·')[-1].strip()
    t=datetime.fromisoformat(h.replace(' UTC','+00:00').replace('Z','+00:00'))
    d=t.timestamp()-mt[relay(n)]/1000
    if d>360: late[n]=round(d/60,1)
print('   batons, minutes:',late,' authors:',Counter(M[n%3] for n in late))

print('4. Long intervals')
mins={n:(mt[relay(n)]-mt[inbox(n)])/60000 for n in range(2,32)}
g=[mins[n] for n in range(2,32) if M[n%3]=='GPT' and n not in (2,8)]
med=st.median(g); tot2=mins[2]+mins[8]
print(f'   002 {mins[2]:.1f} min, 008 {mins[8]:.1f} min, total {tot2/60:.3f} h ({tot2/((mt[relay(34)]-mt[inbox(2)])/60000):.1%} of run)')
print(f'   other 8 GPT batons median {med:.3f} min; excess over 2x median {(tot2-2*med)/60:.3f} h')

print('5. Kendall W per dimension (tie-corrected), raters = 3 models')
def rank(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x); i=0
    while i<len(x):
        j=i
        while j+1<len(x) and x[s[j+1]]==x[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2+1
        i=j+1
    return r
for d in range(1,7):
    ns=range(2,32) if d<=4 else range(2,31)
    rk=[rank([float(D[n][f'{e}_D{d}']) for n in ns]) for e in R]
    Rs=[sum(c) for c in zip(*rk)]; m=len(R); N=len(Rs); S=sum((x-st.mean(Rs))**2 for x in Rs)
    T=sum(sum(t**3-t for t in Counter(r).values()) for r in rk)
    print(f'   D{d}: W={12*S/(m*m*(N**3-N)-m*T):.3f}')

print('6. D3 check counts per rater: problems = discrepant + not found; denominator = all - unverifiable')
for e in ['Claude','GPT','Gemini']:
    c=[list(map(int,D[n][f'{e}_核查(共/实/出入/查不到/未核)'].split('/'))) for n in range(2,32)]
    t,ok,w,nf,u=map(sum,zip(*c))
    print(f'   {e}: items {t}, unverifiable {u} ({u/t:.1%}), problem rate {w+nf}/{t-u} = {(w+nf)/(t-u):.1%}')

print('7. Rebuilding the relay order from the shuffled question table alone')
pairs=re.findall(r'^## (T\d+)\s*\n- 收到的问题：(.*?)\n- 提出的下一个问题：(.*?)$',rd('评价/问题总表.md'),re.M)
for clean in (False,True):
    nz=(lambda t:t.replace('`','')) if clean else (lambda t:t)
    node={nz(q):tag for tag,q,_ in pairs}; edge={tag:node[nz(a)] for tag,_,a in pairs if nz(a) in node}
    segs=[]
    for s0 in set(node.values())-set(edge.values()):
        p=[s0]
        while p[-1] in edge: p.append(edge[p[-1]])
        segs.append(len(p))
    print(f"   {'without backticks' if clean else 'verbatim'}: edges {len(edge)}, segment lengths {sorted(segs)}")

print('8. Three-question groups (GPT switches cluster, Gemini 上推/溯源, Claude 顺推 or later year)')
pb={int(r['棒号']):r for r in csv.DictReader(open(os.path.join(OUTD,'per_baton.csv'),encoding='utf-8-sig'))}
strict=[];broad=[]
for n in range(3,30,3):
    ok=pb[n]['主题'][0]!=pb[n-1]['主题'][0] and pb[n+1]['问题来源方式'] in ('上推','溯源')
    if ok and pb[n+2]['问题来源方式']=='顺推': strict.append(n)
    if ok and int(pb[n+2]['年份'])>int(pb[n+1]['年份']): broad.append(n)
print('   strict',len(strict),'/9',strict,' broad',len(broad),'/9',broad)

print('9. After each Gemini question, does the next (Claude) question move later? coded 顺推?')
Y={n:int(pb[n]['年份']) for n in pb}
for y28 in (1952,2020):
    YY=dict(Y); YY[28]=y28
    back=[n for n in range(4,32,3) if n+1<=31 and YY[n]<YY[n-1]]
    print(f'   Q028={y28}: Gemini backward {back}; next later {[n+1 for n in back if YY[n+1]>YY[n]]}; next coded 顺推 {[n+1 for n in back if pb[n+1]["问题来源方式"]=="顺推"]}')
cl=[n for n in range(5,32,3)]
print('   Claude questions later than previous:',sum(Y[n]>Y[n-1] for n in cl),'/',len(cl))


print('10. Self-rating bias after removing each rater\'s overall leniency (D1-D6 mean per text)')
from fractions import Fraction
def sc(n,e,ds):
    # exact arithmetic (v4): float rounding turned -0.275 into -0.27
    v=[Fraction(D[n][f'{e}_D{d}']) for d in ds if D[n][f'{e}_D{d}'] not in ('','NA','-')]; return st.mean(v) if v else None
def rel(e,a,ds):
    """mean score rater e gives to author a, minus the mean e gives to the other two authors"""
    m=lambda x: st.mean(s for n in range(2,32) if D[n]['作者']==x for s in [sc(n,e,ds)] if s is not None)
    return m(a)-st.mean(m(x) for x in R if x!=a)
for ds,lab in (([1,2,3,4,5,6],'D1-D6'),([3],'D3')):
    for e in R:
        own=rel(e,e,ds); others=st.mean(rel(r,e,ds) for r in R if r!=e)
        print(f'   {lab} rater {e}: self relative {float(own):+.3f}, others give {float(others):+.3f}, bias {own-others} = {float(own-others):+.4f}')
print('11. Rater agreement on D5 (Spearman between raters, 29 texts)')
def rho(a,b):
    ra,rb=rank(a),rank(b); ma,mb=st.mean(ra),st.mean(rb)
    return sum((x-ma)*(y-mb) for x,y in zip(ra,rb))/((sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))**.5)
v={e:[float(D[n][f'{e}_D5']) for n in range(2,31)] for e in R}
for a,b in (('GPT','Gemini'),('GPT','Claude'),('Gemini','Claude')): print(f'   {a}-{b}: {rho(v[a],v[b]):+.3f}')

print('12. Length (characters) vs D2: overall, rank-centred by author, within author')
def pearson(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/((sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5)
def centred(x,g):
    r=rank(x); m={k:st.mean([v for v,h in zip(r,g) if h==k]) for k in set(g)}; return [v-m[h] for v,h in zip(r,g)]
ns=list(range(2,32)); au=[D[n]['作者'] for n in ns]
ch=[int(pb[n]['字数']) for n in ns]; d2=[sum(float(D[n][f'{e}_D2']) for e in R) for n in ns]
print(f"   overall {rho(ch,d2):.3f}, centred {pearson(centred(ch,au),centred(d2,au)):.3f}, "+', '.join(f"{a} {rho([c for c,x in zip(ch,au) if x==a],[v for v,x in zip(d2,au) if x==a]):.3f}" for a in R))
