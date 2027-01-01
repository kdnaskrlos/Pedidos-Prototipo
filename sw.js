const PREFIX = 'comic-shop-pedidos-prototipo-';
const VERSION = '2.39.0-pwa.1';
const CACHE = PREFIX + VERSION;
const scope = self.registration.scope;
const index = new URL('./index.html', scope).href;
const assets = ['index.html','manifest.webmanifest','icons/icon-192.png?v=2.23','icons/icon-512.png?v=2.23'].map(f=>new URL(f,scope).href);
self.addEventListener('install', event => {
  event.waitUntil((async()=>{
    const cache=await caches.open(CACHE);
    await cache.addAll(assets.map(url=>new Request(url,{cache:'reload'})));
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', event => {
  event.waitUntil((async()=>{
    await Promise.all((await caches.keys()).filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)));
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', event => {
  const request=event.request;
  if(request.method!=='GET'||!request.url.startsWith(scope))return;
  if(request.mode==='navigate'){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE);
      try {
        const response=await fetch(request,{cache:'no-store'});
        if(response.ok) await cache.put(index,response.clone());
        return response;
      } catch {
        return (await cache.match(index)) || Response.error();
      }
    })());
  }else if(assets.includes(request.url)){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE);
      return (await cache.match(request)) || fetch(request);
    })());
  }
});
