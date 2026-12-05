"""Tests unitaires pour l'analyse des mesures réseau."""

import pandas as pd
import pytest

from tp14_mesures.analyse import (
    calculer_stats_operateurs,
    calculer_taux_degrade,
)


@pytest.fixture
def donnees_test() -> pd.DataFrame:
    """Jeu de données de test minimal."""
    return pd.DataFrame(
        {
            "instant": pd.to_datetime(
                ["2026-11-02 08:00:00", "2026-11-02 09:00:00", "2026-11-02 10:00:00"]
            ),
            "quartier": ["Plateau", "Yantala", "Plateau"],
            "operateur": ["SahelTel", "SahelTel", "NigerNet"],
            "debit": [1.5, 4.5, 8.0],
            "latence": [50.0, 40.0, 30.0],
        }
    )


def test_calculer_stats_operateurs(donnees_test: pd.DataFrame) -> None:
    stats = calculer_stats_operateurs(donnees_test)
    assert "SahelTel" in stats.index
    assert stats.loc["SahelTel", "debit_moyen"] == pytest.approx(3.0)


def test_calculer_taux_degrade(donnees_test: pd.DataFrame) -> None:
    taux = calculer_taux_degrade(donnees_test)
    # SahelTel : 1 mesure sur 2 < 2.0 Mbit/s => 50 %
    assert taux["SahelTel"] == pytest.approx(50.0)
    # NigerNet : aucune mesure < 2.0 Mbit/s => 0 %
    assert taux["NigerNet"] == pytest.approx(0.0)