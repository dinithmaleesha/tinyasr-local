import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const PORT = Number(process.env.PORT || 8080);
const HOST = process.env.HOST || "127.0.0.1";

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".wasm": "application/wasm",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".gz": "application/octet-stream",
  ".tzf": "application/octet-stream",
  ".onnx": "application/octet-stream",
  ".tpar": "application/octet-stream",
  ".bin": "application/octet-stream",
};

const COOP_COEP_HEADERS = {
  "Cross-Origin-Opener-Policy": "same-origin",
  "Cross-Origin-Embedder-Policy": "require-corp",
  "Cross-Origin-Resource-Policy": "same-origin",
  "Cache-Control": "no-cache",
};

function resolveSafePath(urlPathname) {
  const cleanPath = decodeURIComponent(urlPathname.split("?")[0]);
  const target = cleanPath === "/" ? "/web/index.html" : cleanPath.endsWith("/") ? `${cleanPath}index.html` : cleanPath;
  const fullPath = path.resolve(ROOT, `.${target}`);
  if (!fullPath.startsWith(ROOT + path.sep) && fullPath !== ROOT) {
    return null;
  }
  return fullPath;
}

const server = http.createServer((req, res) => {
  if (!req.url) {
    res.writeHead(400).end("Bad Request");
    return;
  }

  if (req.url === "/") {
    res.writeHead(302, { ...COOP_COEP_HEADERS, Location: "/web/" }).end();
    return;
  }

  const filePath = resolveSafePath(req.url);
  if (!filePath) {
    res.writeHead(403, COOP_COEP_HEADERS).end("Forbidden");
    return;
  }

  fs.stat(filePath, (err, stat) => {
    if (err || !stat.isFile()) {
      res.writeHead(404, COOP_COEP_HEADERS).end("Not Found");
      return;
    }

    const ext = path.extname(filePath).toLowerCase();
    const contentType = MIME_TYPES[ext] || "application/octet-stream";
    res.writeHead(200, {
      ...COOP_COEP_HEADERS,
      "Content-Type": contentType,
      "Content-Length": stat.size,
    });
    fs.createReadStream(filePath).pipe(res);
  });
});

server.listen(PORT, HOST, () => {
  console.log(`TinyASR local server running at http://${HOST}:${PORT}/web/`);
  console.log("COOP/COEP enabled for multi-threaded WebAssembly SIMD.");
});
