"""Fabrique le fichier mesures.csv du TP 14."""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

OPERATEURS = {"SahelTel": 9.0, "NigerNet": 6.5, "Kaoura Mobile": 4.5}
QUARTIERS = {
    "Plateau": 1.2,
    "Yantala": 1.0,
    "Lazaret": 0.9,
    "Harobanda": 0.7,
    "Talladjé": 0.8,
}
DEBUT = datetime(2026, 11, 2, 6, 0)
NOMBRE_DE_MESURES = 600

random.seed(1447)
lignes: list[list[str]] = [["instant", "quartier", "operateur", "debit", "latence"]]

for _ in range(NOMBRE_DE_MESURES):
    instant = DEBUT + timedelta(days=random.randrange(7), hours=random.randrange(18))
    operateur = random.choice(list(OPERATEURS))
    quartier = random.choice(list(QUARTIERS))
    charge = 0.55 if 19 <= instant.hour <= 22 else 1.0
    base = OPERATEURS[operateur] * QUARTIERS[quartier] * charge
    debit = round(random.triangular(0.3 * base, 1.7 * base, base), 2)
    latence = round(random.triangular(25, 180, 400 / (debit + 4)))

    # Introduction de quelques anomalies réalistes
    debit_str = str(debit) if random.random() > 0.03 else ""
    latence_str = str(latence) if random.random() > 0.05 else ""

    lignes.append(
        [
            instant.strftime("%Y-%m-%d %H:%M:%S"),
            quartier,
            operateur,
            debit_str,
            latence_str,
        ]
    )

# Ajout de quelques doublons
lignes.append(lignes[4])
lignes.append(lignes[5])

chemin = Path("mesures.csv")
with chemin.open("w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerows(lignes)

print(f"Fichier {chemin} créé avec succès ({len(lignes) - 1} lignes).")