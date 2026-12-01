// Mobile menu
document.querySelectorAll('.nav-toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var links = document.getElementById(btn.getAttribute('aria-controls'));
    var open = links.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
});

// Footer year
document.querySelectorAll('[data-year]').forEach(function (el) {
  el.textContent = new Date().getFullYear();
});

// Forms are handled by Netlify Forms when the site is deployed on Netlify.
// Submit in the background, then either go to a thank-you page or show a message.
document.querySelectorAll('form[data-netlify]').forEach(function (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var btn = form.querySelector('button[type="submit"]');
    if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
    fetch('/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams(new FormData(form)).toString()
    }).finally(function () {
      var next = form.getAttribute('data-redirect');
      if (next) { window.location.href = next; return; }
      form.reset();
      if (btn) { btn.disabled = false; btn.textContent = btn.getAttribute('data-label') || 'Send'; }
      var ok = form.querySelector('.form-success');
      if (ok) ok.style.display = 'block';
    });
  });
});

// Prefill "interest" on the contact form from ?interest=
(function () {
  var sel = document.getElementById('c-interest');
  var v = new URLSearchParams(location.search).get('interest');
  if (sel && v) sel.value = v;
})();

// Blog category filter
(function () {
  var chips = document.querySelectorAll('.chip[data-filter]');
  if (!chips.length) return;
  var cards = document.querySelectorAll('.post-card[data-cats]');
  var count = document.getElementById('post-count');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
      var n = 0;
      cards.forEach(function (card) {
        var show = f === 'all' || card.getAttribute('data-cats').split(' ').indexOf(f) !== -1;
        card.hidden = !show;
        if (show) n++;
      });
      if (count) count.textContent = n;
    });
  });
})();
