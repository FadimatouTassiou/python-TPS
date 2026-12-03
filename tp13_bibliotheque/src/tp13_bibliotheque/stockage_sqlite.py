"""Couche de stockage SQLite pour le catalogue de la bibliothèque."""

import sqlite3

from .erreurs import LivreDejaEmprunteError, LivreInconnuError
from .modeles import Emprunt, Livre

class Catalogue:
    """Gestion du catalogue et des emprunts dans une base SQLite."""

    def __init__(self, connexion: sqlite3.Connection) -> None:
        self.connexion = connexion
        self.connexion.execute("PRAGMA foreign_keys = ON")

    def creer_tables(self) -> None:
        """Crée les tables livre et emprunt si elles n'existent pas."""
        with self.connexion:
            self.connexion.execute(
                """
                CREATE TABLE IF NOT EXISTS livre (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titre TEXT NOT NULL,
                    auteur TEXT NOT NULL
                )
                """
            )
            self.connexion.execute(
                """
                CREATE TABLE IF NOT EXISTS emprunt (
                    id_livre INTEGER NOT NULL REFERENCES livre(id),
                    matricule TEXT NOT NULL,
                    date_emprunt TEXT NOT NULL,
                    date_retour TEXT,
                    PRIMARY KEY (id_livre, date_emprunt)
                )
                """
            )

    def ajouter_livre(self, titre: str, auteur: str) -> Livre:
        """Insère un livre et renvoie l'objet Livre créé."""
        with self.connexion:
            curseur = self.connexion.execute(
                "INSERT INTO livre (titre, auteur) VALUES (?, ?)", (titre, auteur)
            )
            identifiant = curseur.lastrowid
            assert identifiant is not None
            return Livre(identifiant, titre, auteur)

    def chercher_livres(self, texte: str) -> list[Livre]:
        """Renvoie les livres dont le titre ou l'auteur contient le texte."""
        lignes = self.connexion.execute(
            "SELECT id, titre, auteur FROM livre "
            "WHERE titre LIKE ? OR auteur LIKE ? ORDER BY titre",
            (f"%{texte}%", f"%{texte}%"),
        ).fetchall()
        return [Livre(id_, titre, auteur) for id_, titre, auteur in lignes]

    def emprunter(self, id_livre: int, matricule: str, jour: str) -> None:
        """Enregistre un nouvel emprunt si le livre n'est pas déjà emprunté."""
        livre = self.connexion.execute(
            "SELECT id FROM livre WHERE id = ?", (id_livre,)
        ).fetchone()
        if livre is None:
            raise LivreInconnuError(f"Le livre ID {id_livre} n'existe pas.")

        en_cours = self.connexion.execute(
            "SELECT id_livre FROM emprunt WHERE id_livre = ? AND date_retour IS NULL",
            (id_livre,),
        ).fetchone()
        if en_cours is not None:
            raise LivreDejaEmprunteError(f"Le livre ID {id_livre} est déjà emprunté.")

        with self.connexion:
            self.connexion.execute(
                "INSERT INTO emprunt (id_livre, matricule, date_emprunt) "
                "VALUES (?, ?, ?)",
                (id_livre, matricule, jour),
            )

    def rendre(self, id_livre: int, jour: str) -> None:
        """Enregistre la date de retour d'un emprunt en cours."""
        with self.connexion:
            curseur = self.connexion.execute(
                "UPDATE emprunt SET date_retour = ? "
                "WHERE id_livre = ? AND date_retour IS NULL",
                (jour, id_livre),
            )
            if curseur.rowcount == 0:
                raise LivreInconnuError(
                    f"Aucun emprunt en cours pour le livre ID {id_livre}."
                )

    def livres_empruntes(self) -> list[tuple[Livre, Emprunt]]:
        """Renvoie les livres actuellement empruntés avec leur emprunt."""
        requete = """
            SELECT l.id, l.titre, l.auteur,
                   e.id_livre, e.matricule, e.date_emprunt, e.date_retour
            FROM livre l
            JOIN emprunt e ON l.id = e.id_livre
            WHERE e.date_retour IS NULL
            ORDER BY l.titre
        """
        resultat = []
        for id_, titre, auteur, id_l, mat, d_emp, d_ret in self.connexion.execute(
            requete
        ):
            livre = Livre(id_, titre, auteur)
            emprunt = Emprunt(id_l, mat, d_emp, d_ret)
            resultat.append((livre, emprunt))
        return resultat