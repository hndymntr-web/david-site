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
