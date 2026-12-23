const voorbeelden = {
  'token-classification': ['Token Classification', 'Mail naar sam@example.org', 'EMAIL · sam@example.org'],
  'text-classification': ['Text Classification', 'Kan de monteur een dag later komen?', 'Planning'],
  'sentence-similarity': ['Sentence Similarity', '“Ik wil mijn afspraak verzetten” en “Kan de monteur een dag later komen?”', 'Gelijkenisscore van 0,299'],
  'fill-mask': ['Fill-Mask', 'De monteur komt <mask> langs.', 'Een mogelijke invulling is “morgen”'],
  'text-generation': ['Text Generation', 'def add(a, b): return a +', 'Het volgende token is “ b”'],
  'object-detection': ['Object Detection', 'Een foto van twee katten op de bank', 'Een label en een rechthoek per gevonden object'],
  'automatic-speech-recognition': ['Automatic Speech Recognition', 'Een geluidsopname van een interview', 'De uitgesproken woorden als tekst'],
  'tabular-regression': ['Tabular Regression', 'Werkdag, 8 uur, regen', '166 voertuigen per kwartier in de simulatie']
};

const taak = document.querySelector('#taak');
function toonVoorbeeld() {
  const [naam, invoer, uitvoer] = voorbeelden[taak.value];
  document.querySelector('#invoer').textContent = invoer;
  document.querySelector('#uitvoer').textContent = uitvoer;
  const filter = document.querySelector('#filter');
  filter.href = 'https://huggingface.co/models?pipeline_tag=' + taak.value;
  filter.textContent = 'Zoek op ' + naam + ' →';
}
taak.addEventListener('change', toonVoorbeeld);
toonVoorbeeld();
