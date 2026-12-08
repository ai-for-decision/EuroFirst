const C="ef-1b5c070300";
self.addEventListener("install",e=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!=="ef-page").map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);
 const same=u.origin===location.origin, cdn=/(^|\.)(cdnjs\.cloudflare\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)$/.test(u.hostname);
 if(!same&&!cdn)return;
 if(r.mode==="navigate"){const net=fetch(r),cP=caches.open("ef-page");
   e.respondWith(cP.then(c=>c.match("page")).then(h=>h||net.then(x=>x.clone())).catch(()=>net));
   e.waitUntil(Promise.all([cP,net]).then(async([c,x])=>{if(!x.ok)return;const h=await c.match("page");
     const changed=h&&(h.headers.get("etag")||"")!==(x.headers.get("etag")||"");await c.put("page",x.clone());
     if(changed)(await self.clients.matchAll({type:"window",includeUncontrolled:true})).forEach(k=>k.postMessage("ef-updated"));}).catch(()=>{}));return;}
 e.respondWith(caches.open(C).then(c=>c.match(r).then(h=>h||fetch(r).then(x=>{if(x.ok||x.type==="opaque")c.put(r,x.clone());return x;}))));});
