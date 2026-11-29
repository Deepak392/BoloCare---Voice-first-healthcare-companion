// Cache public application assets only; never cache API responses or patient data.
const CACHE='bolocare-shell-v21';
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(['/','/app.js','/style.css','/manifest.webmanifest','/icon.svg']))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('bolocare-shell-')&&k!==CACHE).map(k=>caches.delete(k))))));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==self.location.origin||!['/','/app.js','/style.css','/manifest.webmanifest','/icon.svg'].includes(u.pathname))return;e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)));});
