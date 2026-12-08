// 狼群实验执行器（只由 Claude 运行）。所有像素计算都走 ImgOps，保证与网页版逐像素一致。
// 用法：
//   exec.js step <输入目录> <输出目录> '<json>'   json = {op, p, method}，method: "inv" | "keep" | {"apply":{op,p}}
//   exec.js forward <输入目录> <目标目录> '<json 数组>'   正向重跑整条管线 [{op,p},...]，与目标逐像素比对
//   exec.js optable                               打印 16 个算子的参数表（给提示词用）
const path = require('path'), fs = require('fs');
const ImgOps = require('../lib/imgops.js'), PNG = require('../lib/png.js');
const NAMES = ['A', 'B', 'C'];

function normParams(op, p) {
  const o = ImgOps.byId[op];
  if (!o) throw new Error('未知算子: ' + op);
  const q = Object.assign(ImgOps.defaults(op), p || {});
  for (const s of o.params) {
    const v = q[s.k];
    if (typeof v !== 'number' || !isFinite(v)) throw new Error(`${op}.${s.k} 必须是数字`);
    if (s.opts) {
      const allowed = s.vals || s.opts.map((_, i) => i);
      if (!allowed.includes(v)) throw new Error(`${op}.${s.k} 只能取 ${JSON.stringify(allowed)}`);
    } else if (v < s.min || v > s.max) throw new Error(`${op}.${s.k}=${v} 超出 [${s.min},${s.max}]`);
  }
  for (const k of Object.keys(q)) if (!o.params.some(s => s.k === k)) throw new Error(`${op} 没有参数 ${k}`);
  return q;
}
const load = dir => NAMES.map(n => PNG.read(path.join(dir, n + '.png')));

function step(inDir, outDir, spec) {
  const p = normParams(spec.op, spec.p), op = ImgOps.byId[spec.op], m = spec.method || 'inv';
  let apply = null;
  if (m && typeof m === 'object' && m.apply) apply = { op: m.apply.op, p: normParams(m.apply.op, m.apply.p) };
  else if (m !== 'inv' && m !== 'keep') throw new Error('method 只能是 "inv"、"keep" 或 {"apply":{op,p}}');
  if (m === 'inv' && !op.inv) throw new Error(`${spec.op} 没有精确逆，请改用 keep 或 apply`);
  fs.mkdirSync(outDir, { recursive: true });
  const rep = { op: spec.op, p, method: apply ? { apply } : m, kind: op.kind(p), images: {} };
  load(inDir).forEach((y, i) => {
    let x = m === 'keep' ? ImgOps.copy(y) : apply ? ImgOps.byId[apply.op].f(y, apply.p) : op.inv(y, p);
    if (!x) throw new Error(`${spec.op} 在该参数下不可逆，请改用 keep 或 apply`);
    PNG.write(path.join(outDir, NAMES[i] + '.png'), x);
    const back = op.f(x, p), dd = ImgOps.diff(back, y);
    rep.images[NAMES[i]] = { recheck_diff_pixels: dd.n, recheck_mae: +dd.mae.toFixed(3), changed_vs_input: ImgOps.diff(x, y).n };
  });
  return rep;
}

function forward(inDir, tgtDir, steps) {
  steps = steps.map(s => ({ op: s.op, p: normParams(s.op, s.p) }));
  const ins = load(inDir), tg = load(tgtDir), out = {};
  ins.forEach((x, i) => { const d = ImgOps.diff(ImgOps.run(x, steps), tg[i]); out[NAMES[i]] = { diff_pixels: d.n, mae: +d.mae.toFixed(3) }; });
  return { steps, images: out, exact: Object.values(out).every(v => v.diff_pixels === 0) };
}

function optable() {
  const fam = { point: '逐点', geo: '几何', nbhd: '邻域', freq: '变换域', global: '全局' };
  const lines = ['| id | 名称 | 类 | 参数（键: 范围/取值, 默认） | ImgOps 自带 inv |', '|---|---|---|---|---|'];
  for (const o of ImgOps.ops) {
    const ps = o.params.map(s => s.opts
      ? `${s.k}: ${(s.vals || s.opts.map((_, i) => i)).map((v, i) => `${v}=${s.opts[i]}`).join(' / ')}, 默认 ${s.def}`
      : `${s.k}: ${s.min}..${s.max} 步长 ${s.step}, 默认 ${s.def}`).join('；') || '无';
    lines.push(`| ${o.id} | ${o.name} | ${fam[o.cat]} | ${ps} | ${o.inv ? '有' : '无'} |`);
  }
  return lines.join('\n');
}

const [cmd, ...a] = process.argv.slice(2);
try {
  if (cmd === 'step') console.log(JSON.stringify(step(a[0], a[1], JSON.parse(a[2])), null, 1));
  else if (cmd === 'forward') console.log(JSON.stringify(forward(a[0], a[1], JSON.parse(a[2])), null, 1));
  else if (cmd === 'optable') console.log(optable());
  else if (cmd === 'check') { // 只校验一个提议是否可执行，不碰图像
    const s = JSON.parse(a[0]), p = normParams(s.op, s.p), m = s.method || 'inv', op = ImgOps.byId[s.op];
    if (m && typeof m === 'object' && m.apply) normParams(m.apply.op, m.apply.p);
    else if (m !== 'inv' && m !== 'keep') throw new Error('执行方式只能是 inv、keep 或 apply');
    if (m === 'inv' && !op.inv) throw new Error(`${s.op} 没有精确逆，请用 keep 或 apply`);
    if (m === 'inv' && s.op === 'phase' && p.mode === 1) throw new Error('phase 替换模式不可逆');
    // 与 step 用同一个判据：在一张 256×256 的空白图上实际调用 inv，返回 null 就是该参数下不可逆（例如偶数乘数的 mulmod）
    if (m === 'inv' && !op.inv(ImgOps.mk(ImgOps.N, ImgOps.N), p)) throw new Error(`${s.op} 在该参数下不可逆，请改用 keep 或 apply`);
    console.log(JSON.stringify({ ok: true, p, kind: op.kind(p) }));
  }
  else throw new Error('命令: step | forward | optable');
} catch (e) { console.log(JSON.stringify({ error: e.message })); process.exit(1); }
