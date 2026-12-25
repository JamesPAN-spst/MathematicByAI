"""JamesGCG. Only GPT runs the coordinator. No network, no third-party imports for sync."""
from pathlib import Path
import re, json, hashlib, os, sys, tempfile
from datetime import datetime
BASE = Path(__file__).resolve().parent
ROLES = ("GPT", "Claude", "Gemini")
PEERS = ROLES[1:]
PREFIX = dict(zip(ROLES, "PCG"))
LIMITS = (25,20,20,15,10,10)
END = "<!-- END -->"
PRODUCT = "JamesGCG_光致形变降阻实验设计.pdf"
LABEL = {"A":"独立提出 7–10 个材料区间","B":"仅给另外两家的全部候选评分","C":"分别论证前五项","P":"同版双审通过，等待排版与逐页核验","F":"已交付，停止轮询","H":"三轮后仍有未决问题，停止并报告"}
for i in range(1,4):
    LABEL.update({f"D{i}":f"GPT 编写第 {i} 版实验设计",f"V{i}":f"两家分别审阅第 {i} 版",f"X{i}":f"GPT 逐条回应第 {i} 轮意见"})

def need(ok,msg):
    if not ok: raise ValueError(msg)
def get(f):
    return f.read_text(encoding="utf-8-sig")
def h(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")
def put(f,s):
    data = s.rstrip().replace("\r\n","\n")+"\n"
    if f.exists() and f.read_bytes()==data.encode(): return
    f.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=f.parent, delete=False, mode="w", encoding="utf-8",newline="\n") as out:
        out.write(data)
    os.replace(out.name,f)

def actors(k):
    if k in ("A","B","C"): return ROLES
    if k.startswith("V"): return PEERS
    if k[0] in "DX": return ROLES[:1]
    return ()

def file(k,r):
    return BASE/"sealed"/k/("实验设计.md" if k.startswith("D") else r+".md")
def path(f):
    return f.relative_to(BASE).as_posix()
def inbox(r,k):
    return BASE/"work"/r/(k+".md")
def heads(s):
    return list(re.finditer(r"^##[ \t]+([PCG]\d\d)[ \t]+([^\n]+)$",s,re.M))
def sections(s):
    a=heads(s)
    return [(v[1],v[2],s[v.end():a[i+1].start() if i+1<len(a) else len(s)]) for i,v in enumerate(a)]
def proposals():
    return {i:(r,t) for r in ROLES for i,t,b in sections(get(file("A",r)))}
def scores(s,required):
    vals={}
    for line in s.splitlines():
        if not line.strip().startswith("|"): continue
        row=[v.strip() for v in line.strip().strip("|").split("|")]
        if not row or row[0] in ("ID","编号") or re.fullmatch("[-: ]+",row[0]):continue
        need(len(row)==8,"每条评分必须八列，理由里不要用竖线")
        i=row[0]
        need(i in required and i not in vals,f"自评、重复或未知编号 {i}")
        need(all(v.isdecimal() and 0<=int(v)<=m for v,m in zip(row[1:7],LIMITS)),i+" 分项错误")
        need(len(row[-1])>=10, i+" 补足理由")
        vals[i]=list(map(int,row[1:7]))
    need(set(vals)==required, "缺评 "+", ".join(sorted(required-set(vals))))
    return vals
def field(s,label):
    m=re.findall(r"^"+re.escape(label)+r"[：:][ \t]*(.+?)\s*$",s,re.M)
    need(len(m)==1, "须单独写一行 "+label+"：…")
    return m[0].strip()
def draft(n):
    return file("D"+str(n),"GPT")
def review(k,r):
    return field(get(file(k,r)),"判定")
