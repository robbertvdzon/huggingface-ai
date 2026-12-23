# Hoe vind je een AI-model op Hugging Face?

[Lees de blog](https://robbertvdzon.github.io/huggingface-ai/) · [Lokale voorbeelden](https://robbertvdzon.github.io/huggingface-ai/taken.html)

Voor [sentimentanalyse via REST](https://robbertvdzon.github.io/huggingface-ai/sentiment.html) gebruik je Ollama. Voor de overige voorbeelden open je Terminal op je Mac. Installeer [uv](https://docs.astral.sh/uv/) zo nodig met `brew install uv`. Kies een voorbeeld en voer het commando uit vanuit een willekeurige map.

```sh
uv run https://robbertvdzon.github.io/huggingface-ai/fill_mask.py 'De hoofdstad van Nederland is [MASK].'
```

De scripts draaien lokaal. Bij de eerste start downloadt uv de benodigde bibliotheken en halen de voorbeelden hun modelbestanden op. De verkeersproef traint zelf op fictieve tellingen.

- [Een ontbrekend woord invullen](https://robbertvdzon.github.io/huggingface-ai/fill-mask.html) · Fill-Mask
- [Contactgegevens uit een mail halen](https://robbertvdzon.github.io/huggingface-ai/mail.html) · Token Classification
- [Het sentiment van een bericht bepalen](https://robbertvdzon.github.io/huggingface-ai/sentiment.html) · Text Classification
- [Zoeken op betekenis](https://robbertvdzon.github.io/huggingface-ai/zoeken.html) · Sentence Similarity
- [Katten op een foto aanwijzen](https://robbertvdzon.github.io/huggingface-ai/beeld.html) · Object Detection
- [Een regel code aanvullen](https://robbertvdzon.github.io/huggingface-ai/code.html) · Text Generation
- [Een werkbon inkorten](https://robbertvdzon.github.io/huggingface-ai/samenvatten.html) · Summarization
- [Namen in een archieftekst vinden](https://robbertvdzon.github.io/huggingface-ai/archief.html) · Token Classification
- [Verkeersdrukte voorspellen](https://robbertvdzon.github.io/huggingface-ai/verkeer.html) · Tabular Regression
