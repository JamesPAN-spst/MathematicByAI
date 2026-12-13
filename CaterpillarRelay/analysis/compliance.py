import os
HERE=os.path.dirname(os.path.abspath(__file__))
WS=os.path.join(HERE,'..','workspace')
OUTD=os.path.join(HERE,'out')
import re, os, json, sys, datetime
S=sys.argv[1]
mt=json.load(open(sys.argv[2]))  # relative path -> mtimeMs
def rd(p): return open(os.path.join(S,p),encoding='utf-8').read()
M={1:'Claude',2:'GPT',0:'Gemini'}
def name(n): return M[n%3]
def sec(text, h):
    # return body of "## h" section (level 2 or 3)
    m=re.search(r'^#{2,3}\s*'+re.escape(h)+r'\s*\n(.*?)(?=^#{1,3}\s|\Z)', text, re.S|re.M)
    return m.group(1).strip() if m else None
norm=lambda s: re.sub(r'\s+','',s or '')
ql=rd('问题列表.md')
qlines={int(m.group(1)):(m.group(2),m.group(3).strip()) for m in re.finditer(r'^- (\d{3})（(\w+)作答）：(.*)$',ql,re.M)}
rows=[]
REQ=['收到的问题','研究结果','结论摘要','有依据的部分','推测的部分','没能回答的部分','下一个问题','为什么从这里引出它']
for n in range(2,32):
    who=name(n); r=rd(f'relay/{n:03d}_{who}.md'); ib=rd(f'inbox/{n:03d}_{who}_待答.md')
    nxt=rd(f'inbox/{n+1:03d}_{name(n+1)}_待答.md')
    hdr=r.splitlines()[0]
    hm=re.match(r'# 第 ?(\d+) ?棒 ?· ?(\w+) ?· ?(.*)',hdr)
    ver=re.search(r'^模型版本[:：]\s*(.*)$',r,re.M)
    missing=[h for h in REQ if sec(r,h) is None]
    q_in=sec(ib,'问题'); q_recv=sec(r,'收到的问题'); q_next=sec(r,'下一个问题'); q_nextin=sec(nxt,'问题')
    inbox_secs=re.findall(r'^##\s*(.+)$',nxt,re.M)
    links=re.findall(r'https?://[^\s\)\]>」”]+',r)
    tags={t:len(re.findall(r'\['+t,r)) for t in ['文献','数据','推导','计算','公认事实']}
    tags['文献/数据']=len(re.findall(r'\[文献/数据\]|\[文献\]|\[数据\]',r))
    body=sec(r,'研究结果') or ''
    rows.append(dict(n=n,who=who,hdr_ok=bool(hm and int(hm.group(1))==n and hm.group(2)==who),hdr_time=hm.group(3) if hm else hdr,
        version=ver.group(1) if ver else None,missing=missing,
        recv_verbatim=norm(q_in)==norm(q_recv),next_match=norm(q_next)==norm(q_nextin),
        qlist_ok=(n in qlines and qlines[n][0]==who and norm(qlines[n][1])==norm(q_in)),
        inbox_secs=inbox_secs, inbox_extra=[s for s in inbox_secs if s.strip() not in ('问题','为什么从这里引出它','提醒')],
        q_next_len=len(q_next or ''), q_next_qmarks=(q_next or '').count('？')+(q_next or '').count('?'),
        chars=len(r), links=len(links), uniq_domains=len(set(re.sub(r'https?://([^/]+).*',r'\1',l) for l in links)),
        tags=tags,
        mt_relay=mt.get(f'relay/{n:03d}_{who}.md'), mt_inbox_in=mt.get(f'inbox/{n:03d}_{who}_待答.md'), mt_inbox_out=mt.get(f'inbox/{n+1:03d}_{name(n+1)}_待答.md')))
json.dump(rows,open(os.path.join(OUTD,'compliance.json'),'w'),ensure_ascii=False,indent=1)
for x in rows:
    lat=(x['mt_relay']-x['mt_inbox_in'])/60000
    print(f"{x['n']:03d} {x['who']:6s} hdr={int(x['hdr_ok'])} miss={','.join(x['missing']) or '-'} recv={int(x['recv_verbatim'])} next={int(x['next_match'])} ql={int(x['qlist_ok'])} extra={x['inbox_extra']} qlen={x['q_next_len']} ?={x['q_next_qmarks']} chars={x['chars']} links={x['links']} dom={x['uniq_domains']} lat={lat:.0f}m order={'ok' if x['mt_relay']<=x['mt_inbox_out'] else 'BAD'} ver={x['version']}")
