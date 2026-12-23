for (const blok of document.querySelectorAll('pre.terminal')) {
  const code = blok.querySelector('code');
  const knop = document.createElement('button');
  knop.type = 'button';
  knop.textContent = 'Kopieer';
  knop.setAttribute('aria-live', 'polite');
  let timer;
  knop.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      knop.textContent = 'Gekopieerd';
    } catch {
      const selectie = window.getSelection();
      selectie.selectAllChildren(code);
      knop.textContent = 'Kopieer met ⌘C';
    }
    clearTimeout(timer);
    timer = setTimeout(() => { knop.textContent = 'Kopieer'; }, 2500);
  });
  blok.prepend(knop);
}
