"""Point d'entrée du TP10 : menu d'interaction avec le compte."""

from tp10_compte.erreurs import CompteError
from tp10_compte.modeles import Compte
from tp10_compte.saisie import saisir_montant


def main() -> None:
    """Exécute le menu principal du compte de paiement mobile."""
    compte = Compte("Fatou", "90123456")
    print("=" * 55)
    print("        COMPTE DE PAIEMENT MOBILE (TP10)")
    print("=" * 55)
    print(compte)

    while True:
        print()
        print("1. Consulter le solde et l'historique")
        print("2. Déposer")
        print("3. Retirer")
        print("4. Transférer")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()
            match choix:
                case "1":
                    print(f"\n{compte}")
                    print("Historique des opérations :")
                    if not compte.historique:
                        print("  Aucune opération effectuée.")
                    else:
                        for op in compte.historique:
                            print(f"  {op}")
                case "2":
                    montant = saisir_montant("Montant du dépôt (FCFA) : ")
                    compte.deposer(montant)
                    print(f"Dépôt réussi. Solde : {compte.solde} FCFA.")
                case "3":
                    montant = saisir_montant("Montant du retrait (FCFA) : ")
                    compte.retirer(montant)
                    print(f"Retrait réussi. Solde : {compte.solde} FCFA.")
                case "4":
                    destinataire = input(
                        "Numéro du destinataire (8 chiffres) : "
                    ).strip()
                    montant = saisir_montant("Montant du transfert (FCFA) : ")
                    compte.transferer(destinataire, montant)
                    print(f"Transfert réussi. Solde : {compte.solde} FCFA.")
                case "0":
                    print("\nFin du programme.")
                    print("Historique final des opérations :")
                    for op in compte.historique:
                        print(f"  {op}")
                    break
                case _:
                    print("Choix invalide.")
        except CompteError as erreur:
            print(f"Opération refusée : {erreur}")
        except KeyboardInterrupt:
            print("\nProgramme interrompu.")
            break


if __name__ == "__main__":
    main()