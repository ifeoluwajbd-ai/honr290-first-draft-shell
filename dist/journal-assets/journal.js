(() => {
  'use strict';
  const form = document.getElementById('jr-filters');
  if (!form) return;
  const cards = Array.from(document.querySelectorAll('#jr-grid .jr-card'));
  const collections = Array.from(document.querySelectorAll('.jr-collection'));
  const count = document.getElementById('jr-count');
  const empty = document.getElementById('jr-empty');
  const query = form.querySelector('input[type=search]');
  const filters = Array.from(form.querySelectorAll('select'));
  const parameter = field => 'photo-' + field.name;
  function restore() {
    const params = new URLSearchParams(location.search);
    for (const field of filters) {
      const value = params.get(parameter(field));
      field.value = Array.from(field.options).some(option => option.value === value) ? value : '';
    }
    query.value = params.get('photo-query') || '';
    render();
  }
  function render() {
    let found = 0;
    const words = query.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    for (const card of cards) {
      card.hidden = !filters.every(field => !field.value || card.dataset[field.name] === field.value) ||
        !words.every(word => (card.textContent + ' ' + card.dataset.query).toLowerCase().includes(word));
      if (!card.hidden) found++;
    }
    for (const collection of collections) {
      collection.hidden = !collection.querySelector('.jr-card:not([hidden])');
    }
    count.textContent = found + (found === 1 ? ' photograph' : ' photographs');
    empty.hidden = found !== 0;
  }
  function save() {
    render();
    const url = new URL(location.href);
    for (const field of filters) {
      if (field.value) url.searchParams.set(parameter(field), field.value);
      else url.searchParams.delete(parameter(field));
    }
    // File previews can restrict History API updates. Filtering still operates locally.
    if (query.value.trim()) url.searchParams.set('photo-query', query.value.trim());
    else url.searchParams.delete('photo-query');
    try { history.replaceState(history.state, '', url); } catch {}
  }
  form.addEventListener('change', save);
  query.addEventListener('input', save);
  form.addEventListener('reset', event => {
    event.preventDefault();
    for (const field of filters) field.value = '';
    query.value = '';
    save();
  });
  form.addEventListener('submit', event => event.preventDefault());
  window.addEventListener('popstate', restore);
  window.addEventListener('hashchange', () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.closest('.jr-collection')?.hidden || target?.matches('.jr-card[hidden]')) {
      for (const field of filters) field.value = '';
      query.value = '';
      save();
      target.scrollIntoView();
    }
  });
  restore();
  form.hidden = false;
})();
