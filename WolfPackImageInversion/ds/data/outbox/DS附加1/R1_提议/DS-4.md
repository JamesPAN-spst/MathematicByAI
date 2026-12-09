# 续接：DS实验1 的结局

你前面的记录停在 DS实验1 第 4 轮投票。之后程序做了下面这些，你当时没有看到：

### [2026-12-08T21:44:28Z] 程序：第 4 轮计票与执行

| 提议 | 得票 |
|---|---|
| DS-13 | 5 |
| DS-1 | 2 |
| DS-11 | 1 |
| DS-8 | 1 |
| DS-15 | 1 |
| DS-12 | 1 |
| DS-7 | 1 |
| DS-3 | 1 |
| DS-2 | 1 |
| DS-6 | 1 |

弃权、无效票或未交：无。撤回动议赞成 4 票（需 ≥8）。

**狼王：DS-13**（得票最高，换王）。执行 f1 = `diffuse` 参数 `{"pass": 2, "seed": 42, "iv": 77}`，执行方式 `"inv"`，算子在该参数下为 bij。

复核 f1(反解结果) 与反解前图：A: 0 像素不同（MAE 0），反解改动了 65282 像素；B: 0 像素不同（MAE 0），反解改动了 65272 像素；C: 0 像素不同（MAE 0），反解改动了 65280 像素。

下一轮推荐候选算子集（狼王指定，非限制）：diffuse, histeq, xor, mulmod, gamma, cat, block, phase。

## DS实验1 结束

得到的正向管线 f1→f4：`[{"op": "diffuse", "p": {"pass": 2, "seed": 42, "iv": 77}}, {"op": "diffuse", "p": {"pass": 2, "seed": 42, "iv": 77}}, {"op": "diffuse", "p": {"pass": 2, "seed": 42, "iv": 77}}, {"op": "diffuse", "p": {"pass": 2, "seed": 42, "iv": 77}}]`。从反解出的“原图”正向重跑，与给定图比对：A: 0 像素不同；B: 0 像素不同；C: 0 像素不同。注意：四步都用精确逆时，正向重跑必然一致，最终判据是与真原图比对。

随后程序把 DS实验1 最终得到的三张图与真原图逐像素比对：

| 图 | 不同像素数 | MAE | 相关系数 |
|---|---|---|---|
| A | 65272 | 81.67 | 0.0007 |
| B | 65271 | 82.65 | -0.0100 |
| C | 65292 | 83.54 | -0.0007 |

也就是说，DS实验1 没有复原原图。

下面开始新实验 DS附加1：题图还是同一组三张，从头开始四步反解。这次多公开了一些信息（第 0 节），原图也给你。

---

# 狼群模式 · 图像反解实验 · DS附加1 · 第 1 轮 · 提议阶段 · 子代理 DS-4

## 0. 附加轮公开的信息

- 三张原图 x（灰度 256×256）也给你。python 工具的工作目录里除了当前图 `A.png`、`B.png`、`C.png`，还有原图 `原图_A.png`、`原图_B.png`、`原图_C.png`；附在本消息后面的图片依次是当前图 A、B、C 和原图 A、B、C。
- 管线的四个算子都告诉你：
  - f1 = `diffuse` 参数 `{"pass": 2, "seed": 42, "iv": 77}`（精确值）：像素扩散，`p_i = S[a_i ⊕ p_(i−1)]`，`S` 为 seed=42 生成的 S 盒，`p_(−1) = iv = 77`；先正向扫描一遍，再反向扫描一遍。
  - f2 = `mulmod` 参数 `{"k": 139, "b": 11}`（精确值）：`y = (139·x + 11) mod 256`，k 为奇数，是 0..255 上的置换。
  - f3 = `xor`，掩码 m 未知（0..255）。
  - f4 = `cat`（Arnold 猫映射），迭代次数 k 未知（0..192）。
  - 也就是 题图 y = cat_k( xor_m( mulmod(diffuse(x)) ) )。
- 你可以用 f1、f2 的精确参数把原图正向算（例如算出 mulmod(diffuse(x))），可以做统计分析和代数推理。**不准穷举**：不准对 m 或 k 逐个取值试算，也不准对未知参数执行 xor 或 cat 再与图比对。
- 反解仍是四步、每轮一步，规则同前：可以提撤回动议，撤回需 ≥8 票，最多 3 次。

## 1. 任务

