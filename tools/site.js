(function () {
  var root = document.documentElement;
  function setLang(l) {
    root.lang = l;
    document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === l); });
    try { localStorage.setItem('dd-lang', l); } catch (e) {}
  }
  var saved = null;
  try { saved = localStorage.getItem('dd-lang'); } catch (e) {}
  setLang(saved || ((navigator.language || '').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en'));
  document.querySelectorAll('.lang button').forEach(function (b) { b.onclick = function () { setLang(b.dataset.lang); }; });

  // highlight the menu tab of the section in view
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tabs a'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        tabs.forEach(function (t) {
          var on = t.getAttribute('href') === '#' + en.target.id;
          t.classList.toggle('on', on);
          if (on && t.scrollIntoView) t.parentNode.scrollLeft = t.offsetLeft - 20;
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('.cat').forEach(function (c) { io.observe(c); });
  }

  // search: hide items (and empty sections) that don't match
  var q = document.getElementById('q'), empty = document.querySelector('.empty');
  var fold = function (s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); };
  q.addEventListener('input', function () {
    var v = fold(q.value.trim()), any = false;
    document.querySelectorAll('.cat').forEach(function (cat) {
      var shown = 0;
      cat.querySelectorAll('.item').forEach(function (it) {
        var ok = !v || fold(it.dataset.s).indexOf(v) >= 0;
        it.hidden = !ok; if (ok) shown++;
      });
      cat.querySelectorAll('.sec').forEach(function (s) { s.hidden = !!v && !s.querySelector('.item:not([hidden])'); });
      cat.hidden = !shown;
      var strip = cat.querySelector('.strip'); if (strip) strip.hidden = !!v;
      if (shown) any = true;
    });
    empty.hidden = any;
  });
})();
