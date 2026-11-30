"""Calculs sur les ventes ; ni lecture de fichier, ni affichage."""

from tp09_ventes.lecture import Vente


def montant_vente(vente: Vente) -> int:
    """Renvoie le montant d'une vente : quantité multipliée par prix unitaire."""
    return vente[3] * vente[4]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for vente in ventes:
        totaux[vente[2]] = totaux.get(vente[2], 0) + montant_vente(vente)
    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    totaux: dict[str, int] = {}
    for vente in ventes:
        totaux[vente[1]] = totaux.get(vente[1], 0) + montant_vente(vente)
    return totaux


def chiffre_par_jour(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu chaque jour."""
    totaux: dict[str, int] = {}
    for vente in ventes:
        totaux[vente[0]] = totaux.get(vente[0], 0) + montant_vente(vente)
    return totaux
