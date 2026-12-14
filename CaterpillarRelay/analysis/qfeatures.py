import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
import json, re
d=json.load(open(os.path.join(OUTD,'links.json'))); Q={int(k):v for k,v in d['Q'].items()}
M={1:'Claude',2:'GPT',0:'Gemini'}
asker=lambda n: M[(n-1)%3]
Y={2:1752,3:1754,4:1770,5:1868,6:1872,7:1856,8:1872,9:1872,10:1889,11:1888,12:1911,13:1890,14:1896,15:1836,16:1803,17:1824,18:1828,19:1813,20:1832,21:1868,22:1865,23:1877,24:1887,25:1960,26:2022,27:1969,28:1952,29:2016,30:1912,31:1932}
CTRY={n:('UK' if n<=9 else 'US') for n in Q}; CTRY[7]='AU/UK'
# v3: country_change = the question brings in a country not covered by the previous question
# (Q008 returning from AU/UK to UK is not counted).
TH={2:'A 历法',3:'B 争议选举裁决',4:'B',5:'B',6:'C 选票保密与版式',7:'C',8:'C',9:'C',10:'C',11:'C',12:'D 联合提名',13:'D',14:'D',15:'E 应急选举',16:'E',17:'E',18:'F 选举人产生方式',19:'F',20:'F',21:'F',22:'G 国会清点',23:'G',24:'G',25:'G',26:'G',27:'G/H',28:'H 选举人自由',29:'H',30:'I 候选人死亡',31:'I'}
feat={'为何':r'为何|为什么','如何':r'如何|怎样|怎么','事实':r'多少|哪些|谁|何时|哪个|什么','是否':r'是否','可查证':r'可查证|可量化|可从|史料|数据'}
rows=[]
for n in range(3,32):
    f={k:len(re.findall(v,Q[n])) for k,v in feat.items()}
    rows.append(dict(n=n,asker=asker(n),len=len(Q[n]),dy=Y[n]-Y[n-1],theme_change=TH[n][0]!=TH[n-1][0],country_change=bool(set(CTRY[n].split('/'))-set(CTRY[n-1].split('/'))),cos=d['cons'][n-3],**f))
import statistics as st
for a in ['GPT','Gemini','Claude']:
    rs=[r for r in rows if r['asker']==a]
    fw=sum(r['dy']>0 for r in rs); bw=sum(r['dy']<0 for r in rs); eq=sum(r['dy']==0 for r in rs)
    print(a,'n=',len(rs),'len mean',round(st.mean(r['len'] for r in rs)),'cos mean',round(st.mean(r['cos'] for r in rs),3),
      'later/equal/earlier',fw,eq,bw,'theme changes',sum(r['theme_change'] for r in rs),'new country',sum(r['country_change'] for r in rs),
      {k:sum(r[k]>0 for r in rs) for k in feat})
for r in rows: print(r['n'],r['asker'],r['dy'],r['theme_change'],r['country_change'],TH[r['n']])
json.dump(dict(rows=rows,Y=Y,TH=TH,CTRY=CTRY),open(os.path.join(OUTD,'qfeatures.json'),'w'),ensure_ascii=False,indent=1)

# v3: sensitivity of year direction to the main year chosen for Q028 (1952 Ray v. Blair vs 2020 Chiafalo)
for y28 in (1952,2020):
    YY=dict(Y); YY[28]=y28
    print('Q028 main year',y28,{a:tuple(sum(f(YY[n]-YY[n-1]) for n in range(3,32) if asker(n)==a) for f in (lambda d:d>0,lambda d:d==0,lambda d:d<0)) for a in ['GPT','Gemini','Claude']})
