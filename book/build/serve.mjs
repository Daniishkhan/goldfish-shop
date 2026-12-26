// Shows a folder at http://localhost:4180, to this computer only
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';

const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', svg: 'image/svg+xml', woff2: 'font/woff2', txt: 'text/plain; charset=utf-8' };
export function serve(dir, port = +process.env.PORT || 4180) {
  const server = http.createServer((req, res) => {
    let file; try { file = path.join(dir, path.normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname))); } catch { res.writeHead(400).end(); return; }
    if (!(file + path.sep).startsWith(dir + path.sep)) { res.writeHead(404).end(); return; }
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
    if (!fs.existsSync(file)) { res.writeHead(404, { 'content-type': TYPES.txt }).end('There’s no page here.'); return; }
    res.writeHead(200, { 'content-type': TYPES[file.split('.').pop()] || 'application/octet-stream', 'cache-control': 'no-store' }); fs.createReadStream(file).pipe(res);
  });
  server.on('error', e => { console.error(e.code == 'EADDRINUSE' ? `Something is already using port ${port}. Try: PORT=${port + 1} node book/build.mjs serve` : e.message); process.exit(1); });
  server.listen(port, 'localhost', () => console.log(`     http://localhost:${port}   (Ctrl+C stops it)`));
}
