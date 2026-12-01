"""Saisie sécurisée des montants au clavier."""

from tp10_compte.erreurs import MontantInvalideError


def saisir_montant(message: str) -> int:
    """Demande un montant entier au clavier."""
    texte = input(message).strip()
    try:
        return int(texte)
    except ValueError as erreur:
        raise MontantInvalideError(
            f"« {texte} » n'est pas un nombre entier."
        ) from erreur