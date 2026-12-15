// AOP Lab "Atlas": compact the header once the page scrolls (full lockup -> plain mark).
(function () {
  var header = document.querySelector('.site-header');
  if (!header || header.classList.contains('is-fixed')) return;
  var onScroll = function () { header.classList.toggle('is-compact', window.scrollY > 60); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