def validate(k,r,s,st):
    if k=="A":
        parts=sections(s)
        need(7<=len(parts)<=10,"需 7–10 项，以 ## "+PREFIX[r]+"01 名称 开始")
        for j,(i,t,b) in enumerate(parts,1):
            need(i==PREFIX[r]+f"{j:02d}",f"{i} 的前缀或顺序错误")
            for key in ["区间","形变","降阻","现实","反证","来源"]:
                need(re.search(r"^[-*] "+key+r"[：:][ \t]*\S", b,re.M),f"{i} 缺少 - {key}：")
            need(re.search(r"^[-*] 区间[：:].*\d",b,re.M) and re.search(r"https?://|10\.\d{4,9}/",b),i+" 区间行缺少数值或正文缺少来源链接")
    elif k=="B":
        scores(s,{i for i,(owner,t) in proposals().items() if owner!=r})
    elif k=="C":
        a=sections(s)
        need([i for i,t,b in a]==st["five"],"须按公布名次逐项用 ## ID 名称 开头")
        for i,t,b in a:
            for word in ("机理","估算","实验","风险","判定","来源"):
                need(word in b,i+" 缺 "+word)
    elif k[0]=="D":
        need(s.startswith("# ") and re.search(r"(?m)^(?:JamesGCG|\*\*JamesGCG\*\*)[ \t]*$",s),"首行标题和单独的 JamesGCG 署名必需")
        for word in ["理论","工具","测量","数据处理","参考文献"]+st["five"]:
            need(word in s, "正文缺 "+word)
        if k[1]!="1": need(s!=get(draft(int(k[1])-1)).strip(),"退修稿未变更")
    elif k[0]=="V":
        need(field(s,"版本")==h(draft(k[1])),"请审阅指定版本，并填写完整 SHA256")
        need(field(s,"判定") in ("通过","需修改"), "判定须写 通过 或 需修改")
        need((field(s,"判定")=="通过")== (field(s,"明显错误")=="无"),"判定与明显错误栏矛盾，须补正")
        for word in ("理论","工具","测量","数据处理","明显错误"):
            need(word in s,"缺少审查项 "+word)
    elif k[0]=="X":
        need(field(s,"版本")==h(draft(k[1])),"版本错误")
        vote=field(s,"决定")
        passed=all(review("V"+k[1],a)=="通过" for a in PEERS)
        need(all(a in s for a in PEERS),"请分别回应两方")
        if vote=="定稿":
            need(passed and field(s,"明显错误")=="无","须同版双通过且无明显错误")
        else:
            need(vote==("修订" if k[1]!="3" else "受阻"),"未能定稿时，前两轮写修订，第三轮写受阻")
def rank():
    ps=proposals()
    points={r:scores(get(file("B",r)),{i for i,(owner,t) in ps.items() if owner!=r}) for r in ROLES}
    rows=[]
    for i,(owner,t) in ps.items():
        z=[(r,p[i]) for r,p in points.items() if i in p]
        need(len(z)==2 and all(r!=owner for r,v in z),"计票异常")
        sums=[sum(col) for col in zip(*(v for r,v in z))]
        rows.append(((-sum(sums),-sums[0],-sums[1],-sums[2],i),i,t,z))
    rows.sort()
    out=["# 两家外评分数与前五","", "按未取整均分排序。同分依次比机理、可测、制造分之和，再按编号。缺席不计零，收齐才计算。", "",
        "| 名次 | 编号 | 体系 | 两个外评总分 | 平均 |","|---:|---|---|---|---:|"]
    for ix,(key,i,t,z) in enumerate(rows,1):
        votes=" / ".join(f"{r} {sum(v)}" for r,v in z)
        title=t.replace("|","／")
        out.append(f"| {ix} | {i} | {title} | {votes} | {-key[0]/2:g} |")
    five=[item[1] for item in rows[:5]]
    out[2]="前五依次为 **"+"、".join(five)+"**。"+out[2]
    return five,"\n".join(out)
def ledger():
    f=BASE/"state.json"
    st=json.loads(get(f)) if f.exists() else {"stage":"A","locked":{},"log":[]}
    for rel,sha in st["locked"].items():
        p=BASE/rel
        need(p.is_file() and h(p)==sha,"冻结文件缺失或有改动，先核查："+rel)
    return st
def log(st,t):
    st["log"].append(now()+"　"+t)
def save(st):
    put(BASE/"state.json",json.dumps(st,ensure_ascii=False,indent=2))
