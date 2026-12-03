# TP13 — Gestion de la bibliothèque (SQLite & bases de données)

## Réponses aux questions du TP

### Q1 : Empêcher qu'un livre soit emprunté deux fois

La vérification se fait dans la méthode `emprunter`, qui interroge la table (`WHERE date_retour IS NULL`), et par les contraintes d'intégrité de la base.

Si deux bibliothécaires enregistraient le même emprunt au même instant, la première transaction réussirait et la seconde échouerait (`LivreDejaEmprunteError` ou `sqlite3.IntegrityError`), sans incohérence dans la base.

### Q2 : Emplacement des identifiants et mots de passe

Les identifiants et mots de passe ne doivent **jamais** figurer dans le code source ni dans Git. Pour PostgreSQL, ils sont lus depuis des variables d'environnement (par exemple `SCOLARITE_POSTGRES`).