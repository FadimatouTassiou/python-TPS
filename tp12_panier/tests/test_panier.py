"""Tests unitaires pour le panier de la boutique."""

import pytest

from tp12_panier.panier import (
    ArticleAbsentError,
    Panier,
    QuantiteInvalideError,
    calculer_frais,
    calculer_taux_remise,
)


def test_remise_seuil_exact_50000() -> None:
    """Vérifie que 50 000 FCFA donne 10 % de remise (seuil inclus)."""
    assert calculer_taux_remise(50_000) == 0.10


def test_frais_paiement_mobile() -> None:
    """Vérifie le calcul des frais pour le paiement mobile."""
    assert calculer_frais(15_000, "M") == 150
    assert calculer_frais(15_000, "m") == 150


def test_frais_mode_invalide_leve_value_error() -> None:
    """Un mode de paiement inconnu doit lever ValueError."""
    with pytest.raises(ValueError):
        calculer_frais(1000, "CB")


def test_ajouter_article_existant_cumule_la_quantite() -> None:
    """Ajouter un article déjà présent doit cumuler sa quantité."""
    panier = Panier()
    panier.ajouter("Riz", 3000, 2)
    panier.ajouter("Riz", 3000, 3)
    assert panier.quantite("Riz") == 5


def test_retirer_article_absent_leve_article_absent_error() -> None:
    """Retirer un article absent doit lever ArticleAbsentError."""
    panier = Panier()
    with pytest.raises(ArticleAbsentError):
        panier.retirer("Sucre", 1)


def test_retirer_quantite_excessive_leve_quantite_invalide() -> None:
    """Retirer plus que la quantité disponible doit lever QuantiteInvalideError."""
    panier = Panier()
    panier.ajouter("Lait", 1500, 2)
    with pytest.raises(QuantiteInvalideError):
        panier.retirer("Lait", 5)