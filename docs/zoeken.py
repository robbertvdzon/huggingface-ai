# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3", "sentence-transformers==5.1.2"]
# ///
"""Zoek lokaal de best passende mail met uv run zoeken.py."""
import sys
from sentence_transformers import SentenceTransformer

mails = [
    "Kan de monteur een dag later komen?",
    "Mijn vaatwasser lekt alweer na de reparatie.",
    "Het bedrag op de rekening klopt volgens mij niet.",
]
vraag = " ".join(sys.argv[1:]) or "Ik wil mijn afspraak verzetten."
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    device="cpu",
)
vectoren = model.encode([vraag, *mails], normalize_embeddings=True)
print(vraag)
print("Aantal getallen per tekst:", len(vectoren[0]))
print("Eerste vijf:", vectoren[0][:5])
scores = vectoren[1:] @ vectoren[0]
for score, mail in sorted(zip(scores, mails), reverse=True):
    print(f"{score:.3f}  {mail}")
