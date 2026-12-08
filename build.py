"""Build index.html (a standalone page for GitHub Pages) from src/planner.html.

src/planner.html is written as a page fragment (title, styles, body content, script).
This wraps it in a full HTML document. Run:  python3 build.py  (or: python3 build.py src/planner-v2.html v2/index.html)
"""
from pathlib import Path
import sys

# Offline cache for the v2 site: the page is network-first (falls back to the cached copy when offline or slow),
# data.js (versioned by hash) and the CDN files are cache-first.
SW = """const C="ef-__VER__";
self.addEventListener("install",e=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!=="ef-page").map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);
 const same=u.origin===location.origin, cdn=/(^|\\.)(cdnjs\\.cloudflare\\.com|fonts\\.googleapis\\.com|fonts\\.gstatic\\.com)$/.test(u.hostname);
 if(!same&&!cdn)return;
 if(r.mode==="navigate"){const net=fetch(r),cP=caches.open("ef-page");
   e.respondWith(cP.then(c=>c.match("page")).then(h=>h||net.then(x=>x.clone())).catch(()=>net));
   e.waitUntil(Promise.all([cP,net]).then(async([c,x])=>{if(!x.ok)return;const h=await c.match("page");
     const changed=h&&(h.headers.get("etag")||"")!==(x.headers.get("etag")||"");await c.put("page",x.clone());
     if(changed)(await self.clients.matchAll({type:"window",includeUncontrolled:true})).forEach(k=>k.postMessage("ef-updated"));}).catch(()=>{}));return;}
 e.respondWith(caches.open(C).then(c=>c.match(r).then(h=>h||fetch(r).then(x=>{if(x.ok||x.type==="opaque")c.put(r,x.clone());return x;}))));});
"""

root = Path(__file__).parent
src_path = root / (sys.argv[1] if len(sys.argv) > 1 else "src/planner.html")
out_path = root / (sys.argv[2] if len(sys.argv) > 2 else "index.html")
src = src_path.read_text(encoding="utf-8")
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:]
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
base = (
    "<style>"
    ":root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}"
    "body{margin:0}img{max-width:100%}[hidden]{display:none!important}"
    "</style>"
)
icon = (
    "<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%231c6a5b'/%3E%3Cpath d='M14 44l12-22 8 12 6-8 10 18z' fill='%23fff'/%3E%3C/svg%3E\">"
)
doc = (
    "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
    "<meta name=\"theme-color\" content=\"#1c6a5b\">\n"
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
    "<meta name=\"description\" content=\"Interactive first-trip Europe planner: months, trips, day-by-day itineraries, veg food, transport, budget and visa.\">\n"
    + icon + "\n" + base + "\n" + head + "\n</head>\n<body>\n" + body + "\n</body>\n</html>\n"
)
# v2: move the big place and hotel data into data.js (loaded after first paint) and add an offline cache.
if "--split" in sys.argv:
    import re, hashlib, json
    D = {}
    pats = [
        ("OFFB", r"(/\*OB-BEGIN\*/var OFFB = )(\{.*?\})(;/\*OB-END\*/)"),
        ("HOTELS", r"(/\*HT-BEGIN\*/var HOTELS = )(.*?)(;/\*HT-END\*/)"),
        ("HHOT", r"(var HHOT=/\*HH-BEGIN\*/)(.*?)(/\*HH-END\*/;)"),
        ("STAYS", r"(/\*ST-BEGIN\*/var STAYS = )(\{.*?\})(;/\*ST-END\*/)"),
        ("FAMT", r"(/\*FT-BEGIN\*/var FAMT = )(\{.*?\})(;/\*FT-END\*/)"),
    ]
    for name, pat in pats:
        m = re.search(pat, doc, re.S)
        if not m:
            raise SystemExit("split: block not found: " + name)
        D[name] = m.group(2)
        doc = doc[:m.start()] + m.group(1) + "{}" + m.group(3) + doc[m.end():]
    data = "window.__D={" + ",".join('"%s":%s' % (k, v) for k, v in D.items()) + "};if(window.__dReady)window.__dReady();\n"
    h = hashlib.sha1(data.encode("utf-8")).hexdigest()[:10]
    (out_path.parent / "data.js").write_text(data, encoding="utf-8")
    sw = (out_path.parent / "sw.js")
    sw.write_text(SW.replace("__VER__", h), encoding="utf-8")
    tail = ('<script src="data.js?v=%s" async></script>\n'
            '<script>if("serviceWorker" in navigator&&location.protocol==="https:")addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){});});if("serviceWorker" in navigator)navigator.serviceWorker.addEventListener("message",function(e){if(e.data!=="ef-updated"||document.getElementById("efUpd"))return;var d=document.createElement("button");d.id="efUpd";d.type="button";d.textContent="A newer version is ready · Refresh";d.style.cssText="position:fixed;left:50%%;bottom:84px;transform:translateX(-50%%);z-index:9999;padding:10px 16px;border-radius:999px;border:0;background:#1c6a5b;color:#fff;font:600 14px system-ui;box-shadow:0 6px 20px rgba(0,0,0,.25);cursor:pointer";d.onclick=function(){location.reload();};document.body.appendChild(d);});</script>\n' % h)
    doc = doc.replace("\n</body>", "\n" + tail + "</body>", 1)
    print("data.js", len(data), "bytes; page without data", len(doc))
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(doc, encoding="utf-8")
print("wrote", out_path.relative_to(root), len(doc), "bytes")
