(() => {
  const form = document.querySelector('.re-filters');
  if (!form) return;
  const area = form.elements.area;
  const topic = form.elements.topic;
  const records = [...document.querySelectorAll('.re-record')];
  const groups = [...document.querySelectorAll('.re-group')];
  const status = form.querySelector('output');
  const emptyMessage = document.querySelector('.re-empty');

  function apply() {
    let count = 0;
    for (const record of records) {
      const placeMatches = !area.value || record.dataset.area === area.value;
      const topicMatches = !topic.value || record.dataset.topics.split(' ').includes(topic.value);
      record.hidden = !(placeMatches && topicMatches);
      if (!record.hidden) count += 1;
    }
    for (const group of groups) group.hidden = !group.querySelector('.re-record:not([hidden])');
    emptyMessage.hidden = count !== 0;
    status.textContent = count + (count === 1 ? ' source' : ' sources');
  }

  function revealLinkedRecord() {
    const record = document.getElementById(location.hash.slice(1));
    if (record && record.classList.contains('re-record') && record.hidden) {
      area.value = '';
      topic.value = '';
      apply();
      record.scrollIntoView();
    }
  }

  form.addEventListener('change', apply);
  form.addEventListener('reset', () => requestAnimationFrame(apply));
  form.addEventListener('submit', event => event.preventDefault());
  window.addEventListener('hashchange', revealLinkedRecord);
  form.hidden = false;
  apply();
  revealLinkedRecord();
})();
