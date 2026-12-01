"""Point d'entrée du TP11 : simulation des commandes du restaurant."""

from tp11_restaurant.erreurs import RestaurantError
from tp11_restaurant.modeles import (
    Boursier,
    Categorie,
    Commande,
    EtudiantRestaurant,
    Plat,
    Visiteur,
)


def main() -> None:
    """Crée la carte du jour et passe la même commande à différents clients."""
    carte = [
        Plat("Salade composée", Categorie.ENTREE, 500),
        Plat("Riz au gras & Poulet", Categorie.PLAT, 1500),
        Plat("Pâte d'igname", Categorie.PLAT, 1200),
        Plat("Yaourt maison", Categorie.DESSERT, 400),
        Plat("Jus de Bissap", Categorie.BOISSON, 300),
    ]

    print("=" * 60)
    print("      CAISSE DU RESTAURANT UNIVERSITAIRE (TP11)")
    print("=" * 60)

    clients = [
        Visiteur("M. Ousmane"),
        EtudiantRestaurant("Adam Moussa Salima"),
        Boursier("Kader Seyni"),
    ]

    for client in clients:
        print(f"\nCommande pour : {client.decrire()}")
        print("-" * 60)
        commande = Commande(client)

        try:
            commande.ajouter(carte[0])  # Salade
            commande.ajouter(carte[1])  # Riz au gras
            commande.ajouter(carte[3])  # Yaourt
            commande.ajouter(carte[4])  # Jus de Bissap

            for plat in commande.plats:
                prix_public = plat.prix
                prix_facture = client.calculer_prix(prix_public)
                print(
                    f"  - {plat.nom:<25} ({plat.categorie:<7}) : "
                    f"{prix_facture:>5} FCFA (tarif public : {prix_public:>5} FCFA)"
                )

            print("-" * 60)
            print(f"Total à payer : {commande.calculer_total():>5} FCFA")

        except RestaurantError as erreur:
            print(f"Erreur de commande : {erreur}")


if __name__ == "__main__":
    main()
