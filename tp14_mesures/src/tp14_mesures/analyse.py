"""Analyse et représentation des mesures de qualité internet à Niamey."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def charger_et_nettoyer(chemin: Path) -> pd.DataFrame:
    """Charge le fichier CSV, affiche le diagnostic et nettoie les données."""
    df = pd.read_csv(chemin, sep=";", parse_dates=["instant"])

    print("=== Diagnostic initial ===")
    print("Dimensions :", df.shape)
    print("Types des colonnes :\n", df.dtypes)
    print("\nValeurs manquantes par colonne :\n", df.isna().sum())
    print("Nombre de lignes en double :", df.duplicated().sum())

    # On conserve les lignes sans latence : le débit reste exploitable
    propres = df.drop_duplicates().dropna(subset=["debit"]).copy()
    print(f"\nNombre de lignes après nettoyage : {len(propres)}")
    return propres


def calculer_stats_operateurs(df: pd.DataFrame) -> pd.DataFrame:
    """Renvoie le débit moyen et médian par opérateur (moyenne décroissante)."""
    stats = df.groupby("operateur")["debit"].agg(["mean", "median"])
    stats.columns = ["debit_moyen", "debit_median"]
    return stats.sort_values(by="debit_moyen", ascending=False).round(2)


def calculer_latence_quartiers(df: pd.DataFrame) -> pd.Series:
    """Renvoie la latence médiane par quartier."""
    return df.groupby("quartier")["latence"].median().round(1)


def croiser_debit_quartier_operateur(df: pd.DataFrame) -> pd.DataFrame:
    """Tableau croisé : quartiers en lignes, opérateurs en colonnes (débit moyen)."""
    croise = df.pivot_table(
        index="quartier", columns="operateur", values="debit", aggfunc="mean"
    )
    return croise.round(2)


def calculer_taux_degrade(df: pd.DataFrame) -> pd.Series:
    """Pourcentage de mesures dégradées (< 2 Mbit/s) pour chaque opérateur."""
    degrades = df.assign(est_degrade=df["debit"] < 2.0)
    taux = degrades.groupby("operateur")["est_degrade"].mean() * 100
    return taux.round(1)


def debit_par_heure(df: pd.DataFrame) -> pd.Series:
    """Débit moyen selon l'heure de la journée (0 à 23h)."""
    df_heure = df.assign(heure=df["instant"].dt.hour)
    return df_heure.groupby("heure")["debit"].mean().round(2)


def tracer_debit_par_operateur(df: pd.DataFrame, sortie: Path) -> None:
    """Génère le diagramme à barres du débit moyen par opérateur."""
    stats = calculer_stats_operateurs(df)
    figure, axes = plt.subplots(figsize=(7, 4))
    axes.bar(stats.index, stats["debit_moyen"], color="#2f6f8f")
    axes.set_title("Débit descendant moyen par opérateur à Niamey")
    axes.set_ylabel("Débit moyen (Mbit/s)")
    figure.tight_layout()
    figure.savefig(sortie, dpi=150)
    plt.close(figure)


def tracer_debit_par_heure(df: pd.DataFrame, sortie: Path) -> None:
    """Génère les courbes du débit moyen selon l'heure pour chaque opérateur."""
    df_heure = df.assign(heure=df["instant"].dt.hour)
    croise = df_heure.pivot_table(
        index="heure", columns="operateur", values="debit", aggfunc="mean"
    )

    figure, axes = plt.subplots(figsize=(8, 4.5))
    for operateur in croise.columns:
        axes.plot(croise.index, croise[operateur], marker="o", label=operateur)

    axes.set_title("Évolution du débit moyen selon l'heure de la journée")
    axes.set_xlabel("Heure de la journée")
    axes.set_ylabel("Débit moyen (Mbit/s)")
    axes.legend(title="Opérateur")
    axes.grid(True, linestyle="--", alpha=0.5)
    figure.tight_layout()
    figure.savefig(sortie, dpi=150)
    plt.close(figure)


def main() -> None:
    """Programme principal d'analyse."""
    chemin_csv = Path("mesures.csv")
    if not chemin_csv.exists():
        print(f"Erreur : {chemin_csv} introuvable. Lancez creer_mesures.py d'abord.")
        return

    df = charger_et_nettoyer(chemin_csv)

    print("\n=== Débit par opérateur (Mbit/s) ===")
    print(calculer_stats_operateurs(df))

    print("\n=== Latence médiane par quartier (ms) ===")
    print(calculer_latence_quartiers(df))

    print("\n=== Tableau croisé Débit Moyen (Quartier x Opérateur) ===")
    croise = croiser_debit_quartier_operateur(df)
    print(croise)

    ecarts = croise.max(axis=1) - croise.min(axis=1)
    quartier_max_ecart = ecarts.idxmax()
    print(
        f"\nLe quartier présentant le plus grand écart entre opérateurs est : "
        f"{quartier_max_ecart} ({ecarts.max():.2f} Mbit/s d'écart)."
    )

    print("\n=== Taux de mesures dégradées (< 2 Mbit/s) ===")
    print(calculer_taux_degrade(df).apply(lambda x: f"{x:.1f} %"))

    heures = debit_par_heure(df)
    heure_creuse = int(str(heures.idxmax()))
    heure_chargee = int(str(heures.idxmin()))
    val_max = heures.max()
    val_min = heures.min()
    print(
        f"\nLe réseau est le plus fluide à {heure_creuse}h ({val_max} Mbit/s) "
        f"et le plus chargé à {heure_chargee}h ({val_min} Mbit/s)."
    )

    tracer_debit_par_operateur(df, Path("debit_par_operateur.png"))
    tracer_debit_par_heure(df, Path("debit_par_heure.png"))
    print("\nGraphiques 'debit_par_operateur.png' et 'debit_par_heure.png' générés !")


if __name__ == "__main__":
    main()