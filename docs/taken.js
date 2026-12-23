const zoekveld = document.querySelector('#taakzoekveld');
const tabel = document.querySelector('#taaktabel');
const aantal = document.querySelector('#aantal');

function filterTaken() {
  const termen = zoekveld.value.toLowerCase().trim().split(/\s+/);
  let zichtbaar = 0;
  for (const groep of tabel.tBodies) {
    const [kop, ...taken] = groep.rows;
    const categorie = kop.textContent.toLowerCase();
    let treffers = 0;
    for (const taak of taken) {
      const tekst = categorie + ' ' + taak.textContent.toLowerCase();
      taak.hidden = !termen.every(term => tekst.includes(term));
      if (!taak.hidden) treffers++;
    }
    groep.hidden = treffers === 0;
    zichtbaar += treffers;
  }
  aantal.textContent = zichtbaar === 1 ? '1 taak' : zichtbaar + ' taken';
}

zoekveld.addEventListener('input', filterTaken);
document.querySelector('.taakzoeker').hidden = false;
filterTaken();
