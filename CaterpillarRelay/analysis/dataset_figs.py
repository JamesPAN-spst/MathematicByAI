import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
"""Build per-baton dataset and figures for the workflow paper.
Inputs: compliance.json, links.json, qfeatures.json, mtimes.json, merged score CSV.
Manual coding (move type, link source) is defined below and documented in the paper."""
import json, csv, statistics as st, datetime, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
OUT=sys.argv[1]
fm.fontManager.addfont('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
plt.rcParams.update({'font.family':'Noto Sans CJK SC','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
  'axes.edgecolor':'#999999','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.6})
C={'Claude':'#257de0','GPT':'#f47230','Gemini':'#00b894'}
MK={'Claude':'o','GPT':'s','Gemini':'^'}
W=OUTD+'/'
comp={r['n']:r for r in json.load(open(W+'compliance.json'))}
lk=json.load(open(W+'links.json')); Q={int(k):v for k,v in lk['Q'].items()}
qf=json.load(open(W+'qfeatures.json')); Y={int(k):v for k,v in qf['Y'].items()}; TH={int(k):v for k,v in qf['TH'].items()}
mt=json.load(open(W+'mtimes.json'))
rows=list(csv.DictReader(open(os.path.join(WS,'评价','汇总','三家评分合并.csv'),encoding='utf-8-sig')))
D={int(r['原棒号']):r for r in rows}
R=['Claude','GPT','Gemini']; M={1:'Claude',2:'GPT',0:'Gemini'}
def cons(n,ds):
    v=[float(D[n][f'{e}_D{d}']) for e in R for d in ds if D[n].get(f'{e}_D{d}') not in (None,'','NA','-')]
    return round(st.mean(v),2) if v else None
# manual coding of how question n was derived (asked by baton n-1)
MOVE={3:'侧枝',4:'上推',5:'顺推',6:'侧枝',7:'溯源',8:'顺推',9:'聚焦',10:'换地域',11:'扩展',12:'侧枝',13:'溯源',14:'顺推',15:'侧枝',16:'溯源',17:'顺推',18:'侧枝',19:'上推',20:'反例',21:'聚焦',22:'上推',23:'顺推',24:'聚焦',25:'落地',26:'顺推',27:'侧枝',28:'上推',29:'反例',30:'侧枝',31:'上推'}
SRC={3:'研',4:'知',5:'研',6:'研',7:'知',8:'研',9:'知',10:'知',11:'研',12:'知',13:'知',14:'研',15:'知',16:'知',17:'研',18:'研',19:'研',20:'研',21:'研',22:'研',23:'研',24:'研',25:'研',26:'研',27:'研',28:'研',29:'研',30:'研',31:'知'}
ds=[]
for n in range(2,32):
    c=comp[n]
    ds.append(dict(棒号=n,作者=c['who'],出题者=M[(n-1)%3],主题=TH[n],年份=Y[n],
        用时_分=round((c['mt_relay']-c['mt_inbox_in'])/60000,1),字数=c['chars'],链接=c['links'],
        研究分_D1D4=cons(n,[1,2,3,4]),D3=cons(n,[3]),本棒出题_D5=cons(n,[5]) if n<31 else None,本棒出题_D6=cons(n,[6]) if n<31 else None,
        问题来源方式=MOVE.get(n,'种子'),链接来源=SRC.get(n,'—'),问题字数=len(Q[n])))
json.dump(ds,open(os.path.join(OUTD,'per_baton.json'),'w'),ensure_ascii=False,indent=1)
with open(os.path.join(OUTD,'per_baton.csv'),'w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(ds[0].keys())); w.writeheader(); w.writerows(ds)
# summary by asker of move types and sources
for a in R:
    ms=[MOVE[n] for n in MOVE if M[(n-1)%3]==a]; ss=[SRC[n] for n in SRC if M[(n-1)%3]==a]
    from collections import Counter; print(a,Counter(ms),Counter(ss))

# Fig 1 timeline
t0=datetime.datetime(2026,12,10,2,0,tzinfo=datetime.timezone.utc)
h=lambda ms:(ms/1000-t0.timestamp())/3600
fig,ax=plt.subplots(figsize=(6.3,3.4))
for n in range(2,35):
    who=M[n%3]; a=h(mt[f'inbox/{n:03d}_{who}_待答.md']); b=h(mt[f'relay/{n:03d}_{who}.md'])
    ax.barh(n,b-a,left=a,height=0.72,color=C[who],edgecolor='white',linewidth=0.5)
from matplotlib.patches import Patch
handles=[Patch(color=C[w],label=w) for w in R]
ax.axvline(h(mt['协议.md']),color='#666666',lw=1,ls='--'); ax.text(h(mt['协议.md'])+0.1,3.2,'加入 30 题上限',color='#666666',fontsize=8)
ax.annotate('002：等待授权约 2 小时',xy=(2.1,2),xytext=(5.6,4.5),fontsize=8,color='#191919',arrowprops=dict(arrowstyle='-',color='#999999',lw=0.8))
ax.annotate('008：定时任务未触发约 6.8 小时',xy=(8.5,8),xytext=(5.6,13.5),fontsize=8,color='#191919',arrowprops=dict(arrowstyle='-',color='#999999',lw=0.8))
ax.set_ylim(35,1); ax.set_xlim(0,15); ax.set_xlabel('2026-12-10，UTC 时'); ax.set_ylabel('棒号')
ax.set_xticks(range(0,16,2)); ax.set_xticklabels([f'{2+x:02d}:00' for x in range(0,16,2)])
ax.legend(handles=handles,frameon=False,loc='lower left',ncol=3,fontsize=8); ax.grid(axis='y',visible=False)
fig.tight_layout(); fig.savefig(OUT+'/fig1_timeline.pdf'); plt.close(fig)

# Fig 2 year anchor path with theme bands
fig,ax=plt.subplots(figsize=(6.3,3.9))
bands=[(2,2,'历法'),(3,5,'争议选举裁决'),(6,11,'选票保密与版式'),(12,14,'联合提名'),(15,17,'应急选举'),(18,21,'选举人产生'),(22,27,'国会清点'),(28,29,'选举人自由'),(30,31,'候选人死亡')]
for i,(a,b,l) in enumerate(bands):
    ax.axvspan(a-0.5,b+0.5,color='#f2f2f2' if i%2==0 else 'white',zorder=0,lw=0)
    ax.text((a+b)/2,1.015+0.065*(i%2),l,ha='center',va='bottom',fontsize=7,color='#666666',transform=ax.get_xaxis_transform(),clip_on=False)
xs=list(range(2,32)); ax.plot(xs,[Y[n] for n in xs],color='#bbbbbb',lw=1.2,zorder=1)
for n in xs:
    a=M[(n-1)%3] if n>2 else 'Claude'
    ax.scatter(n,Y[n],s=34,marker=MK[a],color=C[a],edgecolor='white',linewidth=1.2,zorder=3)
for a in R: ax.scatter([],[],marker=MK[a],color=C[a],label=f'{a} 出的题')
ax.axvline(9.5,color='#666666',lw=0.8,ls=':'); ax.text(9.6,1765,'自 Q010 起为美国',fontsize=7.5,color='#666666')
ax.set_xlim(1.4,31.6); ax.set_ylim(1740,2040); ax.set_xlabel('问题编号（= 作答棒号）'); ax.set_ylabel('问题所指年份')
ax.legend(frameon=False,loc='lower right',fontsize=8); ax.grid(axis='x',visible=False)
fig.tight_layout(); fig.savefig(OUT+'/fig2_year_path.pdf'); plt.close(fig)

# Fig 3 similarity decay
lag={int(k):v for k,v in lk['lag'].items()}; ALLP=lk['allpairs']
fig,ax=plt.subplots(figsize=(5.4,2.6))
ks=sorted(lag); ax.plot(ks,[lag[k] for k in ks],color=C['Claude'],lw=2,marker='o',ms=5,markeredgecolor='white')
ax.axhline(ALLP,color='#666666',lw=1,ls='--'); ax.text(12.3,ALLP+0.006,f'全部问题两两平均 {ALLP:.3f}',ha='right',fontsize=8,color='#666666')
ax.set_xlabel('两问相隔的棒数'); ax.set_ylabel('汉字二元组余弦相似度'); ax.set_xticks(ks); ax.set_ylim(0,0.2)
ax.grid(axis='x',visible=False); fig.tight_layout(); fig.savefig(OUT+'/fig3_similarity_lag.pdf'); plt.close(fig)

# Fig 4 consensus scores by author: research vs question
fig,ax=plt.subplots(figsize=(5.2,2.6))
dims=['D1','D2','D3','D4','D5','D6']
for i,a in enumerate(R):
    ns=[n for n in D if D[n]['作者']==a]
    vals=[st.mean(cons(n,[int(d[1])]) for n in ns if cons(n,[int(d[1])]) is not None) for d in dims]
    ax.plot([x+(i-1)*0.12 for x in range(6)],vals,marker=MK[a],color=C[a],ls='none',ms=7,markeredgecolor='white',label=a)
ax.set_xticks(range(6)); ax.set_xticklabels(['D1 回应','D2 质量','D3 真实','D4 过程','D5 建设性','D6 创新性'])
ax.axvspan(3.5,5.5,color='#f2f2f2',zorder=0,lw=0); ax.text(4.5,4.65,'出题',ha='center',fontsize=8,color='#666666'); ax.text(1.5,4.65,'研究',ha='center',fontsize=8,color='#666666')
ax.set_ylim(4.5,10); ax.set_xlim(-0.4,5.5); ax.set_ylabel('三家共识均分'); ax.legend(frameon=False,fontsize=8,loc='lower center',bbox_to_anchor=(0.5,1.0),ncol=3); ax.grid(axis='x',visible=False)
fig.tight_layout(); fig.savefig(OUT+'/fig4_scores.pdf'); plt.close(fig)
print('ok')
