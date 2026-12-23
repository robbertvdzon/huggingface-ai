function toonTekst(element, resultaat, modus) {
  const { mail, gevonden } = resultaat;
  element.replaceChildren();
  if (modus === 0) {
    element.textContent = mail;
    return;
  }
  let positie = 0;
  for (const groep of gevonden) {
    const markering = document.createElement('mark');
    markering.textContent = modus === 1 ? groep.tekst : '[' + groep.label + ']';
    markering.title = groep.label;
    element.append(mail.slice(positie, groep.begin), markering);
    positie = groep.einde;
  }
  element.append(mail.slice(positie));
}

function start(data) {
  const knoppen = document.querySelectorAll('.switch button');
  const uitleg = [
    'De oorspronkelijke, fictieve klantmail.',
    'Dit markeert nl-lokaal-middel. Zie je de losse S?',
    'Mijn code vervangt precies de gemarkeerde tekens.'
  ];
  function voorbeeld(modus) {
    toonTekst(document.querySelector('#voorbeeld'), data.find(r => r.model === 'middel'), modus);
    knoppen.forEach((knop, i) => knop.setAttribute('aria-pressed', i === modus));
    document.querySelector('#uitleg').textContent = uitleg[modus];
  }
  knoppen.forEach((knop, i) => knop.addEventListener('click', () => voorbeeld(i)));
  voorbeeld(1);
  document.querySelector('.switch').hidden = false;

  const keuze = document.querySelector('#mailkeuze');
  function vergelijk() {
    const resultaten = data.filter(r => r.mail === data[keuze.selectedIndex].mail);
    for (const resultaat of resultaten) {
      const vak = document.getElementById(resultaat.model);
      toonTekst(vak.querySelector('p'), resultaat, 1);
      vak.querySelector('small').textContent = resultaat.gevonden.map(
        groep => groep.label + ' ' + groep.begin + '–' + groep.einde
      ).join(' · ') || 'Geen markeringen';
    }
  }
  keuze.addEventListener('change', vergelijk);
  vergelijk();
  document.querySelector('#vergelijk').hidden = false;
}

fetch('resultaten.json').then(antwoord => antwoord.json()).then(start).catch(() => {
  document.querySelector('#uitleg').textContent = 'De voorbeelden zijn te bekijken in het JSON-bestand bij de proef.';
});
