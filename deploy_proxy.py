#!/usr/bin/env python3
"""Deploy david-site in ONE cloudflare execute call.
Manifest: 36 files <=60KB (already stored in Cloudflare).
Worker: proxies /images/* and /videos/* via service binding to intact
preview worker (large binaries), sets correct Content-Type for everything,
strips Content-Disposition. Build trigger already deleted 2026-12-21.
"""
import hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).parent
PUBLIC = ROOT / "public"
CF = "/opt/hatch/bin/cloudflare"
MIME = {".html": "text/html", ".css": "text/css", ".js": "text/javascript",
        ".txt": "text/plain", ".xml": "application/xml", ".webp": "image/webp",
        ".png": "image/png", ".jpg": "image/jpeg", ".mp4": "video/mp4"}

files = {}
for p in sorted(PUBLIC.rglob("*")):
    if p.is_file() and p.stat().st_size <= 60_000:
        rel = "/" + str(p.relative_to(PUBLIC))
        data = p.read_bytes()
        files[rel] = {"hash": hashlib.sha256(data).hexdigest()[:32],
                      "size": len(data), "mime": MIME[p.suffix]}
manifest = {k: {"hash": v["hash"], "size": v["size"]} for k, v in files.items()}
by_hash = {v["hash"]: {"rel": k, "size": v["size"], "mime": v["mime"]}
           for k, v in files.items()}
print(f"manifest {len(manifest)} files (<=60KB), 9 large via service binding")

WORKER = """
const MIME = {webp:"image/webp",png:"image/png",jpg:"image/jpeg",jpeg:"image/jpeg",mp4:"video/mp4",html:"text/html",css:"text/css",js:"text/javascript",txt:"text/plain",xml:"application/xml"};
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const ext = url.pathname.split(".").pop().toLowerCase();
    if (url.pathname.startsWith("/images/") || url.pathname.startsWith("/videos/")) {
      const headers = new Headers();
      const range = request.headers.get("Range");
      if (range) headers.set("Range", range);
      const r = await env.PREVIEW.fetch(new Request(
        "https://david-site-preview.hndymntr.workers.dev" + url.pathname, {headers}));
      if (r.ok || r.status === 206) {
        const h = new Headers(r.headers);
        if (MIME[ext]) h.set("Content-Type", MIME[ext]);
        h.delete("Content-Disposition");
        h.set("Cache-Control", "public, max-age=86400");
        return new Response(r.body, {status: r.status, headers: h});
      }
    }
    const r = await env.ASSETS.fetch(request);
    const h = new Headers(r.headers);
    h.set("Content-Type", MIME[ext] || "text/html");
    h.delete("Content-Disposition");
    return new Response(r.body, {status: r.status, headers: h});
  }
};
"""

code = f"""async () => {{
  const log = [];
  const manifest = {json.dumps(manifest)};
  const byHash = {json.dumps(by_hash)};
  const s = await cloudflare.request({{method:"POST",
    path:`/accounts/${{accountId}}/workers/scripts/david-site/assets-upload-session`,
    body:{{manifest}}}});
  const jwt = s.result.jwt;
  const flat = (s.result.buckets || []).flat();
  log.push("buckets: " + flat.length + " " + flat.map(h=>byHash[h]?.rel).join(","));
  if (flat.length) throw new Error("BUCKETS_NEEDED " + flat.map(h=>byHash[h].rel).join(","));
  const metadata = {{main_module:"worker.js", compatibility_date:"2026-01-01",
    assets:{{jwt, config:{{not_found_handling:"404-page", run_worker_first:true}}}},
    bindings:[{{type:"assets", name:"ASSETS"}},
              {{type:"service", name:"PREVIEW", service:"david-site-preview"}}]}};
  const form = new FormData();
  form.append("metadata", new Blob([JSON.stringify(metadata)], {{type:"application/json"}}));
  form.append("worker.js", new Blob([{json.dumps(WORKER)}], {{type:"application/javascript+module"}}), "worker.js");
  const dep = await cloudflare.request({{method:"PUT",
    path:`/accounts/${{accountId}}/workers/scripts/david-site`, body:form}});
  log.push("deployed id=" + dep.result.id + " modified=" + dep.result.modified_on);
  return log.join("\\n");
}}"""
args = json.dumps({"code": code})
assert len(args) < 100_000, len(args)
r = subprocess.run([CF, "execute", "--arguments-json", args],
                   capture_output=True, text=True)
print(r.stdout[-4000:]); print(r.stderr[-1000:], file=sys.stderr)
sys.exit(r.returncode)
