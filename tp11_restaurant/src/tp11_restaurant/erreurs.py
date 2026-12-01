"""Exceptions propres à la caisse du restaurant universitaire."""


class RestaurantError(Exception):
    """Erreur de base de la caisse du restaurant."""


class PrixInvalideError(RestaurantError):
    """Le prix d'un plat est négatif ou nul."""


class CategorieDoubleError(RestaurantError):
    """Une commande ne peut pas contenir plus d'un plat principal."""
