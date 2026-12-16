// AOP Lab "Atlas" site script.
(function () {
  // 1. Compact the header once the page scrolls (full lockup -> plain mark).
  var header = document.querySelector('.site-header');
  if (header && !header.classList.contains('is-fixed')) {
    var onScroll = function () { header.classList.toggle('is-compact', window.scrollY > 60); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. Filter lists ([data-aop-filter]): buttons carry data-types (space-separated codes, empty = all);
  //    rows carry data-types. Groups (.year-group) with no visible rows are hidden too, and so are the
  //    in-page sections a hidden row links to (software details).
  document.querySelectorAll('[data-aop-filter]').forEach(function (box) {
    var buttons = box.querySelectorAll('.filters button');
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var want = (b.getAttribute('data-types') || '').split(' ').filter(Boolean);
        box.querySelectorAll('[data-types]:not(button)').forEach(function (row) {
          var has = row.getAttribute('data-types').split(' ');
          row.hidden = want.length > 0 && !want.some(function (t) { return has.indexOf(t) !== -1; });
          // Software index: the package's detail section(s) further down follow its row.
          (row.getAttribute('data-sections') || '').split(' ').filter(Boolean).forEach(function (id) {
            var target = document.getElementById(id);
            if (target) { target.hidden = row.hidden; }
          });
        });
        box.querySelectorAll('.year-group').forEach(function (g) {
          g.hidden = !g.querySelector('[data-types]:not([hidden])');
        });
      });
    });
  });
})();
