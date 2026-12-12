const CACHE="campus-shell-v2";
const ROOT=new URL("./",self.registration.scope);
const CORE=["./","./index.html","./campus.html","./manifest.webmanifest","./assets/css/responsive.css","./assets/js/campus-storage.js","./assets/js/course-runtime.js","./assets/icons/icon-192.png","./assets/icons/icon-512.png","./assets/icons/apple-touch-icon.png"];
const MAX_PAGE_BYTES=1500000;
self.addEventListener("install",event=>event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener("activate",event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(key=>key.startsWith("campus-shell-")&&key!==CACHE).map(key=>caches.delete(key)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",event=>{
 const request=event.request;if(request.method!=="GET")return;
 const url=new URL(request.url);if(url.origin!==self.location.origin||!url.href.startsWith(ROOT.href))return;
 if(request.mode==="navigate"){
  event.respondWith((async()=>{const cached=await caches.match(request);try{const response=await fetch(request);const size=Number(response.headers.get("content-length")||0);if(response.ok&&(!size||size<=MAX_PAGE_BYTES))(await caches.open(CACHE)).put(request,response.clone());return response}catch{return cached||await caches.match(new URL("index.html",ROOT).href)||new Response("Esta pagina aun no se guardo para usar sin conexion.",{status:503,headers:{"Content-Type":"text/plain; charset=utf-8"}})}})());return;
 }
 if(!/\.(?:css|js|png|svg|woff2?|webmanifest)$/i.test(url.pathname))return;
 event.respondWith((async()=>{const cached=await caches.match(request);if(cached){event.waitUntil(fetch(request).then(response=>response.ok&&caches.open(CACHE).then(cache=>cache.put(request,response))).catch(()=>{}));return cached}const response=await fetch(request);if(response.ok)await(await caches.open(CACHE)).put(request,response.clone());return response})());
});
