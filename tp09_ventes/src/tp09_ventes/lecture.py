"""Lecture du fichier CSV des ventes."""

import csv
from pathlib import Path

type Vente = tuple[str, str, str, int, int]  # jour, client, article, quantite, prix

SEPARATEUR = ";"


def lire_entier(texte: str, nom: str) -> int:
    """Convertit un texte en entier strictement positif ; lève ValueError sinon."""
    try:
        valeur = int(texte)
    except ValueError as erreur:
        raise ValueError(f"{nom} : « {texte} » n'est pas un entier") from erreur
    if valeur <= 0:
        raise ValueError(f"{nom} doit être strictement positif ({valeur})")
    return valeur


def lire_ventes(chemin: Path) -> tuple[list[Vente], list[str]]:
    """Lit les ventes ; renvoie les ventes valides et les anomalies avec leur ligne.

    Une ligne fautive est ignorée : elle n'arrête pas la lecture.
    Lève FileNotFoundError si le fichier n'existe pas.
    """
    ventes: list[Vente] = []
    anomalies: list[str] = []

    with chemin.open(encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
        for ligne in lecteur:
            try:
                if None in ligne.values():
                    raise ValueError("ligne incomplète")
                quantite = lire_entier(ligne["quantite"], "quantité")
                prix = lire_entier(ligne["prix"], "prix")
                ventes.append(
                    (ligne["jour"], ligne["client"], ligne["article"], quantite, prix)
                )
            except ValueError as erreur:
                anomalies.append(f"ligne {lecteur.line_num} : {erreur}")

    return ventes, anomalies
