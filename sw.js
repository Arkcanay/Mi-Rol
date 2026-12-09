const APP_VERSION='v7.9';
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { self.clients.claim(); });
self.addEventListener('fetch', e => { /* dejar que la red maneje todo, no cachear pesado */ });
