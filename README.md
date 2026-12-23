# Hoe vind je een AI-model op Hugging Face?

[Lees de blog](https://robbertvdzon.github.io/huggingface-ai/) · [Zelf aan de slag](https://robbertvdzon.github.io/huggingface-ai/zelf.html)

Lokale Python-proeven voor softwareontwikkelaars. Gebruik [uv](https://docs.astral.sh/uv/) om de scripts vanaf de root van deze repo uit te voeren.

```sh
uv run docs/fill_mask.py 'De hoofdstad van Nederland is <mask>.'
uv run docs/mail.py --alle "Mail naar sam@example.org of bel 06-12345678 voor een afspraak op Kerkstraat 12 in Haarlem"
uv run docs/sentiment.py
uv run docs/zoeken.py "Ik wil mijn afspraak verzetten."
```

De eerste keer worden libraries en modelgewichten gedownload.

Start de site lokaal met `python3 -m http.server 8000 --directory docs` en open [localhost:8000](http://localhost:8000).

## Meer voorbeelden

[Alle 52 taken](https://robbertvdzon.github.io/huggingface-ai/#taken) · [Praktijkproeven](https://robbertvdzon.github.io/huggingface-ai/taken.html) · [Delen en hosten](https://robbertvdzon.github.io/huggingface-ai/delen.html)

```sh
uv run docs/mail.py "Mail me op sam@example.org."
uv run docs/archief.py
uv run docs/aanvullen.py
uv run docs/samenvatten.py
uv run docs/beeld.py foto.jpg
uv run docs/verkeer.py --uur 8 --regen
```

Gebruik voor beeldherkenning een eigen fotobestand. De verkeersproef traint op fictieve tellingen.
