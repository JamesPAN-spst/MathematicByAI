// 最小 PNG 编解码：读 8 位灰度/RGB/RGBA/灰度+α（非隔行），写 8 位灰度。只用 Node 内置 zlib。
const fs = require('fs'), zlib = require('zlib');
const SIG = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);

function read(file) {
  const b = fs.readFileSync(file);
  if (!b.subarray(0, 8).equals(SIG)) throw new Error('不是 PNG: ' + file);
  let p = 8, w, h, depth, ct, il, idat = [];
  while (p < b.length) {
    const len = b.readUInt32BE(p), type = b.toString('latin1', p + 4, p + 8), data = b.subarray(p + 8, p + 8 + len);
    if (type === 'IHDR') { w = data.readUInt32BE(0); h = data.readUInt32BE(4); depth = data[8]; ct = data[9]; il = data[12]; }
    else if (type === 'IDAT') idat.push(data);
    else if (type === 'IEND') break;
    p += 12 + len;
  }
  if (depth !== 8 || il !== 0 || ![0, 2, 4, 6].includes(ct)) throw new Error(`不支持的 PNG 格式 depth=${depth} ct=${ct} il=${il}: ${file}`);
  const bpp = { 0: 1, 2: 3, 4: 2, 6: 4 }[ct], stride = w * bpp, raw = zlib.inflateSync(Buffer.concat(idat));
  const px = Buffer.alloc(h * stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], src = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1)), o = y * stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? px[o + x - bpp] : 0, up = y ? px[o - stride + x] : 0, c = (x >= bpp && y) ? px[o - stride + x - bpp] : 0;
      let v = src[x];
      if (f === 1) v += a; else if (f === 2) v += up; else if (f === 3) v += (a + up) >> 1;
      else if (f === 4) { const pp = a + up - c, pa = Math.abs(pp - a), pb = Math.abs(pp - up), pc = Math.abs(pp - c); v += (pa <= pb && pa <= pc) ? a : pb <= pc ? up : c; }
      px[o + x] = v & 255;
    }
  }
  const d = new Uint8ClampedArray(w * h);
  for (let i = 0; i < w * h; i++) {
    if (ct === 0 || ct === 4) d[i] = px[i * bpp];
    else { const r = px[i * bpp], g = px[i * bpp + 1], bl = px[i * bpp + 2]; d[i] = (r === g && g === bl) ? r : Math.round(0.299 * r + 0.587 * g + 0.114 * bl); }
  }
  return { w, h, d };
}

const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
const crc = buf => { let c = 0xffffffff; for (const x of buf) c = CRC[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
const chunk = (type, data) => { const l = Buffer.alloc(4), t = Buffer.from(type, 'latin1'), c = Buffer.alloc(4); l.writeUInt32BE(data.length); c.writeUInt32BE(crc(Buffer.concat([t, data]))); return Buffer.concat([l, t, data, c]); };

function write(file, img) {
  const { w, h, d } = img, ih = Buffer.alloc(13);
  ih.writeUInt32BE(w, 0); ih.writeUInt32BE(h, 4); ih[8] = 8; ih[9] = 0;
  const raw = Buffer.alloc(h * (w + 1));
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) raw[y * (w + 1) + 1 + x] = d[y * w + x];
  fs.writeFileSync(file, Buffer.concat([SIG, chunk('IHDR', ih), chunk('IDAT', zlib.deflateSync(raw, { level: 9 })), chunk('IEND', Buffer.alloc(0))]));
}
module.exports = { read, write };
