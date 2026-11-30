"""Exceptions du compte de paiement mobile."""


class CompteError(Exception):
    """Erreur du compte ; ancêtre de toutes les autres."""


class MontantInvalideError(CompteError):
    """Le montant n'est pas strictement positif."""


class SoldeInsuffisantError(CompteError):
    """Le solde ne couvre pas le montant et les frais."""


class PlafondDepasseError(CompteError):
    """Le nouveau solde dépasserait le plafond du compte."""


class NumeroInvalideError(CompteError):
    """Le numéro du destinataire n'est pas composé de huit chiffres."""
