"""Programme principal : lit les ventes, calcule, écrit les rapports."""

import sys
from pathlib import Path

from tp09_ventes.calculs import (
    chiffre_par_article,
    chiffre_par_client,
    chiffre_par_jour,
)
from tp09_ventes.ecriture import ecrire_chiffre_par_jour, ecrire_rapport, ecrire_resume
from tp09_ventes.lecture import lire_ventes

FICHIER_VENTES = Path("donnees") / "ventes.csv"
DOSSIER_SORTIES = Path("sorties")


def main() -> None:
    """Enchaîne lecture, calculs et écritures."""
    try:
        ventes, anomalies = lire_ventes(FICHIER_VENTES)
    except FileNotFoundError as erreur:
        print(f"Fichier des ventes introuvable : {erreur.filename}")
        print("Lancez le programme depuis le dossier du projet.")
        sys.exit(1)

    par_article = chiffre_par_article(ventes)
    par_client = chiffre_par_client(ventes)
    par_jour = chiffre_par_jour(ventes)
    total = sum(par_article.values())

    DOSSIER_SORTIES.mkdir(exist_ok=True)
    ecrire_rapport(DOSSIER_SORTIES / "rapport.txt", par_article, total, anomalies)
    ecrire_resume(
        DOSSIER_SORTIES / "resume.json",
        len(ventes),
        total,
        par_article,
        par_client,
        par_jour,
    )
    ecrire_chiffre_par_jour(DOSSIER_SORTIES / "chiffre_par_jour.csv", par_jour)

    print(f"{len(ventes)} ventes lues, {len(anomalies)} anomalie(s).")
    for anomalie in anomalies:
        print(f"  {anomalie}")
    print(f"Fichiers écrits dans le dossier {DOSSIER_SORTIES}/")


if __name__ == "__main__":
    main()
