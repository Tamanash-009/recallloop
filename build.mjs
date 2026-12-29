import {cp,mkdir,rm,readdir,writeFile} from 'node:fs/promises';
await rm('dist',{recursive:true,force:true});await mkdir('dist',{recursive:true});
await cp('public','dist',{recursive:true});await cp('src','dist/src',{recursive:true});
const files=await readdir('dist',{recursive:true});
await writeFile('dist/sw.js', `const CACHE='recallloop-v1'; const SHELL=${JSON.stringify(['./','./index.html','./styles.css','./manifest.webmanifest','./icon.svg','./src/app.mjs','./src/model.mjs','./icons/icon-192.png','./icons/icon-512.png'])};self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting())));self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('recallloop-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(caches.match(e.request).then(hit=>hit||fetch(e.request).catch(()=>e.request.mode==='navigate'?caches.match('./index.html'):Response.error())))})`);
console.log('Built RecallLoop into dist');
