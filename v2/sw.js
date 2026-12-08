const C="ef-5dbbb44441";
self.addEventListener("install",e=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);
 const same=u.origin===location.origin, cdn=/(^|\.)(cdnjs\.cloudflare\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)$/.test(u.hostname);
 if(!same&&!cdn)return;
 if(r.mode==="navigate"){e.respondWith(caches.open(C).then(c=>{const net=fetch(r).then(x=>{if(x.ok)c.put("page",x.clone());return x;});
   const slow=new Promise(res=>setTimeout(res,3000)).then(()=>c.match("page"));
   return Promise.race([net.catch(()=>c.match("page")),slow.then(h=>h||net)]).then(x=>x||net);}));return;}
 e.respondWith(caches.open(C).then(c=>c.match(r).then(h=>h||fetch(r).then(x=>{if(x.ok||x.type==="opaque")c.put(r,x.clone());return x;}))));});
