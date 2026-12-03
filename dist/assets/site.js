document.documentElement.classList.add('site-js');
document.addEventListener('DOMContentLoaded', () => {
  const button = document.querySelector('.site-menu');
  const header = document.querySelector('.site-header, .edition-header');
  if (!button || !header) return;
  function toggle(open) {
    header.classList.toggle('menu-open', open);
    button.setAttribute('aria-expanded', String(open));
    button.textContent = open ? 'Close menu' : 'Menu';
  }
  button.addEventListener('click', () => toggle(button.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && header.classList.contains('menu-open')) {
      toggle(false); button.focus();
    }
  });
});
