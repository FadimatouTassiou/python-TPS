"""Opérations sur le solde d'un compte ; aucune saisie, aucun affichage."""

from tp08_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)

PLAFOND = 2_000_000
TAUX_FRAIS = 0.01
LONGUEUR_NUMERO = 8


def deposer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un dépôt.

    Lève MontantInvalideError si le montant est négatif ou nul, et
    PlafondDepasseError si le nouveau solde dépasserait le plafond.
    """
    if montant <= 0:
        raise MontantInvalideError(f"Le montant doit être positif : {montant} FCFA.")
    nouveau_solde = solde + montant
    if nouveau_solde > PLAFOND:
        raise PlafondDepasseError(
            f"Le solde ne peut pas dépasser {PLAFOND} FCFA (il serait de {nouveau_solde})."
        )
    return nouveau_solde


def retirer(solde: int, montant: int) -> int:
    """Renvoie le nouveau solde après un retrait, frais de 1 % compris.

    Lève MontantInvalideError si le montant est négatif ou nul, et
    SoldeInsuffisantError si le solde ne couvre pas le montant et les frais.
    """
    if montant <= 0:
        raise MontantInvalideError(f"Le montant doit être positif : {montant} FCFA.")
    necessaire = montant + round(montant * TAUX_FRAIS)
    if necessaire > solde:
        raise SoldeInsuffisantError(
            f"Solde disponible : {solde} FCFA ; montant nécessaire, "
            f"frais compris : {necessaire} FCFA."
        )
    return solde - necessaire


def transferer(solde: int, montant: int, numero: str) -> int:
    """Renvoie le nouveau solde après un transfert vers le numéro indiqué.

    Lève NumeroInvalideError si le numéro n'a pas huit chiffres, puis les mêmes
    exceptions que retirer : MontantInvalideError et SoldeInsuffisantError.
    """
    if len(numero) != LONGUEUR_NUMERO or not (numero.isascii() and numero.isdigit()):
        raise NumeroInvalideError(
            f"Le numéro doit comporter {LONGUEUR_NUMERO} chiffres : « {numero} »."
        )
    return retirer(solde, montant)
