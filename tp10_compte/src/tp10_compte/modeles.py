"""Les classes Operation et Compte du domaine."""

from datetime import datetime

from tp10_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)


class Operation:
    """Une opération bancaire enregistrée dans l'historique."""

    def __init__(
        self, nature: str, montant: int, frais: int, instant: datetime
    ) -> None:
        self.nature = nature
        self.montant = montant
        self.frais = frais
        self.instant = instant

    def __str__(self) -> str:
        return (
            f"[{self.instant:%d/%m/%Y %H:%M}] {self.nature:<14} : "
            f"{self.montant:>8} FCFA (frais : {self.frais:>4} FCFA)"
        )

    def __repr__(self) -> str:
        return (
            f"Operation({self.nature!r}, {self.montant}, "
            f"{self.frais}, {self.instant!r})"
        )


class Compte:
    """Un compte de paiement mobile avec contrôle du solde et historique."""

    PLAFOND = 2_000_000
    TAUX_FRAIS_RETRAIT = 0.01

    def __init__(self, titulaire: str, numero: str) -> None:
        if not self.numero_est_valide(numero):
            raise NumeroInvalideError(
                f"Le numéro « {numero} » est invalide (doit comporter 8 chiffres)."
            )
        self.titulaire = titulaire
        self._numero = numero
        self._solde = 0
        self._historique: list[Operation] = []

    @property
    def numero(self) -> str:
        """Le numéro de compte en lecture seule."""
        return self._numero

    @property
    def solde(self) -> int:
        """Le solde du compte en lecture seule."""
        return self._solde

    @property
    def historique(self) -> list[Operation]:
        """Une copie de l'historique des opérations."""
        return list(self._historique)

    @staticmethod
    def numero_est_valide(numero: str) -> bool:
        """Vérifie qu'un numéro comporte exactement 8 chiffres."""
        return len(numero) == 8 and numero.isdigit()

    def deposer(self, montant: int, instant: datetime | None = None) -> None:
        """Dépose un montant sur le compte."""
        if montant <= 0:
            raise MontantInvalideError(
                "Le montant du dépôt doit être strictement positif."
            )
        if self._solde + montant > self.PLAFOND:
            raise PlafondDepasseError(
                f"Dépôt refusé : le solde dépasserait le plafond de "
                f"{self.PLAFOND} FCFA."
            )
        self._solde += montant
        self._historique.append(
            Operation("Dépôt", montant, 0, instant or datetime.now())
        )

    def retirer(self, montant: int, instant: datetime | None = None) -> None:
        """Retire un montant avec 1 % de frais."""
        if montant <= 0:
            raise MontantInvalideError(
                "Le montant du retrait doit être strictement positif."
            )
        frais = int(montant * self.TAUX_FRAIS_RETRAIT)
        total = montant + frais
        if total > self._solde:
            raise SoldeInsuffisantError(self._solde, total)
        self._solde -= total
        self._historique.append(
            Operation("Retrait", montant, frais, instant or datetime.now())
        )

    def transferer(
        self, destinataire: str, montant: int, instant: datetime | None = None
    ) -> None:
        """Transfère un montant vers un autre numéro."""
        if not self.numero_est_valide(destinataire):
            raise NumeroInvalideError(
                f"Le numéro du destinataire « {destinataire} » est invalide."
            )
        if montant <= 0:
            raise MontantInvalideError(
                "Le montant du transfert doit être strictement positif."
            )
        if montant > self._solde:
            raise SoldeInsuffisantError(self._solde, montant)
        self._solde -= montant
        self._historique.append(
            Operation(
                f"Transfert->{destinataire}", montant, 0, instant or datetime.now()
            )
        )

    def __str__(self) -> str:
        return (
            f"Compte N° {self._numero} ({self.titulaire}) — "
            f"Solde : {self._solde} FCFA"
        )

    def __repr__(self) -> str:
        return f"Compte({self.titulaire!r}, {self._numero!r})"

    def __eq__(self, autre: object) -> bool:
        if not isinstance(autre, Compte):
            return NotImplemented
        return self._numero == autre._numero