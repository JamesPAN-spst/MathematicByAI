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