- 当前图是 3 张 256×256 灰度 PNG **A、B、C**，来自三张不同的原图，经过了**同一条**四步管线 y = f4(f3(f2(f1(x))))。四个算子各是什么、f1 与 f2 的精确参数，以及原图，见第 0 节。
- 反解从最后一步往前做，每轮只定一步。当前图就是给定的变换结果，**本轮要找的是 f4**：它是哪个算子、什么参数、怎么从当前图退回到 f4 的输入。
- 公共消息板上共有 15 个子代理。本阶段各自独立提议，下一阶段每个子代理看到全部 15 个提议后投票。得票最高的是本轮狼王，它的步骤由程序用 ImgOps 统一执行，并把中间图和复核结果公布出来。

## 2. 本轮规则

1. 你只交一个提议：要么是本轮的反解步骤，要么是“撤回上一步”的动议。本轮**不能**提撤回（还没有执行过步骤）。
2. **不得直接反解**：可以观察、分析当前图和原图（包括用 python 工具写代码做统计），可以用 f1、f2 的精确参数把原图正向算；但不得自己执行候选逆变换，也不得对未知参数逐个取值试算或做参数搜索来检验结果。执行只由程序做。python 工具只用来分析工作目录里的六张图：不得读取工作目录以外的任何文件或目录，不得联网。你写的每一段代码都会被记录并公开在消息板上。
3. 第 0 节已经公开：本轮要找的 f4 是 `cat`，参数未知。本轮没有公共候选集；“重点算子”和“下一轮候选算子集”两栏照格式填（只写已知算子也可以）。
4. 执行方式三选一：
   - `inv`：用 ImgOps 自带的 inv（只有表里“自带 inv = 有”的算子能用）。注意：只有该步在所给参数下是双射时 inv 才是精确逆（如奇数 k 的 mulmod、xor、cat、block、diffuse、90° 整倍纯旋转的 affine、查找表恰为置换的 gamma）；affine/swirl 一般参数、非置换的 gamma、叠加模式的 phase 的 inv 只是近似（取整、采样会丢信息）。
   - `keep`：该步多对一、没有精确逆时，用当前图本身作为 f4 输入的近似（步骤仍记入管线）。
   - `apply {"op":…,"p":…}`：用另一个算子的正向变换作为近似逆，例如用反锐化去近似抵消模糊。
   执行后程序会公布复核数：f4(你的反解结果) 与当前图相差的像素数。任何双射的 inv 都会让复核数为 0，所以 0 只说明这一步自洽，不说明猜对；猜没猜对要看反解后的中间图（下一轮的指纹和图像本身）。
5. 你独立推理：自己选重点算子，自己找证据。
6. 请特别写出你怎样利用 A、B、C 三张图交叉排除假设：同一管线作用在三张不同原图上，哪些特征三图一致、哪些不一致，说明了什么。

## 3. 进度

（这是第 1 轮，还没有执行过任何步骤。）

## 4. 算子库（16 个）

| id | 名称 | 类 | 参数（键: 范围/取值, 默认） | ImgOps 自带 inv |
|---|---|---|---|---|
| gamma | Gamma | 逐点 | g: 0.2..4 步长 0.05, 默认 0.5 | 有 |
| quant | 量化 | 逐点 | L: 2..256 步长 1, 默认 6 | 无 |
| mulmod | 乘 k 取模 | 逐点 | k: 1..255 步长 1, 默认 37；b: 0..255 步长 1, 默认 11 | 有 |
| xor | XOR | 逐点 | m: 0..255 步长 1, 默认 90 | 有 |
| affine | 仿射 | 几何 | th: -180..180 步长 1, 默认 30；s: 0.5..2 步长 0.05, 默认 1；h: -1..1 步长 0.05, 默认 0.2；tx: -64..64 步长 1, 默认 0；ty: -64..64 步长 1, 默认 0 | 有 |
| swirl | 漩涡 | 几何 | s: -8..8 步长 0.1, 默认 4；R: 16..181 步长 1, 默认 120 | 有 |
| cat | Arnold 猫映射 | 几何 | k: 0..192 步长 1, 默认 5 | 有 |
| block | 块置换 | 几何 | b: 4=4 / 8=8 / 16=16 / 32=32 / 64=64, 默认 32；seed: 0..999 步长 1, 默认 7 | 有 |
| conv | 卷积 | 邻域 | mode: 0=高斯模糊 / 1=反锐化, 默认 0；sig: 0.5..6 步长 0.1, 默认 2；amt: 0..4 步长 0.1, 默认 1.5 | 无 |
| median | 中值 | 邻域 | r: 1..3 步长 1, 默认 1 | 无 |
| morph | 腐蚀 / 膨胀 | 邻域 | mode: 0=腐蚀 / 1=膨胀 / 2=开 / 3=闭, 默认 0；r: 1..4 步长 1, 默认 1 | 无 |
| lowpass | FFT 低通 | 变换域 | mode: 0=理想 / 1=高斯, 默认 0；R: 1..182 步长 1, 默认 24 | 无 |
| dct | DCT 丢高频 | 变换域 | K: 1..15 步长 1, 默认 3 | 无 |
| phase | 相位打乱 | 变换域 | mode: 0=叠加随机相位 / 1=替换为随机相位, 默认 0；al: 0..1 步长 0.05, 默认 0.3；seed: 0..999 步长 1, 默认 3 | 有 |
| histeq | 直方图均衡 | 全局 | 无 | 无 |
| diffuse | 像素扩散 | 全局 | pass: 1=单遍 / 2=正向 + 反向, 默认 2；seed: 0..999 步长 1, 默认 42；iv: 0..255 步长 1, 默认 77 | 有 |

