// 抠图 worker：ISNet（quint8）+ onnxruntime-web，全部在本机运行
import * as ort from './ort.js';

const base = new URL('./', import.meta.url);
ort.env.wasm.wasmPaths = { mjs: new URL('ort-glue.js', base).href, wasm: new URL('ort-wasm-simd-threaded.wasm', base).href };
ort.env.wasm.numThreads = 1;
ort.env.wasm.proxy = false;

// Model (ISNet quint8) split into two stored (uncompressed) zips
const PARTS = ['m1.zip', 'm2.zip'];
const ZIP = 22171328;
const TOTAL = 44342436;
let sessionP = null;

async function fetchAll() {
  const out = new Uint8Array(TOTAL);
  let off = 0, seen = 0;
  for (const p of PARTS) {
    const r = await fetch(new URL(p, import.meta.url));
    if (!r.ok) throw new Error('模型下载失败 ' + r.status);
    const z = new Uint8Array(ZIP);
    let n = 0;
    const rd = r.body.getReader();
    for (;;) {
      const { done, value } = await rd.read();
      if (done) break;
      z.set(value, n);
      n += value.length;
      postMessage({ type: 'progress', loaded: seen + n, total: ZIP * 2 });
    }
    seen += n;
    const dv = new DataView(z.buffer);
    if (dv.getUint32(0, true) !== 0x04034b50) throw new Error('模型文件损坏');
    const size = dv.getUint32(22, true);
    const start = 30 + dv.getUint16(26, true) + dv.getUint16(28, true);
    out.set(z.subarray(start, start + size), off);
    off += size;
  }
  return out;
}

function load() {
  if (!sessionP) {
    sessionP = (async () => {
      const buf = await fetchAll();
      postMessage({ type: 'progress', stage: 'init' });
      return ort.InferenceSession.create(buf, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' });
    })();
    sessionP.catch(() => { sessionP = null; });
  }
  return sessionP;
}

onmessage = async (e) => {
  const { type, id } = e.data;
  try {
    if (type === 'load') { await load(); postMessage({ type: 'ready' }); return; }
    if (type === 'run') {
      const s = await load();
      postMessage({ type: 'progress', stage: 'run' });
      const px = new Uint8ClampedArray(e.data.buf);
      const N = 1024 * 1024;
      const f = new Float32Array(3 * N);
      for (let i = 0; i < N; i++) {
        f[i] = (px[i * 4] - 128) / 256;
        f[N + i] = (px[i * 4 + 1] - 128) / 256;
        f[2 * N + i] = (px[i * 4 + 2] - 128) / 256;
      }
      const t = new ort.Tensor('float32', f, [1, 3, 1024, 1024]);
      const outName = s.outputNames[0];
      const out = await s.run({ [s.inputNames[0]]: t }, [outName]);
      const m = new Float32Array(out[outName].data);
      postMessage({ type: 'mask', id, mask: m.buffer }, [m.buffer]);
    }
  } catch (err) {
    postMessage({ type: 'error', id, msg: String((err && err.message) || err) });
  }
};
