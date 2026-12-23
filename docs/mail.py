# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Haal e-mailadressen uit één kort bericht."""
import argparse
from transformers import AutoTokenizer, pipeline

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--alle", action="store_true", help="Toon alle herkende velden met hun label")
parser.add_argument("bericht", nargs="*")
args = parser.parse_args()

naam = "LokaalHub/nl-lokaal-middel"
revisie = "80beafcd0c543ad16a9894a46d1522b4b3778d61"
tokenizer = AutoTokenizer.from_pretrained(naam, revision=revisie, trim_offsets=False)
herken = pipeline("token-classification", model=naam, revision=revisie,
                  tokenizer=tokenizer, aggregation_strategy="simple", device="cpu")
tekst = " ".join(args.bericht) or "Mail me op sam@example.org."
for groep in herken(tekst):
    waarde = tekst[groep["start"]:groep["end"]]
    if args.alle:
        print(groep["entity_group"], waarde)
    elif groep["entity_group"] == "EMAIL":
        print(waarde)