几何算子的约定：猫映射要求方图；块置换按种子打乱 b×b 块；仿射和漩涡用最近邻采样，越界补 0。点运算等价于一张 256 项查找表。

### ImgOps 源码（像素级定义，以此为准）

```js
/* ImgOps v1 — 灰度图像变换操作库（纯函数，无 DOM 依赖）
   图像: {w,h,d:Uint8ClampedArray}，行优先 d[y*w+x]，取值 0..255
   操作: {id,cat,name,params:[spec],f(img,p)->img,inv?(img,p)->img|null,kind(p)->'bij'|'many'|'real'}
   spec: 连续 {k,label,min,max,step,def} 或离散 {k,label,opts:[标签],vals?:[值],def}
   用法: ImgOps.run(img,[{op:'mulmod',p:{k:37,b:11}},...])；ImgOps.diff(a,b).n===0 表示逐像素一致 */
const ImgOps=(()=>{
const mk=(w,h)=>({w,h,d:new Uint8ClampedArray(w*h)});
const copy=a=>({w:a.w,h:a.h,d:new Uint8ClampedArray(a.d)});
const rng=seed=>{let s=(Math.floor(Math.abs(seed))%2147483646)+1;return()=>(s=s*16807%2147483647)/2147483647};
const perm=(n,seed)=>{const r=rng(seed),a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){const j=Math.floor(r()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}return a};
const table=f=>{const t=new Uint8ClampedArray(256);for(let i=0;i<256;i++)t[i]=f(i);return t};
const applyLUT=(a,t)=>{const o=mk(a.w,a.h);for(let i=0;i<a.d.length;i++)o.d[i]=t[a.d[i]];return o};
const gather=(a,idx)=>{const o=mk(a.w,a.h);for(let i=0;i<idx.length;i++)o.d[i]=a.d[idx[i]];return o};
const sample=(a,fn)=>{const {w,h}=a,o=mk(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const s=fn(x,y),sx=Math.round(s[0]),sy=Math.round(s[1]);o.d[y*w+x]=(sx>=0&&sx<w&&sy>=0&&sy<h)?a.d[sy*w+sx]:0}return o};
const ctr=a=>[(a.w-1)/2,(a.h-1)/2];
const modinv=k=>{for(let q=1;q<256;q+=2)if(((k*q)&255)===1)return q;return -1};
const pt=(id,name,params,tf,inv)=>({id,cat:'point',name,params,table:tf,f:(a,p)=>applyLUT(a,tf(p)),inv,kind:p=>new Set(tf(p)).size===256?'bij':'many'});
/* 几何工具 */
const mmul=(A,B,n)=>[(A[0]*B[0]+A[1]*B[2])%n,(A[0]*B[1]+A[1]*B[3])%n,(A[2]*B[0]+A[3]*B[2])%n,(A[2]*B[1]+A[3]*B[3])%n];
const mpow=(M,k,n)=>{let R=[1,0,0,1],B=M.slice();while(k>0){if(k&1)R=mmul(R,B,n);B=mmul(B,B,n);k>>=1}return R};
const catPeriod=n=>{let A=[1,1,1,2],k=1;while(!(A[0]===1&&A[1]===0&&A[2]===0&&A[3]===1)){A=mmul(A,[1,1,1,2],n);k++;if(k>6*n)return -1}return k};
const catIdx=(n,k,inverse)=>{const M=mpow([1,1,1,2],k,n),idx=new Int32Array(n*n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const X=(M[0]*x+M[1]*y)%n,Y=(M[2]*x+M[3]*y)%n;if(inverse)idx[y*n+x]=Y*n+X;else idx[Y*n+X]=y*n+x}return idx};
const blockIdx=(w,h,b,seed,inverse)=>{const nx=w/b|0,ny=h/b|0,pi=perm(nx*ny,seed),idx=new Int32Array(w*h);for(let i=0;i<w*h;i++)idx[i]=i;for(let j=0;j<nx*ny;j++){const t=pi[j],sx=(j%nx)*b,sy=(j/nx|0)*b,tx=(t%nx)*b,ty=(t/nx|0)*b;for(let y=0;y<b;y++)for(let x=0;x<b;x++){const S=(sy+y)*w+sx+x,T=(ty+y)*w+tx+x;if(inverse)idx[S]=T;else idx[T]=S}}return idx};
const affA=p=>{const t=p.th*Math.PI/180,c=Math.cos(t),s=Math.sin(t);return[c*p.s,c*p.h-s*p.s,s*p.s,s*p.h+c*p.s]};
const swirl=(a,p,sg)=>{const [cx,cy]=ctr(a);return sample(a,(u,v)=>{const X=u-cx,Y=v-cy,r=Math.hypot(X,Y);if(r>=p.R)return[u,v];const f=sg*p.s*(1-r/p.R)**2,c=Math.cos(f),s=Math.sin(f);return[c*X-s*Y+cx,s*X+c*Y+cy]})};
/* 邻域工具 */
const blur=(a,sig)=>{const r=Math.max(1,Math.ceil(3*sig)),k=[];let s=0;for(let i=-r;i<=r;i++){const v=Math.exp(-(i*i)/(2*sig*sig));k.push(v);s+=v}for(let i=0;i<k.length;i++)k[i]/=s;const {w,h}=a,t=new Float64Array(w*h),o=new Float64Array(w*h);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=0;for(let i=-r;i<=r;i++)v+=k[i+r]*a.d[y*w+Math.min(w-1,Math.max(0,x+i))];t[y*w+x]=v}
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=0;for(let i=-r;i<=r;i++)v+=k[i+r]*t[Math.min(h-1,Math.max(0,y+i))*w+x];o[y*w+x]=v}return o};
const mm=(a,r,isMax)=>{const {w,h}=a,t=mk(w,h),o=mk(w,h),op=isMax?Math.max:Math.min;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=a.d[y*w+x];for(let i=-r;i<=r;i++)v=op(v,a.d[y*w+Math.min(w-1,Math.max(0,x+i))]);t.d[y*w+x]=v}
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){let v=t.d[y*w+x];for(let i=-r;i<=r;i++)v=op(v,t.d[Math.min(h-1,Math.max(0,y+i))*w+x]);o.d[y*w+x]=v}return o};
/* 变换域工具 */
const fft1=(re,im,inv)=>{const n=re.length;for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
 for(let len=2;len<=n;len<<=1){const ang=2*Math.PI/len*(inv?1:-1),half=len>>1;for(let i=0;i<n;i+=len)for(let j=0;j<half;j++){const cr=Math.cos(ang*j),ci=Math.sin(ang*j),a=i+j,b=a+half,tr=re[b]*cr-im[b]*ci,ti=re[b]*ci+im[b]*cr;re[b]=re[a]-tr;im[b]=im[a]-ti;re[a]+=tr;im[a]+=ti}}
 if(inv)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n}};
const fft2=(re,im,w,h,inv)=>{const ar=new Float64Array(w),ai=new Float64Array(w);for(let y=0;y<h;y++){for(let x=0;x<w;x++){ar[x]=re[y*w+x];ai[x]=im[y*w+x]}fft1(ar,ai,inv);for(let x=0;x<w;x++){re[y*w+x]=ar[x];im[y*w+x]=ai[x]}}
 const br=new Float64Array(h),bi=new Float64Array(h);for(let x=0;x<w;x++){for(let y=0;y<h;y++){br[y]=re[y*w+x];bi[y]=im[y*w+x]}fft1(br,bi,inv);for(let y=0;y<h;y++){re[y*w+x]=br[y];im[y*w+x]=bi[y]}}};
const toC=a=>{const re=Float64Array.from(a.d),im=new Float64Array(a.d.length);fft2(re,im,a.w,a.h,false);return[re,im]};
const fromC=(re,im,w,h)=>{fft2(re,im,w,h,true);const o=mk(w,h);for(let i=0;i<re.length;i++)o.d[i]=Math.round(re[i]);return o};
const fq=(i,n)=>i<n/2?i:i-n;
const noisePhase=(w,h,seed)=>{const r=rng(seed+1),re=new Float64Array(w*h),im=new Float64Array(w*h);for(let i=0;i<w*h;i++)re[i]=r()-.5;fft2(re,im,w,h,false);const ph=new Float64Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x,self=(x===0||x===w/2)&&(y===0||y===h/2);ph[i]=self?0:Math.atan2(im[i],re[i])}return ph};
const phase=(a,p,sg)=>{const [re,im]=toC(a),ps=noisePhase(a.w,a.h,p.seed);for(let i=0;i<re.length;i++){const m=Math.hypot(re[i],im[i]),ph=p.mode?ps[i]:Math.atan2(im[i],re[i])+sg*p.al*ps[i];re[i]=m*Math.cos(ph);im[i]=m*Math.sin(ph)}return fromC(re,im,a.w,a.h)};
const DC=(()=>{const C=new Float64Array(64);for(let u=0;u<8;u++)for(let x=0;x<8;x++)C[u*8+x]=(u?Math.sqrt(2/8):Math.sqrt(1/8))*Math.cos((2*x+1)*u*Math.PI/16);return C})();
/* 全局工具 */
const sbox=seed=>{const s=seed?perm(256,seed):Array.from({length:256},(_,i)=>i),inv=new Array(256);s.forEach((v,i)=>{inv[v]=i});return[s,inv]};

const ops=[
pt('gamma','Gamma',[{k:'g',label:'γ',min:.2,max:4,step:.05,def:.5}],p=>table(i=>Math.round(255*Math.pow(i/255,p.g))),(a,p)=>applyLUT(a,table(i=>Math.round(255*Math.pow(i/255,1/p.g))))),
pt('quant','量化',[{k:'L',label:'级数 L',min:2,max:256,step:1,def:6}],p=>table(i=>Math.round(Math.floor(i*p.L/256)*255/(p.L-1)))),
pt('mulmod','乘 k 取模',[{k:'k',label:'k',min:1,max:255,step:1,def:37},{k:'b',label:'b',min:0,max:255,step:1,def:11}],p=>table(i=>(p.k*i+p.b)&255),(a,p)=>{const q=modinv(p.k);return q<0?null:applyLUT(a,table(y=>(q*((y-p.b)&255))&255))}),
pt('xor','XOR',[{k:'m',label:'掩码 m',min:0,max:255,step:1,def:90}],p=>table(i=>i^p.m),(a,p)=>applyLUT(a,table(i=>i^p.m))),
{id:'affine',cat:'geo',name:'仿射',params:[{k:'th',label:'旋转 θ（度）',min:-180,max:180,step:1,def:30},{k:'s',label:'缩放 s',min:.5,max:2,step:.05,def:1},{k:'h',label:'剪切 h',min:-1,max:1,step:.05,def:.2},{k:'tx',label:'平移 tx',min:-64,max:64,step:1,def:0},{k:'ty',label:'平移 ty',min:-64,max:64,step:1,def:0}],
 f:(a,p)=>{const A=affA(p),det=A[0]*A[3]-A[1]*A[2],[cx,cy]=ctr(a);return sample(a,(u,v)=>{const X=u-cx-p.tx,Y=v-cy-p.ty;return[(A[3]*X-A[1]*Y)/det+cx,(-A[2]*X+A[0]*Y)/det+cy]})},
 inv:(a,p)=>{const A=affA(p),[cx,cy]=ctr(a);return sample(a,(x,y)=>{const X=x-cx,Y=y-cy;return[A[0]*X+A[1]*Y+cx+p.tx,A[2]*X+A[3]*Y+cy+p.ty]})},
 kind:p=>(p.th%90===0&&p.s===1&&p.h===0&&p.tx===0&&p.ty===0)?'bij':'many'},
{id:'swirl',cat:'geo',name:'漩涡',params:[{k:'s',label:'强度 s（弧度）',min:-8,max:8,step:.1,def:4},{k:'R',label:'半径 R',min:16,max:181,step:1,def:120}],f:(a,p)=>swirl(a,p,1),inv:(a,p)=>swirl(a,p,-1),kind:p=>p.s===0?'bij':'many'},
{id:'cat',cat:'geo',name:'Arnold 猫映射',params:[{k:'k',label:'迭代次数 k',min:0,max:192,step:1,def:5}],f:(a,p)=>gather(a,catIdx(a.w,p.k,false)),inv:(a,p)=>gather(a,catIdx(a.w,p.k,true)),kind:()=>'bij'},
{id:'block',cat:'geo',name:'块置换',params:[{k:'b',label:'块大小 b',opts:['4','8','16','32','64'],vals:[4,8,16,32,64],def:32},{k:'seed',label:'种子',min:0,max:999,step:1,def:7}],f:(a,p)=>gather(a,blockIdx(a.w,a.h,p.b,p.seed,false)),inv:(a,p)=>gather(a,blockIdx(a.w,a.h,p.b,p.seed,true)),kind:()=>'bij'},
{id:'conv',cat:'nbhd',name:'卷积',params:[{k:'mode',label:'核',opts:['高斯模糊','反锐化'],def:0},{k:'sig',label:'σ',min:.5,max:6,step:.1,def:2},{k:'amt',label:'锐化量 a',min:0,max:4,step:.1,def:1.5}],
 f:(a,p)=>{const B=blur(a,p.sig),o=mk(a.w,a.h);for(let i=0;i<B.length;i++)o.d[i]=Math.round(p.mode?a.d[i]+p.amt*(a.d[i]-B[i]):B[i]);return o},kind:p=>(p.mode===1&&p.amt===0)?'bij':'many'},
{id:'median',cat:'nbhd',name:'中值',params:[{k:'r',label:'半径 r',min:1,max:3,step:1,def:1}],
 f:(a,p)=>{const {w,h}=a,r=p.r,o=mk(w,h),buf=new Uint8Array((2*r+1)**2);for(let y=0;y<h;y++)for(let x=0;x<w;x++){let n=0;for(let dy=-r;dy<=r;dy++){const yy=Math.min(h-1,Math.max(0,y+dy));for(let dx=-r;dx<=r;dx++)buf[n++]=a.d[yy*w+Math.min(w-1,Math.max(0,x+dx))]}buf.sort();o.d[y*w+x]=buf[n>>1]}return o},kind:()=>'many'},
{id:'morph',cat:'nbhd',name:'腐蚀 / 膨胀',params:[{k:'mode',label:'运算',opts:['腐蚀','膨胀','开','闭'],def:0},{k:'r',label:'半径 r',min:1,max:4,step:1,def:1}],
 f:(a,p)=>p.mode===0?mm(a,p.r,false):p.mode===1?mm(a,p.r,true):p.mode===2?mm(mm(a,p.r,false),p.r,true):mm(mm(a,p.r,true),p.r,false),kind:()=>'many'},
{id:'lowpass',cat:'freq',name:'FFT 低通',params:[{k:'mode',label:'窗口',opts:['理想','高斯'],def:0},{k:'R',label:'截止半径 R',min:1,max:182,step:1,def:24}],
 f:(a,p)=>{const [re,im]=toC(a);for(let y=0;y<a.h;y++)for(let x=0;x<a.w;x++){const r2=fq(x,a.w)**2+fq(y,a.h)**2,g=p.mode?Math.exp(-r2/(2*p.R*p.R)):(r2<=p.R*p.R?1:0),i=y*a.w+x;re[i]*=g;im[i]*=g}return fromC(re,im,a.w,a.h)},kind:p=>(p.mode===0&&p.R>=182)?'bij':'many'},
{id:'dct',cat:'freq',name:'DCT 丢高频',params:[{k:'K',label:'保留 u+v < K',min:1,max:15,step:1,def:3}],
 f:(a,p)=>{const {w,h}=a,o=mk(w,h),X=new Float64Array(64),T=new Float64Array(64),Y=new Float64Array(64);
  for(let by=0;by+8<=h;by+=8)for(let bx=0;bx+8<=w;bx+=8){for(let y=0;y<8;y++)for(let x=0;x<8;x++)X[y*8+x]=a.d[(by+y)*w+bx+x];
   for(let u=0;u<8;u++)for(let x=0;x<8;x++){let s=0;for(let k=0;k<8;k++)s+=DC[u*8+k]*X[k*8+x];T[u*8+x]=s}
   for(let u=0;u<8;u++)for(let v=0;v<8;v++){let s=0;for(let k=0;k<8;k++)s+=T[u*8+k]*DC[v*8+k];Y[u*8+v]=u+v<p.K?s:0}
   for(let x=0;x<8;x++)for(let v=0;v<8;v++){let s=0;for(let u=0;u<8;u++)s+=DC[u*8+x]*Y[u*8+v];T[x*8+v]=s}
   for(let x=0;x<8;x++)for(let y=0;y<8;y++){let s=0;for(let v=0;v<8;v++)s+=T[x*8+v]*DC[v*8+y];o.d[(by+x)*w+bx+y]=Math.round(s)}}return o},kind:p=>p.K>=15?'bij':'many'},
{id:'phase',cat:'freq',name:'相位打乱',params:[{k:'mode',label:'方式',opts:['叠加随机相位','替换为随机相位'],def:0},{k:'al',label:'强度 α',min:0,max:1,step:.05,def:.3},{k:'seed',label:'种子',min:0,max:999,step:1,def:3}],
 f:(a,p)=>phase(a,p,1),inv:(a,p)=>p.mode?null:phase(a,p,-1),kind:p=>p.mode?'many':p.al===0?'bij':'real'},
{id:'histeq',cat:'global',name:'直方图均衡',params:[],
 f:a=>{const H=new Float64Array(256);for(let i=0;i<a.d.length;i++)H[a.d[i]]++;const cdf=new Float64Array(256);let c=0,cmin=-1;for(let i=0;i<256;i++){c+=H[i];cdf[i]=c;if(cmin<0&&c>0)cmin=c}const n=a.d.length;if(n===cmin)return copy(a);return applyLUT(a,table(i=>Math.round(255*Math.max(0,cdf[i]-cmin)/(n-cmin))))},kind:()=>'many'},
{id:'diffuse',cat:'global',name:'像素扩散',params:[{k:'pass',label:'扫描',opts:['单遍','正向 + 反向'],vals:[1,2],def:2},{k:'seed',label:'S 盒种子（0 = 恒等）',min:0,max:999,step:1,def:42},{k:'iv',label:'初值 v',min:0,max:255,step:1,def:77}],
 f:(a,p)=>{const [S]=sbox(p.seed),o=mk(a.w,a.h),n=a.d.length;let pr=p.iv;for(let i=0;i<n;i++){pr=S[a.d[i]^pr];o.d[i]=pr}if(p.pass>1){pr=p.iv;for(let i=n-1;i>=0;i--){pr=S[o.d[i]^pr];o.d[i]=pr}}return o},
 inv:(a,p)=>{const [,Si]=sbox(p.seed),o=copy(a),n=a.d.length;if(p.pass>1){let q=p.iv;for(let i=n-1;i>=0;i--){const c=o.d[i];o.d[i]=Si[c]^q;q=c}}let pr=p.iv;for(let i=0;i<n;i++){const c=o.d[i];o.d[i]=Si[c]^pr;pr=c}return o},kind:()=>'bij'}
];
const byId=Object.fromEntries(ops.map(o=>[o.id,o]));
const defaults=id=>Object.fromEntries(byId[id].params.map(s=>[s.k,s.def]));
const run=(img,steps)=>steps.reduce((x,s)=>byId[s.op].f(x,s.p),img);
const diff=(a,b)=>{let n=0,e=0;for(let i=0;i<a.d.length;i++){const d=Math.abs(a.d[i]-b.d[i]);if(d)n++;e+=d}return{n,mae:e/a.d.length}};
const hist=a=>{const H=new Uint32Array(256);for(let i=0;i<a.d.length;i++)H[a.d[i]]++;return H};
const synth=(n=256)=>{const o=mk(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){let v=30+170*(x/(n-1))*(.55+.45*y/(n-1));const dx=x-78,dy=y-82;if(dx*dx+dy*dy<46*46)v=225;if(x>=144&&x<224&&y>=36&&y<108)v=((x>>3)+(y>>3))&1?235:25;if(y>=206&&y<240&&x>=16&&x<124)v=128+100*Math.sin(x*.7);if(x>=150&&x<238&&y>=140&&y<228&&Math.abs((x-150)-(y-140))<3)v=255;o.d[y*n+x]=v}return o};
return{ops,byId,defaults,run,diff,hist,synth,catPeriod,mk,copy,rng,N:256};
})();
if(typeof module!=='undefined')module.exports=ImgOps;

```