def freeze(st,f,s):
    if f.exists():need(get(f).strip()==s.strip(),"封存文件冲突 "+path(f))
    put(f,s)
    st["locked"][path(f)]=h(f)
def advance(st):
    k=st["stage"]
    if k=="B":
        st["five"],table=rank()
        freeze(st,BASE/"排名.md",table)
    if k[0]=="X":
        n=int(k[1])
        mode=field(get(file(k,"GPT")),"决定")
        if mode=="定稿": st["final"]=n
        nk={"定稿":"P","修订":f"D{n+1}","受阻":"H"}[mode]
    elif k[0]=="D":nk="V"+k[1]
    elif k[0]=="V":nk="X"+k[1]
    else:nk={"A":"B","B":"C","C":"D1"}[k]
    st["stage"]=nk
    log(st,"进入 "+nk+"　"+LABEL[nk])
def body(st,r,err):
    k=st["stage"]
    if k in ("H","F"):return "停止本项目定时任务。"+LABEL[k]
    if k=="P":return "按 GPT指南.md 进行终检与交付。" if r=="GPT" else "双审已通过，等待 GPT 排版。"
    if r not in actors(k) or path(file(k,r)) in st["locked"]:return "等待其他角色，无需写入。"
    f=inbox(r,k)
    extra=""
    if k=="A":extra=f"只读协议。编号从 {PREFIX[r]}01 开始，按实际数量连续编号，最后一项为 {PREFIX[r]}07 至 {PREFIX[r]}10 之一。禁止预读其他提案。"
    if k=="B":
        ids="、".join(i for i,(o,t) in proposals().items() if o!=r)
        extra="只读另外两家的 "+ " 和 ".join(path(file("A",a)) for a in ROLES if a!=r)+"。逐项评 "+ids+"。"
    if k=="C":extra="读取 排名.md、sealed/A 和 sealed/B。按名次依序写 "+"、".join(st["five"])+"。不读其他 C 稿。"
    if k[0]=="D":extra="汇总三方 A、B、C、排名及历轮意见。遵循 设计要求.md 和 GPT指南.md。"
    if k[0] in "VX":
        extra="请逐字核对 "+path(draft(k[1]))+"。首行填\n\n版本："+h(draft(k[1]))
        if k[0]=="V":
            extra+="\n\n按 协议.md 及 设计要求.md 审查。不要读另一方本轮意见。"
            if k[1]!="1":extra+=f" 可核对上一轮 sealed/X{int(k[1])-1}/GPT.md 和自己的旧意见。"
        else:extra+="\n\n读取 sealed/V"+k[1]+" 下两份意见，按 GPT指南.md 回应。"
    fix=("\n\n退回原因："+err+"\n退回稿指纹："+h(f)) if err else ""
    return f"当前任务 {k}　{LABEL[k]}\n\n写入 {path(f)}。末尾独立一行 <!-- END -->。如已完整提交且未被退回，等待 GPT 收件，不要覆写。\n\n"+extra+fix
def pages(st,errors):
    k=st["stage"]
    lines=["# JamesGCG · 进度记录","",f"当前阶段 **{k}　{LABEL[k]}**。以 GPT 最近一次收件为准。", ""]
    if "five" in st:lines+=["前五　"+"、".join(st["five"])+"　[完整排名](排名.md)",""]
    for r in ROLES:
        if k in ("H","F"):state=LABEL[k]
        elif k=="P" and r=="GPT":state="等待核验与发布"
        elif r not in actors(k):state="等待"
        elif path(file(k,r)) in st["locked"]:state="已封存"
        elif r in errors:state="待修正，查看个人任务"
        else:state="待交 "+path(inbox(r,k))
        lines.append("- "+r+"　"+state)
        put(BASE/"tasks"/(r+".md"),f"# {r} · JamesGCG · {k}\n\n"+body(st,r,errors.get(r)))
    lines+=["","## 交接历史",""]+["- "+s for s in st["log"]]
    if k=="F":lines+=["",f"[下载实验设计](output/{PRODUCT})"]
    put(BASE/"进度.md","\n".join(lines))
