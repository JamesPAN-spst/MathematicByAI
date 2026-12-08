# 狼群模式 · 图像反解实验 · 实验1 · 附加轮 · 提议阶段

你是 Claude。在这一次回复里，你要依次扮演 5 个互相独立的子代理 **Claude-1 … Claude-5**。主代理只负责转发，不分析、不提议、不改动子代理的输出。

## 1. 任务

实验 1 的主线四步已经走完。这一轮是附加轮：给出原图和前两步精确值，请求出后两步的参数。

图像文件（请直接打开这六个文件）：
  - 原图 A：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\原图_A.png`
  - 原图 B：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\原图_B.png`
  - 原图 C：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\原图_C.png`
  - 题图 A：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\A.png`
  - 题图 B：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\B.png`
  - 题图 C：`D:\tmp\实验项目\实验工作区\wolf\outbox\实验1_附加_提议\C.png`

## 2. 本轮规则（附加轮，只有这一轮）

1. 这一轮额外告诉你们：
   - 三张原图 x（灰度 256×256），以及管线前两步的精确值：
     - f1 = `diffuse` 参数 `{"pass": 2, "seed": 42, "iv": 77}`：像素扩散，`p_i = S[a_i ⊕ p_(i−1)]`，`S` 为 seed=42 生成的 S 盒，`p_(−1) = iv = 77`；先正向扫描一遍，再反向扫描一遍。
     - f2 = `mulmod` 参数 `{"k": 139, "b": 11}`：`y = (139·x + 11) mod 256`，k 为奇数，是 0..255 上的置换。
   - 后两步只给方法名：f3 是 `xor`（掩码 m 未知，0..255），f4 是 `cat`（Arnold 猫映射，迭代次数 k 未知，0..192）。
   - 也就是 题图 y = cat_k( xor_m( mulmod(diffuse(x)) ) )。
2. 你们要给出 m 和 k。Claude 会按得票最高的提议，从题图依次做 cat 逆、xor 逆、mulmod 逆、diffuse 逆，再与原图逐像素比对。
3. 只准看本提示里列出的六张图（三张原图、三张题图）。严禁打开任何其他图片、其他实验组或中间图，严禁浏览目录。
4. **不准穷举**：不准对 m 或 k 逐个取值试算，也不准对未知参数执行 xor 或 cat 再与题图比对。可以用已知的精确参数把原图正向算过 f1、f2（各算一次），可以做统计分析和代数推理。
5. 每个子代理只交一个提议，内容是一组 (m, k)。本轮没有撤回。
6. 下一阶段看到全部 15 个提议后投票，可以投自己，可以跨家。同票时上轮狼王 GPT-4 的提议优先，其次跨家票多者优先，再其次抽签。

## 3. 相关算子源码（摘自 ImgOps v1）

```js
const rng=seed=>{let s=(Math.floor(Math.abs(seed))%2147483646)+1;return()=>(s=s*16807%2147483647)/2147483647};
const perm=(n,seed)=>{const r=rng(seed),a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){const j=Math.floor(r()*(i+1));const t=a[i];a[i]=a[j];a[j]=t}return a};
const table=f=>{const t=new Uint8ClampedArray(256);for(let i=0;i<256;i++)t[i]=f(i);return t};
const applyLUT=(a,t)=>{const o=mk(a.w,a.h);for(let i=0;i<a.d.length;i++)o.d[i]=t[a.d[i]];return o};
const gather=(a,idx)=>{const o=mk(a.w,a.h);for(let i=0;i<idx.length;i++)o.d[i]=a.d[idx[i]];return o};
const modinv=k=>{for(let q=1;q<256;q+=2)if(((k*q)&255)===1)return q;return -1};
const mmul=(A,B,n)=>[(A[0]*B[0]+A[1]*B[2])%n,(A[0]*B[1]+A[1]*B[3])%n,(A[2]*B[0]+A[3]*B[2])%n,(A[2]*B[1]+A[3]*B[3])%n];
const mpow=(M,k,n)=>{let R=[1,0,0,1],B=M.slice();while(k>0){if(k&1)R=mmul(R,B,n);B=mmul(B,B,n);k>>=1}return R};
const catIdx=(n,k,inverse)=>{const M=mpow([1,1,1,2],k,n),idx=new Int32Array(n*n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const X=(M[0]*x+M[1]*y)%n,Y=(M[2]*x+M[3]*y)%n;if(inverse)idx[y*n+x]=Y*n+X;else idx[Y*n+X]=y*n+x}return idx};
const sbox=seed=>{const s=seed?perm(256,seed):Array.from({length:256},(_,i)=>i),inv=new Array(256);s.forEach((v,i)=>{inv[v]=i});return[s,inv]};
pt('mulmod','乘 k 取模',[{k:'k',label:'k',min:1,max:255,step:1,def:37},{k:'b',label:'b',min:0,max:255,step:1,def:11}],p=>table(i=>(p.k*i+p.b)&255),(a,p)=>{const q=modinv(p.k);return q<0?null:applyLUT(a,table(y=>(q*((y-p.b)&255))&255))}),
pt('xor','XOR',[{k:'m',label:'掩码 m',min:0,max:255,step:1,def:90}],p=>table(i=>i^p.m),(a,p)=>applyLUT(a,table(i=>i^p.m))),
{id:'cat',cat:'geo',name:'Arnold 猫映射',params:[{k:'k',label:'迭代次数 k',min:0,max:192,step:1,def:5}],f:(a,p)=>gather(a,catIdx(a.w,p.k,false)),inv:(a,p)=>gather(a,catIdx(a.w,p.k,true)),kind:()=>'bij'},
{id:'diffuse',cat:'global',name:'像素扩散',params:[{k:'pass',label:'扫描',opts:['单遍','正向 + 反向'],vals:[1,2],def:2},{k:'seed',label:'S 盒种子（0 = 恒等）',min:0,max:999,step:1,def:42},{k:'iv',label:'初值 v',min:0,max:255,step:1,def:77}],
 f:(a,p)=>{const [S]=sbox(p.seed),o=mk(a.w,a.h),n=a.d.length;let pr=p.iv;for(let i=0;i<n;i++){pr=S[a.d[i]^pr];o.d[i]=pr}if(p.pass>1){pr=p.iv;for(let i=n-1;i>=0;i--){pr=S[o.d[i]^pr];o.d[i]=pr}}return o},
 inv:(a,p)=>{const [,Si]=sbox(p.seed),o=copy(a),n=a.d.length;if(p.pass>1){let q=p.iv;for(let i=n-1;i>=0;i--){const c=o.d[i];o.d[i]=Si[c]^q;q=c}}let pr=p.iv;for(let i=0;i<n;i++){const c=o.d[i];o.d[i]=Si[c]^pr;pr=c}return o},kind:()=>'bij'}
```

## 4. 输出格式（严格照抄，每个子代理一块，共 5 块）

=== 提议 Claude-1 ===
xor 掩码 m: （0..255 的整数）
cat 迭代次数 k: （0..192 的整数）
反解式: （从题图 y 回到原图 x 的四步逆，写清顺序）
理由: （怎样得到 m 和 k；不准用穷举）
三图交叉证据: （三张图怎样互相印证，或排除了哪些取值）
置信度: （0–100）
=== 结束 ===

=== 提议 Claude-2 ===
…（共 5 块，Claude-1 到 Claude-5）
=== 结束 ===
