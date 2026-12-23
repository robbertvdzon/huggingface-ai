# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Vat een kort bericht lokaal samen."""
import sys
from transformers import pipeline

tekst = " ".join(sys.argv[1:]) or (
    "De monteur kwam dinsdag voor de oven. Hij had het onderdeel niet bij zich. "
    "De klant wil donderdag teruggebeld worden. Een nieuwe afspraak is nog niet gemaakt."
)
schrijf = pipeline("text-generation", model="Qwen/Qwen2.5-1.5B-Instruct", device="cpu")
berichten = [
    {"role": "system", "content": "Vat de tekst samen in één Nederlandse zin. Behoud de terugbelafspraak."},
    {"role": "user", "content": tekst},
]
print(schrijf(berichten, do_sample=False, max_new_tokens=80, return_full_text=False)[0]["generated_text"])
