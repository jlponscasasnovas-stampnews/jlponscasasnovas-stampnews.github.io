// STAMP NEWS — small progressive enhancements. Without JavaScript every link still works:
// the menu is a <details> element and each "Enlarge" link opens the full-size image.
(function () {
  'use strict';
  var menu = document.querySelector('.menu');
  if (menu) {
    menu.addEventListener('click', function (e) {
      if (e.target.closest('.menu-panel a')) menu.removeAttribute('open');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.hasAttribute('open')) {
        menu.removeAttribute('open');
        menu.querySelector('summary').focus();
      }
    });
  }

  if (typeof HTMLDialogElement !== 'function') return;
  var closeText = document.documentElement.lang === 'es' ? 'Cerrar' : 'Close';
  var dialog = document.createElement('dialog');
  dialog.className = 'lightbox';
  var img = document.createElement('img');
  var close = document.createElement('button');
  close.type = 'button';
  close.textContent = closeText;
  dialog.appendChild(img);
  dialog.appendChild(close);
  document.body.appendChild(dialog);
  var opener = null;
  close.addEventListener('click', function () { dialog.close(); });
  dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener('close', function () { img.removeAttribute('src'); if (opener) opener.focus(); });

  document.querySelectorAll('a.zoom').forEach(function (link) {
    link.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      opener = link;
      var small = link.querySelector('img');
      img.src = link.getAttribute('href');
      img.alt = small ? small.alt : '';
      dialog.setAttribute('aria-label', img.alt);
      dialog.showModal();
      close.focus();
    });
  });
})();
