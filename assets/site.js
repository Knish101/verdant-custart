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

// Forms: Netlify Forms handles submission when deployed on Netlify.
// Locally, show a friendly confirmation instead of a page reload.
document.querySelectorAll('form[data-netlify]').forEach(function (form) {
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = new URLSearchParams(new FormData(form)).toString();
    fetch('/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: data
    }).finally(function () {
      form.reset();
      var ok = form.querySelector('.form-success');
      if (ok) ok.style.display = 'block';
    });
  });
});
