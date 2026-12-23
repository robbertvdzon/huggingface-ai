# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Laat BERTje één ontbrekend token voorspellen in een Nederlandse zin."""
import sys
from transformers import pipeline

zin = " ".join(sys.argv[1:]) or "De hoofdstad van Nederland is [MASK]."
if zin.count("[MASK]") != 1:
    sys.exit("Gebruik precies één [MASK] in de zin en zet de zin tussen aanhalingstekens.")

vul_in = pipeline(
    "fill-mask",
    model="GroNLP/bert-base-dutch-cased",
    device="cpu",
)
for optie in vul_in(zin, top_k=5):
    print(f"{optie['score']:7.2%}  {optie['sequence']}")
