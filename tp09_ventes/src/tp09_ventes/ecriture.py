"""Écriture des résultats : rapport texte, résumé JSON et fichier CSV."""

import csv
import json
from datetime import date
from pathlib import Path


def ecrire_rapport(
    chemin: Path, par_article: dict[str, int], total: int, anomalies: list[str]
) -> None:
    """Écrit le rapport texte ; le mode "w" remplace le contenu à chaque lancement."""
    classement = sorted(par_article.items(), key=lambda couple: couple[1], reverse=True)
    with chemin.open("w", encoding="utf-8") as fichier:
        fichier.write("Chiffre d'affaires par article\n")
        fichier.write("-" * 32 + "\n")
        for article, montant in classement:
            fichier.write(f"{article:<20}{montant:>12} FCFA\n")
        fichier.write("-" * 32 + "\n")
        fichier.write(f"{'TOTAL':<20}{total:>12} FCFA\n")
        fichier.write("\n")
        fichier.write(f"Anomalies ({len(anomalies)})\n")
        for anomalie in anomalies:
            fichier.write(f"  {anomalie}\n")


def ecrire_resume(
    chemin: Path,
    nombre_ventes: int,
    total: int,
    par_article: dict[str, int],
    par_client: dict[str, int],
    par_jour: dict[str, int],
) -> None:
    """Écrit le résumé de l'analyse au format JSON."""
    resume = {
        "date": date.today().isoformat(),
        "ventes_valides": nombre_ventes,
        "total_general": total,
        "chiffre_par_article": par_article,
        "chiffre_par_client": par_client,
        "chiffre_par_jour": par_jour,
    }
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(resume, fichier, ensure_ascii=False, indent=2)


def ecrire_chiffre_par_jour(chemin: Path, par_jour: dict[str, int]) -> None:
    """Écrit le chiffre d'affaires de chaque jour dans un fichier CSV."""
    with chemin.open("w", encoding="utf-8", newline="") as fichier:
        redacteur = csv.writer(fichier, delimiter=";")
        redacteur.writerow(["jour", "chiffre_affaires"])
        for jour, montant in par_jour.items():
            redacteur.writerow([jour, montant])
