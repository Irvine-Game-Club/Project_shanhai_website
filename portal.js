const slides = [...document.querySelectorAll('.slide')];
const dots = [...document.querySelectorAll('.dot')];
let active = 0;
function select(index) {
  active = (index + slides.length) % slides.length;
  slides.forEach((el,i) => {
    el.hidden = i !== active;
    dots[i].setAttribute('aria-pressed',String(i === active));
  });
}
dots.forEach((el,i) => el.onclick = () => select(i));
document.querySelector('#prev').onclick = () => select(active - 1);
document.querySelector('#next').onclick = () => select(active + 1);
const menu = document.querySelector('details');
document.addEventListener('click', e => { if (!menu.contains(e.target)) menu.open=false; });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') menu.open = false;
  if (e.key === 'ArrowRight') select(active+1);
  if (e.key === 'ArrowLeft') select(active-1);
});
const hero = document.querySelector('.hero');
let start;
hero.addEventListener('touchstart', e => { start = e.touches[0].clientX; }, {passive:true});
hero.addEventListener('touchend', e => {
  const dx = e.changedTouches[0].clientX-start;
  if (Math.abs(dx)>65) select(active-Math.sign(dx));
});
