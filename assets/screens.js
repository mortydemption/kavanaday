(() => {
  const dialog = document.querySelector('.screen-viewer');
  if (!dialog || typeof dialog.showModal !== 'function') return;

  const viewport = dialog.querySelector('.screen-viewport');
  const close = dialog.querySelector('button');
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => viewport.replaceChildren());

  for (const frame of document.querySelectorAll('.screen')) {
    const zoom = document.createElement('button');
    zoom.type = 'button';
    zoom.className = 'zoom-screen';
    zoom.setAttribute('aria-haspopup', 'dialog');
    zoom.setAttribute('aria-label', dialog.dataset.zoom + ' · ' + frame.querySelector('img').alt);
    zoom.addEventListener('click', () => {
      const enlarged = frame.cloneNode(true);
      enlarged.querySelector('button').remove();
      enlarged.querySelector('img').loading = 'eager';
      viewport.replaceChildren(enlarged);
      dialog.showModal();
      viewport.scrollTo(0, 0);
    });
    frame.append(zoom);
  }
})();
