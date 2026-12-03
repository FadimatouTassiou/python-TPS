"""Point d'entrée du TP13."""

import sqlite3
from contextlib import closing
from .stockage_sqlite import Catalogue


def main() -> None:
    """Démonstration d'utilisation du stockage SQLite de la bibliothèque."""
    print("=" * 60)
    print("         GESTION DE LA BIBLIOTHÈQUE (TP13 - SQLite)")
    print("=" * 60)

    with closing(sqlite3.connect(":memory:")) as base:
        catalogue = Catalogue(base)
        catalogue.creer_tables()

        livre1 = catalogue.ajouter_livre("Programmation Python", "M. Boureima")
        livre2 = catalogue.ajouter_livre("SGBDR Oracle & SQL", "A. Moussa")

        print(f"\nAjouté : {livre1}")
        print(f"Ajouté : {livre2}")

        catalogue.emprunter(livre1.identifiant, "UIN-2024-0137", "2026-12-01")
        print("\nLivres actuellement empruntés :")
        for livre, emprunt in catalogue.livres_empruntes():
            print(
                f"  - {livre.titre} par {emprunt.matricule} "
                f"le {emprunt.date_emprunt}"
            )

        catalogue.rendre(livre1.identifiant, "2026-12-05")
        print(
            "\nAprès retour, nombre d'emprunts en cours :",
            len(catalogue.livres_empruntes()),
        )


if __name__ == "__main__":
    main()