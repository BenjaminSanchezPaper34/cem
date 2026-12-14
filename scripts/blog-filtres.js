/* Blog CEM : filtres par rubrique cumulables, tri par date de publication et recherche.
   Sans JavaScript, la page reste lisible : sections par rubrique, cartes dans l'ordre du HTML.
   - Filtres : aucun bouton actif (ou « Tout ») = toutes les rubriques ; plusieurs boutons = union.
   - Tri « par rubrique » : sections avec titres. Tri par date : une seule grille, cartes réordonnées.
   - Recherche : filtre le texte des cartes, en plus des rubriques choisies. */
(function () {
  var root = document.querySelector('.blog-outils');
  if (!root) return;
  var btns = [].slice.call(root.querySelectorAll('button[data-filtre]'));
  var tout = root.querySelector('button[data-filtre="tout"]');
  var tri = document.getElementById('blogTri');
  var flat = document.getElementById('blogFlat');
  var une = document.querySelector('.blog-une');
  var inp = document.getElementById('blogSearch');
  var empty = document.getElementById('blogSearchEmpty');
  var secs = [].slice.call(document.querySelectorAll('.blog-rubrique'));
  // cartes des rubriques, avec leur place d'origine pour revenir au tri par rubrique
  var cards = [];
  secs.forEach(function (sec) {
    var grid = sec.querySelector('.cem-cards');
    [].slice.call(grid.children).forEach(function (c) { cards.push({ el: c, grid: grid, date: c.getAttribute('data-date') || '', rub: c.getAttribute('data-rubrique') }); });
  });
  var all = cards.map(function (c) { return c.el; }).concat(une ? [].slice.call(une.children) : []);
  function norm(t) { return (t || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  var texte = new Map(); all.forEach(function (el) { texte.set(el, norm(el.textContent)); });
  var choisis = [];

  function maj() {
    var q = inp ? norm(inp.value.trim()) : '';
    var mode = tri ? tri.value : 'rubrique';
    // les animations d'apparition ne doivent pas laisser de carte invisible après un réordonnancement
    all.forEach(function (el) { el.classList.add('in'); });
    // placement : sections ou grille unique triée
    if (mode === 'rubrique') {
      cards.forEach(function (c) { c.grid.appendChild(c.el); });
      flat.hidden = true;
    } else {
      var tries = cards.slice().sort(function (a, b) { return mode === 'recent' ? b.date.localeCompare(a.date) : a.date.localeCompare(b.date); });
      tries.forEach(function (c) { flat.appendChild(c.el); });
      flat.hidden = false;
    }
    // visibilité des cartes
    var vus = 0;
    cards.forEach(function (c) {
      var ok = (!choisis.length || choisis.indexOf(c.rub) > -1) && (!q || texte.get(c.el).indexOf(q) > -1);
      c.el.style.display = ok ? '' : 'none';
      if (ok) vus++;
    });
    if (une) {
      var uneOk = !choisis.length;
      [].slice.call(une.children).forEach(function (el) {
        var ok = uneOk && (!q || texte.get(el).indexOf(q) > -1);
        el.style.display = ok ? '' : 'none';
        if (ok) vus++;
      });
      une.hidden = ![].some.call(une.children, function (el) { return el.style.display !== 'none'; });
    }
    secs.forEach(function (sec) {
      sec.hidden = mode !== 'rubrique' || ![].some.call(sec.querySelectorAll('.cem-card'), function (el) { return el.style.display !== 'none'; });
    });
    if (empty) empty.hidden = vus > 0;
    btns.forEach(function (b) {
      var f = b.getAttribute('data-filtre');
      var on = f === 'tout' ? !choisis.length : choisis.indexOf(f) > -1;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-filtre');
      if (f === 'tout') choisis = [];
      else {
        var i = choisis.indexOf(f);
        if (i > -1) choisis.splice(i, 1); else choisis.push(f);
        if (choisis.length === btns.length - 1) choisis = []; // toutes cochées = tout
      }
      maj();
      try { window.va && window.va('event', { name: 'blog_filtre', data: { rubriques: choisis.join(',') || 'tout' } }); } catch (e) {}
    });
  });
  if (tri) tri.addEventListener('change', function () {
    maj();
    try { window.va && window.va('event', { name: 'blog_tri', data: { tri: tri.value } }); } catch (e) {}
  });
  if (inp) inp.addEventListener('input', maj);
})();
