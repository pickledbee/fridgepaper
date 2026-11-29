/* FridgePaper calculator memory: remembers the last numbers typed and keeps a
   saved history on this device, so families can come back and compare.
   Markup: <div class="calc-history no-print" data-key="grocery"
            data-ids="gBudget,gPeople" data-out="gOut"></div>            */
(function () {
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || 'null'); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  document.querySelectorAll('.calc-history').forEach(function (box) {
    var key = 'fp-calc-' + box.dataset.key, ids = box.dataset.ids.split(','), out = document.getElementById(box.dataset.out);
    var inputs = ids.map(function (i) { return document.getElementById(i); });

    function fire() { inputs.forEach(function (el) { el.dispatchEvent(new Event('input', { bubbles: true })); }); }
    function values() { var v = {}; inputs.forEach(function (el) { v[el.id] = el.value; }); return v; }
    function apply(v) { inputs.forEach(function (el) { if (v[el.id] != null) el.value = v[el.id]; }); fire(); }
    function summary() {
      var s = out && out.querySelector('.stat');
      if (s) return s.querySelector('span').textContent + ': ' + s.querySelector('b').textContent;
      var t = out && out.querySelectorAll('tfoot th');
      return t && t.length > 1 ? 'All kids, weekly: ' + t[1].textContent : '';
    }

    var last = store(key + '-last');
    if (last) apply(last);
    inputs.forEach(function (el) { el.addEventListener('input', function () { store(key + '-last', values()); }); });

    function render(msg) {
      var hist = store(key + '-history') || [];
      var rows = hist.map(function (h, i) {
        return '<li><b>' + esc(h.date) + '</b> ' + (h.note ? esc(h.note) + ', ' : '') + esc(h.summary) +
          ' <button type="button" class="ch-load" data-i="' + i + '">Load</button> <button type="button" class="ch-del" data-i="' + i + '">Remove</button></li>';
      }).join('');
      box.innerHTML = '<h2>Your saved numbers</h2>' +
        '<p class="small">Saved only on this device. Come back next month, save again, and see how things change.</p>' +
        '<div class="row"><input class="ch-note" maxlength="40" placeholder="Label (optional), like December"> <button class="btn" type="button">Save these numbers</button> <span class="small ch-msg">' + (msg || '') + '</span></div>' +
        (rows ? '<ul class="ch-list">' + rows + '</ul>' : '<p class="small">Nothing saved yet.</p>');
      box.querySelector('.btn').onclick = function () {
        var h = store(key + '-history') || [];
        h.unshift({ date: new Date().toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }), note: box.querySelector('.ch-note').value.trim(), summary: summary(), values: values() });
        store(key + '-history', h.slice(0, 24));
        try { if (window.gtag) gtag('event', 'tool_saved', { tool: box.dataset.key }); } catch (e) {}
        render('Saved.');
      };
      box.querySelectorAll('.ch-load').forEach(function (b) { b.onclick = function () { apply((store(key + '-history') || [])[b.dataset.i].values); render('Loaded.'); }; });
      box.querySelectorAll('.ch-del').forEach(function (b) { b.onclick = function () { var h = store(key + '-history') || []; h.splice(b.dataset.i, 1); store(key + '-history', h); render(); }; });
    }
    render();
  });
})();
