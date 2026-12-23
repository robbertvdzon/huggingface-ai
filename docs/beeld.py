# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["torch==2.8.0", "torchvision==0.23.0", "transformers==4.57.3", "timm", "pillow"]
# ///
"""Geef een lokaal bestand als argument. De coördinaten staan in pixels."""
import argparse
from PIL import Image, ImageOps
from transformers import pipeline

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("foto")
args = parser.parse_args()
detecteer = pipeline("object-detection", model="facebook/detr-resnet-50", device="cpu",
                      model_kwargs={"use_pretrained_backbone": False}, use_fast=True)
with Image.open(args.foto) as foto:
    beeld = ImageOps.exif_transpose(foto).convert("RGB")
    objecten = detecteer(beeld, threshold=0.8)
    if not objecten:
        print("Geen objecten gevonden boven de drempel.")
    for objectinfo in objecten:
        print(objectinfo["label"], round(objectinfo["score"], 3), objectinfo["box"])
