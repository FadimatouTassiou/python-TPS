"""Exceptions personnalisées de la bibliothèque."""


class BibliothequeError(Exception):
    """Erreur de base de la bibliothèque."""


class LivreInconnuError(BibliothequeError):
    """Le livre demandé n'existe pas dans le catalogue."""


class LivreDejaEmprunteError(BibliothequeError):
    """Le livre est déjà en cours d'emprunt."""