def sync():
    st=ledger()
    if not st["log"]:log(st,"启动 A，三方独立提案")
    for r in ROLES:(BASE/"work"/r).mkdir(parents=True,exist_ok=True)
    for folder in ("output","sealed","tmp"):(BASE/folder).mkdir(exist_ok=True)
    errors={}
    k=st["stage"]
    for r in actors(k):
        f=inbox(r,k)
        if path(file(k,r)) in st["locked"] or not f.exists(): continue
        try:
            s=get(f).strip()
            if not s or s.splitlines()[-1].strip()!=END:continue
            s=s[:-len(END)].strip()
            validate(k,r,s,st)
        except (ValueError,UnicodeError) as ex:
            errors[r]=str(ex)
            continue
        freeze(st,file(k,r),s)
        log(st,f"{r} 提交 {k}，已封存")
        save(st)
    if actors(k) and all(path(file(k,r)) in st["locked"] for r in actors(k)):
        advance(st)
    save(st)
    pages(st,errors)
    return st,errors
def gate(st):
    need(st["stage"]=="P","尚未通过双审，禁止制作 PDF")
    n=st["final"]
    need(n in (1,2,3),"轮次无效")
    for k in ["A","B","C"]+[letter+str(j) for j in range(1,n+1) for letter in "DVX"]:
        for r in actors(k):
            need(path(file(k,r)) in st["locked"],"未封存 "+k+r)
            validate(k,r,get(file(k,r)).strip(),st)
    need(rank()[0]==st["five"] and field(get(file(f"X{n}","GPT")),"决定")=="定稿","定稿校验失败")
    return draft(n)
def build(st):
    src=gate(st)
    from tools.render import render
    f=BASE/"tmp"/"校样.pdf"
    render(src,f)
    need(f.is_file() and f.stat().st_size>1000,"校样异常")
    put(BASE/"tmp"/"校样.json",json.dumps({"source":h(src),"pdf":h(f)}))
    print("校样 SHA256",h(f),"。请逐页目视复核和文本核验，勿直接交付。")
def publish(st):
    src=gate(st)
    f=BASE/"tmp"/"校样.pdf"
    need(json.loads(get(BASE/"tmp"/"校样.json"))=={"source":h(src),"pdf":h(f)},"校样或来源有变")
    qa=BASE/"work"/"GPT"/"核验.md"
    check=get(qa)
    need(field(check,"校样")==h(f) and field(check,"核验")=="通过","请先逐页核验同一校样")
    import fitz
    with fitz.open(f) as doc:
        need(len(doc)>0 and doc.metadata["author"]=="JamesGCG","署名或页数异常")
        txt=re.sub(r"\s+",""," ".join(p.get_text() for p in doc))
        for word in ["JamesGCG","理论","测量","工具","数据处理","参考文献"]+st["five"]:
            need(word in txt,"校样需检查 "+word)
        need("\ufffd" not in txt and "\x00" not in txt,"校样含异常文本")
    dest=BASE/"output"/PRODUCT
    need(not dest.exists() or h(dest)==h(f),"已存在另一 PDF，停止覆盖")
    freeze(st,BASE/"sealed"/"核验.md",check)
    os.replace(f,dest)
    st["locked"][path(dest)]=h(dest)
    log(st,"逐页核验完成，发布 "+path(dest))
    st["stage"]="F"
    save(st)
    pages(st,{})
    print(dest)
def main():
    if hasattr(sys.stdout,"reconfigure"):sys.stdout.reconfigure(encoding="utf-8")
    cmd=sys.argv[1] if len(sys.argv)>1 else "sync"
    need(cmd in ("sync","build","publish"),"用法：python flow.py [sync|build|publish]")
    st,errors=sync()
    print(get(BASE/"进度.md").split("## 交接历史")[0].strip())
    print(get(BASE/"tasks"/"GPT.md"))
    for r,e in errors.items():print(r,"待修正",e)
    if cmd=="build": build(st)
    if cmd=="publish":publish(st)
if __name__=="__main__":main()
