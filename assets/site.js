(function () {
  var toggle = document.querySelector('[data-theme-toggle]');
  function syncToggle() {
    var theme = document.documentElement.getAttribute('data-theme');
    if (toggle) {
      toggle.setAttribute('aria-pressed', theme === 'light' ? 'true' : 'false');
      toggle.textContent = theme === 'light' ? 'Dark' : 'Light';
    }
  }
  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('gv-theme', next); } catch (e) {}
      syncToggle();
    });
  }
  syncToggle();

  var items = Array.prototype.slice.call(document.querySelectorAll('[data-search-item]'));
  var emptyNote = document.querySelector('[data-search-empty]');
  var input = document.getElementById('site-search');
  var form = document.querySelector('[data-search-form]');
  function filterStories(query) {
    var q = (query || '').trim().toLowerCase();
    var visible = 0;
    items.forEach(function (item) {
      var match = !q || item.textContent.toLowerCase().indexOf(q) !== -1;
      item.hidden = !match;
      if (match) { visible += 1; }
    });
    if (emptyNote) { emptyNote.hidden = visible !== 0; }
    return visible;
  }
  if (input) {
    input.addEventListener('input', function () { filterStories(input.value); });
    var params = new URLSearchParams(window.location.search);
    var initial = params.get('q');
    if (initial) { input.value = initial; filterStories(initial); }
  }
  if (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (items.length === 0 && input && input.value.trim()) {
        window.location.href = form.getAttribute('data-news-href') + '?q=' + encodeURIComponent(input.value.trim());
      } else if (input) {
        filterStories(input.value);
      }
    });
  }

  function wireChips(chipSelector, itemSelector, attr) {
    var chips = Array.prototype.slice.call(document.querySelectorAll(chipSelector));
    var targets = Array.prototype.slice.call(document.querySelectorAll(itemSelector));
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.classList.remove('chip-active'); });
        chip.classList.add('chip-active');
        var value = chip.getAttribute(attr);
        targets.forEach(function (item) {
          item.hidden = value !== 'all' && item.getAttribute('data-cat') !== value;
        });
      });
    });
  }
  wireChips('[data-guide-chip]', '[data-guide-item]', 'data-guide-chip');
  wireChips('[data-play-chip]', '[data-play-item]', 'data-play-chip');

  var briefing = document.querySelector('[data-briefing-form]');
  if (briefing) {
    briefing.addEventListener('submit', function (event) {
      event.preventDefault();
      var note = document.querySelector('[data-briefing-note]');
      if (note) {
        note.textContent = 'Demo only. Nothing was stored or sent. '
          + 'The real briefing opens when a mailing list exists behind this form.';
      }
      briefing.reset();
    });
  }
})();
