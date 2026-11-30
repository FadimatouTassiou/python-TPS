"""Compte de paiement mobile : menu principal."""

from tp08_compte.erreurs import CompteError
from tp08_compte.operations import deposer, retirer, transferer
from tp08_compte.saisie import saisir_montant

SOLDE_INITIAL = 50_000


def afficher_historique(historique: list[str]) -> None:
    """Affiche la liste des opérations réussies."""
    print()
    print("Historique des opérations")
    if not historique:
        print("  Aucune opération.")
    for operation in historique:
        print(f"  {operation}")


def main() -> None:
    """Affiche le menu et exécute les choix, sans jamais s'arrêter sur une erreur."""
    solde = SOLDE_INITIAL
    historique: list[str] = []

    while True:
        print()
        print("1. Consulter le solde")
        print("2. Déposer")
        print("3. Retirer")
        print("4. Transférer")
        print("0. Quitter")
        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    print(f"Solde : {solde} FCFA")
                case "2":
                    montant = saisir_montant("Montant à déposer : ")
                    solde = deposer(solde, montant)
                    historique.append(f"Dépôt de {montant} FCFA, solde {solde}")
                    print(f"Dépôt effectué. Nouveau solde : {solde} FCFA")
                case "3":
                    montant = saisir_montant("Montant à retirer : ")
                    solde = retirer(solde, montant)
                    historique.append(f"Retrait de {montant} FCFA, solde {solde}")
                    print(f"Retrait effectué. Nouveau solde : {solde} FCFA")
                case "4":
                    numero = input("Numéro du destinataire : ").strip()
                    montant = saisir_montant("Montant à transférer : ")
                    solde = transferer(solde, montant, numero)
                    historique.append(
                        f"Transfert de {montant} FCFA vers {numero}, solde {solde}"
                    )
                    print(f"Transfert effectué. Nouveau solde : {solde} FCFA")
                case "0":
                    print("Fin du programme. Jazakoumoullahou Khayran !")
                    break
                case _:
                    print("Choix invalide : tapez un chiffre de 0 à 4.")
        except CompteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print()
            print("Programme interrompu au clavier.")
            break

    afficher_historique(historique)


if __name__ == "__main__":
    main()
