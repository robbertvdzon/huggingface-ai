# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Laat RobBERT één ontbrekend token voorspellen in een Nederlandse zin."""
import sys
from transformers import pipeline

zin = " ".join(sys.argv[1:]) or "De hoofdstad van Nederland is <mask>."
if zin.count("<mask>") != 1:
    sys.exit("Gebruik precies één <mask> in de zin en zet de zin tussen aanhalingstekens.")

vul_in = pipeline(
    "fill-mask",
    model="DTAI-KULeuven/robbert-2023-dutch-base",
    device="cpu",
)
for optie in vul_in(zin, top_k=5):
    print(f"{optie['score']:7.2%}  {optie['sequence']}")
