const CACHE='full-bucket-v1-170-add-my-drives-offline';
const CACHE_PREFIX='full-bucket-v1-';
const ASSETS=[
  './','./index.html','./help.html','./my-journey.html','./my-stats.html',
  './journey-snapshot.html','./travel-maps.html','./my-plans.html','./my-flights.html','./my-drives.html',
  './airports-data.js','./manifest.json','./header-logo.webp','./icon-192.svg',
  './icon-maskable-512.png','./splash-screen.png'
];

self.addEventListener('install',event=>{
  event.waitUntil((async()=>{
    const cache=await caches.open(CACHE);
    await cache.addAll(ASSETS);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate',event=>{
  event.waitUntil((async()=>{
    const keys=await caches.keys();
    await Promise.all(keys.filter(key=>key.startsWith(CACHE_PREFIX)&&key!==CACHE).map(key=>caches.delete(key)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch',event=>{
  const request=event.request;
  if(request.method!=='GET')return;
  const url=new URL(request.url);
  // Leave third-party map, image-export, and catalog requests to the browser.
  if(url.origin!==self.location.origin)return;

  if(request.mode==='navigate'){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE);
      try{
        const response=await fetch(request,{cache:'no-store'});
        if(response.ok)await cache.put(request,response.clone());
        return response;
      }catch(error){
        const saved=await cache.match(request);
        if(saved)return saved;
        const home=await cache.match('./index.html');
        if(home)return home;
        return new Response('Full Bucket is offline and this page is not available in the saved offline copy.',{
          status:503,headers:{'Content-Type':'text/plain;charset=utf-8'}
        });
      }
    })());
    return;
  }

  event.respondWith((async()=>{
    const cache=await caches.open(CACHE);
    const saved=await cache.match(request);
    if(saved)return saved;
    try{
      const response=await fetch(request);
      if(response.ok&&response.type!=='opaque')await cache.put(request,response.clone());
      return response;
    }catch(error){
      return new Response('This Full Bucket resource is not available offline.',{
        status:503,headers:{'Content-Type':'text/plain;charset=utf-8'}
      });
    }
  })());
});
