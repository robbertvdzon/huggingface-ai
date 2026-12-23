# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.51.0", "gliner==0.2.22", "sentencepiece"]
# ///
"""Vind mogelijke knopen voor een kennisgraaf in een fictieve passage."""
import sys
from gliner import GLiNER

tekst = " ".join(sys.argv[1:]) or "In 1924 opende Anna Visser een bakkerij in Heemskerk."
model = GLiNER.from_pretrained("urchade/gliner_multi-v2.1")
for groep in model.predict_entities(tekst, ["person", "location", "year", "business"]):
    print(groep["label"], groep["text"], groep["start"], groep["end"])
