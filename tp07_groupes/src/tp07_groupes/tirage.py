"""Tirage au sort et répartition des étudiants en groupes."""

import random


def former_groupes(noms: list[str], taille: int) -> list[list[str]]:
    """Mélange les noms puis les répartit en groupes de la taille indiquée.

    La liste reçue n'est pas modifiée ; le dernier groupe peut être incomplet.
    Lève ValueError si la taille n'est pas strictement positive.
    """
    if taille <= 0:
        raise ValueError(f"Taille de groupe incorrecte : {taille}.")
    melange = random.sample(noms, len(noms))
    return [melange[debut : debut + taille] for debut in range(0, len(melange), taille)]


def equilibrer(groupes: list[list[str]]) -> list[list[str]]:
    """Si le dernier groupe n'a qu'un membre, celui-ci rejoint le groupe précédent."""
    resultat = [groupe.copy() for groupe in groupes]
    if len(resultat) >= 2 and len(resultat[-1]) == 1:
        resultat[-2].extend(resultat.pop())
    return resultat
