const toggle = document.querySelector('.menu');
const links = document.querySelector('.toplinks');
function setMenu(open) {
  links.classList.toggle('open',open);
  toggle.setAttribute('aria-expanded',String(open));
  toggle.textContent = open ? 'Close menu' : 'Menu';
}
document.documentElement.classList.add('enhanced');
toggle.addEventListener('click',() => setMenu(!links.classList.contains('open')));
document.addEventListener('keydown',e => {if(e.key==='Escape' && links.classList.contains('open')){setMenu(false);toggle.focus();}});
