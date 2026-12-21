const slides = [...document.querySelectorAll('.slide')];
const dots = [...document.querySelectorAll('.dot')];
const hero = document.querySelector('.hero');
const languages = document.querySelector('header details');
const toggle = document.querySelector('.toggle');
const nav = document.querySelector('#primary');
const games = document.querySelector('#games');
const studio = document.querySelector('#studio');
const langLinks = [...languages.querySelectorAll('a')];
let active = 0;
let lastSection;

function syncLinks() {
  const inGames = games.getBoundingClientRect().top <= document.querySelector('header').offsetHeight+10;
  const atStudio = studio.getBoundingClientRect().top <= window.innerHeight * .55;
  const section = [atStudio,inGames,active].join('-');
  if (lastSection === section) return;
  lastSection = section;
  nav.children[3].setAttribute('aria-current',atStudio ? 'location':'false');
  nav.children[0].setAttribute('aria-current',inGames || atStudio ? 'false':'location');
  nav.children[1].setAttribute('aria-current',inGames && !atStudio ? 'location':'false');
  for (const link of langLinks) {
    link.hash = atStudio ? 'studio' : inGames ? 'games' : active ? 'slide-'+active : '';
  }
}
function select(index) {
  active = (index + slides.length) % slides.length;
  slides.forEach((el,i) => {
    el.hidden = i !== active;
    dots[i].setAttribute('aria-pressed',String(i === active));
  });
  syncLinks();
}
dots.forEach((el,i) => el.onclick = () => select(i));
document.querySelector('#prev').onclick = () => select(active - 1);
document.querySelector('#next').onclick = () => select(active + 1);

function setMenu(open) {
  toggle.setAttribute('aria-expanded',String(open));
  nav.classList.toggle('open',open);
  if (open) languages.open=false;
}
toggle.onclick = () => {
  setMenu(!nav.classList.contains('open'));
  if (nav.classList.contains('open')) nav.querySelector('a').focus();
};
document.addEventListener('click', e => {
  if (!languages.contains(e.target)) languages.open=false;
  if (!toggle.contains(e.target)) setMenu(false);
});
document.addEventListener('focusin', e => {
  if (!languages.contains(e.target)) languages.open=false;
  if (!nav.contains(e.target) && !toggle.contains(e.target)) setMenu(false);
});
document.addEventListener('keydown', e => {
  if (document.querySelector('dialog[open]')) return;
  if (e.key === 'Escape') {
    if (languages.open) languages.querySelector('summary').focus();
    if (nav.classList.contains('open')) toggle.focus();
    languages.open=false;
    setMenu(false);
  }
  if (languages.open || nav.classList.contains('open') || e.altKey || e.ctrlKey ||
      e.metaKey || hero.getBoundingClientRect().bottom < 120) return;
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    if (e.target.closest('.slide')) document.querySelector('#next').focus();
    select(active + (e.key === 'ArrowRight' ? 1 : -1));
  }
});
let start;
hero.addEventListener('touchstart', e => {
  start = e.touches.length === 1 ? e.touches[0] : null;
}, {passive:true});
hero.addEventListener('touchend', e => {
  if (!start) return;
  const dx = e.changedTouches[0].clientX - start.clientX;
  const dy = e.changedTouches[0].clientY - start.clientY;
  if (Math.abs(dx)>55 && Math.abs(dx)>1.5*Math.abs(dy)) select(active - Math.sign(dx));
  start=null;
}, {passive:true});
window.addEventListener('scroll',syncLinks,{passive:true});
window.addEventListener('resize',syncLinks);
const initial = location.hash.match(/^#slide-(\d+)$/);
select(initial ? Number(initial[1]) : 0);
function toCover() {
  if (active) select(0);
}
document.querySelectorAll('a[href="#home"]').forEach(a=>a.addEventListener('click',toCover));
window.addEventListener('hashchange',()=>{
  if (location.hash==='#home' || !location.hash) toCover();
});
for (const trigger of document.querySelectorAll('[data-panel]')) {
  const panel = document.getElementById(trigger.dataset.panel);
  trigger.setAttribute('aria-haspopup','dialog');
  trigger.setAttribute('aria-controls',panel.id);
  trigger.addEventListener('click',() => panel.showModal());
}
for (const panel of document.querySelectorAll('dialog')) {
  panel.addEventListener('click',e => {
    const rect = panel.getBoundingClientRect();
    if (e.target === panel && (e.clientX < rect.left || e.clientX > rect.right ||
        e.clientY < rect.top || e.clientY > rect.bottom)) panel.close();
  });
}
