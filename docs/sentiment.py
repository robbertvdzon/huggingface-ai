# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Classificeer een korte Nederlandse tekst met uv run sentiment.py."""
import sys
from transformers import pipeline

teksten = [" ".join(sys.argv[1:])] if sys.argv[1:] else [
    "De monteur was vriendelijk en alles werkt weer prima!",
    "Wat een ellende, mijn oven is alweer kapot.",
    "Kan de monteur vrijdag komen?",
]
classificeer = pipeline(
    "text-classification",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    device="cpu",
)
for tekst in teksten:
    print(tekst)
    for optie in classificeer(tekst, top_k=None):
        print(f"{optie['label']}: {optie['score']:.3f}")
