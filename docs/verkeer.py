# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["scikit-learn==1.7.2"]
# ///
"""Synthetische kwartiertellingen voor één meetpunt, beginnend op maandag."""
import argparse
from random import Random
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--uur", type=int, choices=range(24), default=8)
parser.add_argument("--regen", action="store_true")
parser.add_argument("--weekend", action="store_true")
args = parser.parse_args()
loting = Random(42)
invoer, tellingen = [], []
for kwartier in range(56 * 96):
    uur = kwartier % 96 // 4
    weekend = kwartier // 96 % 7 >= 5
    regen = loting.random() < 0.25
    spits = not weekend and uur in (7, 8, 16, 17)
    gemiddeld = 35 + 55 * (7 <= uur < 20) + 90 * spits - 14 * regen
    invoer.append([uur, weekend, regen])
    tellingen.append(round(loting.gauss(gemiddeld, 8)))

grens = 49 * 96
model = RandomForestRegressor(n_estimators=50, random_state=42)
model.fit(invoer[:grens], tellingen[:grens])
test = model.predict(invoer[grens:])
vorige_week = tellingen[grens - 7 * 96:grens]
print("Gemiddelde absolute fout in de laatste week, voertuigen per kwartier")
print("Vorige week:", round(mean_absolute_error(tellingen[grens:], vorige_week), 1))
print("Model:", round(mean_absolute_error(tellingen[grens:], test), 1))
aantal = model.predict([[args.uur, args.weekend, args.regen]])[0]
print("Verwacht aantal per kwartier:", round(aantal))
