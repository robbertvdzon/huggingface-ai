# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "transformers==4.57.3"]
# ///
"""Laat het geladen model per regel precies één token voorspellen."""
from time import perf_counter
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

naam = "Qwen/Qwen2.5-Coder-0.5B"
tokenizer = AutoTokenizer.from_pretrained(naam)
model = AutoModelForCausalLM.from_pretrained(naam).eval()
with torch.inference_mode():
    while True:
        try:
            code = input("Code (leeg om te stoppen): ")
        except EOFError:
            break
        if not code:
            break
        start = perf_counter()
        invoer = tokenizer(code, return_tensors="pt")
        scores = model(**invoer, use_cache=False, logits_to_keep=1).logits[0, -1]
        token = tokenizer.decode([scores.argmax().item()])
        print(repr(token), round(1000 * (perf_counter() - start)), "ms")
