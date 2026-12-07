if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('./sw.js')
      .then(() => {
        console.log('PWA: Service Worker registrado correctamente.');
      })
      .catch((error) => {
        console.error('PWA: Error al registrar el Service Worker:', error);
      });
  });
}

if ('beforeinstallprompt' in window) {
  window.addEventListener('beforeinstallprompt', (event) => {
    console.log('PWA: Instalación disponible.');
  });
}
