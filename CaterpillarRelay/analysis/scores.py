import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
import csv, json, statistics as st, datetime
rows=list(csv.DictReader(open(os.path.join(WS,'评价','汇总','三家评分合并.csv'),encoding='utf-8-sig')))
comp={r['n']:r for r in json.load(open(os.path.join(OUTD,'compliance.json')))}
R=['Claude','GPT','Gemini']
def cons(r,ds): 
    v=[float(r[f'{e}_D{d}']) for e in R for d in ds if r[f'{e}_D{d}'] not in ('','NA','-')]
    return st.mean(v) if v else None
D={int(r['原棒号']):r for r in rows}
def rank(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); rk=[0]*len(x); i=0
    while i<len(x):
        j=i
        while j+1<len(x) and x[s[j+1]]==x[s[i]]: j+=1
        for k in range(i,j+1): rk[s[k]]=(i+j)/2+1
        i=j+1
    return rk
def rho(a,b):
    ra,rb=rank(a),rank(b); ma,mb=st.mean(ra),st.mean(rb)
    return sum((x-ma)*(y-mb) for x,y in zip(ra,rb))/((sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))**.5)
res={n:cons(D[n],[1,2,3,4]) for n in D}; q={n:cons(D[n],[5,6]) for n in D if n<31}; d5={n:cons(D[n],[5]) for n in D if n<31}
# question quality of baton n (asker) vs research of n+1
pairs=[(d5[n],res[n+1]) for n in range(2,31)]
print('rho(D5 of asker n, research n+1)=',round(rho([a for a,b in pairs],[b for a,b in pairs]),2))
pairs=[(q[n],res[n+1]) for n in range(2,31)]
print('rho(D5D6 of asker n, research n+1)=',round(rho([a for a,b in pairs],[b for a,b in pairs]),2))
# within authors (residualize by author mean)
am={a:st.mean(res[n] for n in res if D[n]['作者']==a) for a in R}
pr=[(d5[n],res[n+1]-am[D[n+1]['作者']]) for n in range(2,31)]
print('rho(D5 asker, research n+1 minus author mean)=',round(rho([a for a,b in pr],[b for a,b in pr]),2))
# links vs D3
L=[comp[n]['links'] for n in range(2,32)]; d3=[cons(D[n],[3]) for n in range(2,32)]
print('rho(links,D3)=',round(rho(L,d3),2), ' rho(chars,D2)=',round(rho([comp[n]['chars'] for n in range(2,32)],[cons(D[n],[2]) for n in range(2,32)]),2))
# question length vs D5
ql={n:comp[n]['q_next_len'] for n in range(2,31)}
print('rho(qlen,D5)=',round(rho([ql[n] for n in range(2,31)],[d5[n] for n in range(2,31)]),2),' rho(qlen,D6)=',round(rho([ql[n] for n in range(2,31)],[cons(D[n],[6]) for n in range(2,31)]),2))
for a in R:
    ns=[n for n in range(2,31) if D[n]['作者']==a]
    print(a,'D5',round(st.mean(d5[n] for n in ns),2),'D6',round(st.mean(cons(D[n],[6]) for n in ns),2),'research',round(st.mean(res[n] for n in D if D[n]['作者']==a),2))
# ---- v2 (review round 1): rank-centred within-group correlations, others-only scores ----
def pearson(a,b):
    ma,mb=st.mean(a),st.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/((sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5)
def rho_centered(a,b,g):
    """rank both columns over all units, subtract the group-mean rank, then Pearson."""
    ra,rb=rank(a),rank(b)
    ga={k:st.mean([r for r,gg in zip(ra,g) if gg==k]) for k in set(g)}
    gb={k:st.mean([r for r,gg in zip(rb,g) if gg==k]) for k in set(g)}
    return pearson([r-ga[gg] for r,gg in zip(ra,g)],[r-gb[gg] for r,gg in zip(rb,g)])
ns=list(range(2,32)); au=[D[n]['作者'] for n in ns]; rs=[res[n] for n in ns]
print('v2 links~D3 all',round(rho(L,d3),3),'rank-centred by author',round(rho_centered(L,d3,au),3))
for a in R:
    idx=[i for i,x in enumerate(au) if x==a]; print('   within',a,round(rho([L[i] for i in idx],[d3[i] for i in idx]),3))
print('v2 links~research mean all',round(rho(L,rs),3),'rank-centred',round(rho_centered(L,rs,au),3))
nxt=[D[n+1]['作者'] for n in range(2,31)]
a5=[d5[n] for n in range(2,31)]; a56=[q[n] for n in range(2,31)]; rn=[res[n+1] for n in range(2,31)]
print('v2 D5->next research',round(rho(a5,rn),3),'centred by next answerer',round(rho_centered(a5,rn,nxt),3))
print('v2 D5D6->next research',round(rho(a56,rn),3),'centred by next answerer',round(rho_centered(a56,rn,nxt),3))
print('v2 D5 means at 8.33/8.67:',sum(1 for x in a5 if round(x,2) in (8.33,8.67)),'/',len(a5))
def sc(n,ds,raters):
    v=[float(D[n][f'{e}_D{d}']) for e in raters for d in ds if D[n][f'{e}_D{d}'] not in ('','NA','-')]
    return st.mean(v) if v else None
print('v2 author  research(all) research(others) question(all) question(others)')
for a in ['GPT','Gemini','Claude']:
    mine=[n for n in ns if D[n]['作者']==a]; oth=[e for e in R if e!=a]
    qa=[sc(n,[5,6],R) for n in mine if n<31]; qo=[sc(n,[5,6],oth) for n in mine if n<31]
    print('  ',a,round(st.mean(sc(n,[1,2,3,4],R) for n in mine),3),round(st.mean(sc(n,[1,2,3,4],oth) for n in mine),3),
          round(st.mean(qa),3),round(st.mean(qo),3))
print('v2 per-rater mean total (D1-D6) by author:')
for e in R:
    print('   rater',e,{a:round(st.mean(sc(n,[1,2,3,4,5,6],[e]) for n in ns if D[n]['作者']==a),2) for a in ['GPT','Gemini','Claude']})
# timeline
mt=json.load(open(os.path.join(OUTD,'mtimes.json')))
f=lambda ms: datetime.datetime.utcfromtimestamp(ms/1000).strftime('%m-%d %H:%M')
print('protocol modified',f(mt['协议.md']),'start inbox002',f(mt['inbox/002_GPT_待答.md']),'end relay034',f(mt['relay/034_Claude.md']),'qlist',f(mt['问题列表.md']))
M={1:'Claude',2:'GPT',0:'Gemini'}
lat={a:[] for a in R}
for n in range(2,32):
    l=(comp[n]['mt_relay']-comp[n]['mt_inbox_in'])/60000; lat[comp[n]['who']].append(l)
for a in R: print(a,'latency median',round(st.median(lat[a]),1),'min',round(min(lat[a]),1),'max',round(max(lat[a]),1),'mean excl stalls',round(st.mean([x for x in lat[a] if x<60]),1))
print('total h',(mt['relay/034_Claude.md']-mt['inbox/002_GPT_待答.md'])/3.6e6, ' excluding stalls', ((mt['relay/034_Claude.md']-mt['inbox/002_GPT_待答.md'])/60000-117-409)/60)
for n in range(2,35):
    who=M[n%3]; print(n,who,f(mt[f'inbox/{n:03d}_{who}_待答.md']),'->',f(mt[f'relay/{n:03d}_{who}.md']))
