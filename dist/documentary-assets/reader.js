function updateReadingLine() {
  const range = document.documentElement.scrollHeight - innerHeight;
  document.querySelector('.reading-line').style.setProperty('--progress', range > 0 ? scrollY / range : 0);
}
document.addEventListener('toggle', updateReadingLine, true);
addEventListener('scroll', updateReadingLine, {passive:true});
addEventListener('resize', updateReadingLine);
updateReadingLine();

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const arrivals = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('arrived');
      arrivals.unobserve(entry.target);
    });
  }, {threshold: 0.1});
  document.querySelectorAll('.chapter-head, .chapter .photo').forEach(element => arrivals.observe(element));
}
