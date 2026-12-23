# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Haal e-mailadressen uit één kort bericht."""
import sys
from transformers import AutoTokenizer, pipeline

naam = "LokaalHub/nl-lokaal-middel"
revisie = "80beafcd0c543ad16a9894a46d1522b4b3778d61"
tokenizer = AutoTokenizer.from_pretrained(naam, revision=revisie, trim_offsets=False)
herken = pipeline("token-classification", model=naam, revision=revisie,
                  tokenizer=tokenizer, aggregation_strategy="simple", device="cpu")
tekst = " ".join(sys.argv[1:]) or "Mail me op sam@example.org."
for groep in herken(tekst):
    if groep["entity_group"] == "EMAIL":
        print(tekst[groep["start"]:groep["end"]])
