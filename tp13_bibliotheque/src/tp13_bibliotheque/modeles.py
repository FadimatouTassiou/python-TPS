"""Classes de données du domaine : Livre et Emprunt."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Livre:
    """Un livre du catalogue."""

    identifiant: int
    titre: str
    auteur: str


@dataclass(frozen=True)
class Emprunt:
    """Un emprunt de livre."""

    id_livre: int
    matricule: str
    date_emprunt: str
    date_retour: str | None = None