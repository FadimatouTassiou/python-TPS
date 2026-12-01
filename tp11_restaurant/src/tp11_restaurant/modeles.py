"""Classes du domaine : Categorie, Plat, Client et Commande."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import StrEnum

from tp11_restaurant.erreurs import CategorieDoubleError, PrixInvalideError


class Categorie(StrEnum):
    """Les catégories de plats proposées au restaurant."""

    ENTREE = "entrée"
    PLAT = "plat"
    DESSERT = "dessert"
    BOISSON = "boisson"


@dataclass(frozen=True)
class Plat:
    """Un plat proposé au menu."""

    nom: str
    categorie: Categorie
    prix: int

    def __post_init__(self) -> None:
        if self.prix <= 0:
            raise PrixInvalideError(
                f"Prix invalide pour {self.nom} : {self.prix} FCFA."
            )


class Client(ABC):
    """Classe abstraite représentant un usager du restaurant."""

    def __init__(self, nom: str) -> None:
        self.nom = nom

    @abstractmethod
    def calculer_prix(self, prix_public: int) -> int:
        """Renvoie le prix facturé à cet usager d'après le prix public."""

    def decrire(self) -> str:
        """Renvoie le nom et le statut de l'usager."""
        return f"{self.nom} ({type(self).__name__})"


class Visiteur(Client):
    """Un usager externe paie 100 % du prix public."""

    def calculer_prix(self, prix_public: int) -> int:
        return prix_public


class EtudiantRestaurant(Client):
    """Un étudiant bénéficie de 40 % de réduction (paie 60 % du prix public)."""

    def calculer_prix(self, prix_public: int) -> int:
        return int(prix_public * 0.60)


class Boursier(EtudiantRestaurant):
    """Un étudiant boursier paie la moitié du tarif étudiant."""

    def calculer_prix(self, prix_public: int) -> int:
        return super().calculer_prix(prix_public) // 2


class Commande:
    """La commande d'un client au restaurant universitaire."""

    def __init__(self, client: Client) -> None:
        self.client = client
        self._plats: list[Plat] = []

    @property
    def plats(self) -> list[Plat]:
        """La liste des plats commandés."""
        return list(self._plats)

    def ajouter(self, plat: Plat) -> None:
        """Ajoute un plat à la commande.

        Lève CategorieDoubleError si la commande contient déjà un plat principal.
        """
        if plat.categorie is Categorie.PLAT and any(
            p.categorie is Categorie.PLAT for p in self._plats
        ):
            raise CategorieDoubleError(
                "Une commande ne peut pas contenir deux plats principaux."
            )
        self._plats.append(plat)

    def calculer_total(self) -> int:
        """Calcule le total de la commande en appliquant le tarif du client."""
        return sum(self.client.calculer_prix(plat.prix) for plat in self._plats)

    def compter_par_categorie(self) -> dict[Categorie, int]:
        """Renvoie le nombre de plats par catégorie."""
        comptes = {cat: 0 for cat in Categorie}
        for plat in self._plats:
            comptes[plat.categorie] += 1
        return comptes

    def __len__(self) -> int:
        return len(self._plats)
