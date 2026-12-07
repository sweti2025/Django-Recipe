document.querySelectorAll('.links a').forEach(function (a) {
  a.addEventListener('click', function () { document.body.classList.remove('menu-open'); });
});
var nav = document.querySelector('.nav');
function onScroll() { nav.classList.toggle('scrolled', window.scrollY > 20); }
window.addEventListener('scroll', onScroll); onScroll();
