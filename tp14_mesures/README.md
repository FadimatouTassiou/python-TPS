# 📊 TP 14 — Analyse de la Qualité du Réseau Mobile à Niamey

Ce projet est un travail pratique consacré à la manipulation et à la représentation visuelle de données volumineuses à l'aide des bibliothèques **pandas** et **Matplotlib**.

---

## 🎯 Objectifs du TP

L'objectif est d'analyser **600 mesures réelles et simulées** de qualité de service mobile (débit et latence) collectées dans 5 quartiers de Niamey pour 3 opérateurs télécoms (*SahelTel*, *NigerNet*, *Kaoura Mobile*).

### Travaux réalisés :

1. **Diagnostic & Nettoyage (`pandas`)** :
   * Détection et suppression des doublons.
   * Traitement des valeurs manquantes (`NaN`) et conversion des types temporels (`datetime`).
2. **Statistiques descriptives** :
   * Calcul du débit moyen et médian par opérateur.
   * Latence médiane par quartier et identification du quartier présentant la plus forte disparité entre opérateurs.
   * Calcul du taux de mesures dégradées (< 2 Mbit/s).
   * Analyse des plages horaires de congestion du réseau.
3. **Représentation graphique (`Matplotlib`)** :
   * Génération du diagramme à barres `debit_par_operateur.png`.
   * Génération des courbes temporelles d'évolution horaire `debit_par_heure.png`.

---

## ⚡ Exécution

```bash
# 1. Génération du jeu de données d'essai
uv run python creer_mesures.py

# 2. Lancement de l'analyse et génération des graphiques
uv run python -m tp14_mesures.analyse

# 3. Validation de la qualité et des tests
uv run ruff check .
uv run mypy src
uv run pytest
```

---

## 🚀 Instructions pour valider sur Git & GitHub

```bash
cd ~/premier_projet/tp14_mesures
git add README.md
git commit -m "docs: ajout du README expliquant le TP 14"
git push
```