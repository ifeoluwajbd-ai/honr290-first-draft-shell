document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('#editor-note');
  const status = form.querySelector('[role=status]');
  const field = form.elements.page;
  const requestedPage = new URLSearchParams(location.search).get('page');
  if (requestedPage) field.value = requestedPage.slice(0, 650);
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const subject = form.elements.topic.value + ' — When the River Is the Only Choice';
    const contents = [subject, '', field.value.trim() && 'Page or entry: ' + field.value.trim(), '', form.elements.message.value.trim()].filter(x => x !== false).join('\n');
    const method = event.submitter?.value || 'download';
    if (method === 'email') {
      location.href='mailto:' + encodeURIComponent(form.dataset.email || '').replace('%40','@') + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(contents);
      status.textContent='Email draft prepared. Review it in your email app before sending.';
      return;
    }
    if (method === 'copy') {
      try { await navigator.clipboard.writeText(contents); status.textContent = 'Note copied. You can paste it into your message to the project editor.'; return; }
      catch { status.textContent='Clipboard access is unavailable. A text copy is ready to download below.'; }
    }
    const a=document.createElement('a'), url=URL.createObjectURL(new Blob([contents],{type:'text/plain;charset=utf-8'}));
    a.href=url; a.download='When-the-River-editor-note.txt'; document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 5000);
    status.textContent = 'Your note was saved as a text file. You can email it to ' + form.dataset.email + '.';
  });
});
