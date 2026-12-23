# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Draai met uv run proef.py. Alle teksten zijn fictief."""
import argparse
import json
from transformers import AutoTokenizer, pipeline

modellen = {
    "klein": "b11499f1867efbf32049fddae1cd70e8908ee963",
    "middel": "80beafcd0c543ad16a9894a46d1522b4b3778d61",
}
mails = [
    "Ik ben Sam Jansen. Kan de monteur vrijdag komen? Mail me op sam@example.org.",
    "Vrijdag lukt niet. Kan het maandag? Groet, Sam",
    "Mijn oven is weer kapot. Het gaat om werkbon 12345678.",
    "De monteur moet naar de Kerkstraat 12 in Haarlem. Bel me op 06-12345678.",
]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--tekst", help="Analyseer één eigen tekst")
parser.add_argument("--herstel", action="store_true", help="Pas de tokenizer van middel aan")
args = parser.parse_args()
if args.tekst is not None:
    mails = [args.tekst]

resultaten = []
for versie, revisie in modellen.items():
    naam = f"LokaalHub/nl-lokaal-{versie}"
    opties = {"trim_offsets": False} if versie == "middel" and args.herstel else {}
    tokenizer = AutoTokenizer.from_pretrained(naam, revision=revisie, **opties)
    herken = pipeline(
        "token-classification",
        model=naam,
        tokenizer=tokenizer,
        revision=revisie,
        aggregation_strategy="simple",
        device="cpu",
    )
    for mail in mails:
        if len(tokenizer(mail)["input_ids"]) > 512:
            parser.error("Gebruik voor deze proef een korte tekst van maximaal 512 tokens.")
        gevonden = []
        for groep in herken(mail):
            begin, einde = groep["start"], groep["end"]
            gevonden.append({
                "tekst": mail[begin:einde],
                "label": groep["entity_group"],
                "begin": begin,
                "einde": einde,
                "score": round(float(groep["score"]), 4),
            })
        resultaten.append({"model": versie, "mail": mail, "gevonden": gevonden})

print(json.dumps(resultaten, ensure_ascii=False, indent=2))
