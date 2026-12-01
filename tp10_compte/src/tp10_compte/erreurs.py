"""Exceptions propres au compte de paiement mobile."""


class CompteError(Exception):
    """Erreur de base pour les opérations sur le compte."""


class MontantInvalideError(CompteError):
    """Le montant n'est pas un nombre positif valide."""


class SoldeInsuffisantError(CompteError):
    """Le solde est insuffisant pour réaliser l'opération."""

    def __init__(self, solde: int, montant: int) -> None:
        super().__init__(
            f"Solde insuffisant : {solde} FCFA disponibles, {montant} FCFA requis."
        )
        self.solde = solde
        self.montant = montant

    @property
    def manque(self) -> int:
        """Montant manquant pour réaliser l'opération."""
        return self.montant - self.solde


class PlafondDepasseError(CompteError):
    """Le solde dépasserait le plafond autorisé."""


class NumeroInvalideError(CompteError):
    """Le numéro de téléphone n'est pas valide (doit compter 8 chiffres)."""