## 5. 当前图 A、B、C 的标准指纹（每轮同一套统计，由程序计算）

### 单图统计

| 指标 | A | B | C |
|---|---|---|---|
| 尺寸 | 256×256 | 256×256 | 256×256 |
| 灰度级数 / min / max | 256 / 0 / 255 | 256 / 0 / 255 | 256 / 0 / 255 |
| 均值 / 标准差 | 127.4 / 74.0 | 127.8 / 73.7 | 128.0 / 73.9 |
| 直方图非均匀度 (计数的 std/mean) | 0.058 | 0.062 | 0.060 |
| 相邻已用灰度级的间隔 (最常见 / 最小 / 最大) | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 |
| 偶数值占比 | 0.500 | 0.499 | 0.500 |
| 值=0 像素数 / 值=255 像素数 | 270 / 251 | 243 / 271 | 269 / 271 |
| 位平面 1 的占比 (bit7…bit0) | 0.50 0.50 0.50 0.50 0.50 0.50 0.50 0.50 | 0.50 0.50 0.50 0.50 0.50 0.50 0.50 0.50 | 0.50 0.50 0.50 0.50 0.50 0.50 0.50 0.50 |
| 最低位平面水平相邻一致率 | 0.501 | 0.501 | 0.500 |
| 相邻相关 水平 / 垂直 / 对角 | 0.005 / 0.005 / 0.002 | -0.006 / 0.010 / 0.000 | 0.006 / 0.003 / 0.001 |
| 平均绝对差 水平 / 垂直 | 85.22 / 85.17 | 85.35 / 84.60 | 85.03 / 85.12 |
| FFT 能量占比 半径 (0,8] (8,16] (16,32] (32,64] (64,128] >128 | 0.003 0.010 0.037 0.148 0.589 0.212 | 0.003 0.009 0.037 0.148 0.589 0.214 | 0.003 0.009 0.038 0.147 0.592 0.211 |
| FFT 累计能量 99% / 99.9% 所在半径 | 168.3 / 176.1 | 168.4 / 177.5 | 168.3 / 176.8 |
| 8×8 DCT 系数平均绝对值 按 u+v=0…14 | 1018.9 60.8 59.0 58.5 59.5 58.9 59.7 59.4 58.6 58.9 58.7 59.0 59.4 57.4 61.2 | 1022.3 60.3 58.4 60.7 57.9 58.1 59.9 58.4 58.6 59.3 58.7 58.5 56.8 60.4 59.4 | 1023.7 60.3 58.2 59.1 59.9 58.9 59.7 59.3 58.5 59.6 58.3 58.5 59.0 58.7 58.7 |
| 列边界跳变比 b=4/8/16/32/64 (边界处绝对差 ÷ 其他处) | 0.997 1.008 1.016 1.009 1.036 | 0.996 0.997 0.993 0.973 0.966 | 1.000 1.000 1.007 1.026 1.014 |
| 四角 16×16 区域均值 (左上 右上 左下 右下) | 128 133 128 138 | 128 134 129 121 | 124 139 122 130 |

### 三图之间

| 对 | 像素相关 | 直方图 L1 距离 (占像素数比例) | 同位置相等的比例 | 值=0 位置的 Jaccard |
|---|---|---|---|---|
| A–B | -0.007 | 0.065 | 0.004 | 0.000 |
| A–C | 0.004 | 0.067 | 0.004 | 0.002 |
| B–C | -0.004 | 0.068 | 0.004 | 0.004 |

三图同位置全相等的像素比例：0.000

## 6. 输出格式（严格照抄字段名；只输出你自己的一个块）

=== 提议 DS-4 ===
重点算子: （约 8 个算子 id，逗号分隔）
类型: 步骤
算子: （一个算子 id）
参数: （JSON，例如 {"k":37,"b":11}；必须给全部参数）
执行方式: inv          ← 三选一：inv | keep | apply {"op":"…","p":{…}}
反解式: （数学式）
理由: （为什么是这个算子和这些参数，引用指纹、统计或图像特征）
三图交叉证据: （A、B、C 三张图怎样互相印证或排除了别的假设）
置信度: （0–100）
若当选狼王，下一轮候选算子集: （约 8 个算子 id）
=== 结束 ===


除了这一个块，不要写别的内容。
