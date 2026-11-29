"""TP04 — Caisse réorganisée en fonctions."""

SEUIL_GRANDE_REMISE = 50_000
SEUIL_PETITE_REMISE = 20_000
TAUX_GRANDE_REMISE = 0.10
TAUX_PETITE_REMISE = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 46


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise : 10 % dès 50 000 FCFA, 5 % dès 20 000, sinon 0."""
    if montant >= SEUIL_GRANDE_REMISE:
        return TAUX_GRANDE_REMISE
    if montant >= SEUIL_PETITE_REMISE:
        return TAUX_PETITE_REMISE
    return 0.0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs, arrondie au franc."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais de paiement : 1 % du net en paiement mobile, sinon 0."""
    match mode:
        case "M":
            return round(net * TAUX_FRAIS_MOBILE)
        case _:
            return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande la saisie tant que l'entier tapé n'est pas strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C"."""
    while True:
        mode = input("Mode de paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide : tapez E, M ou C.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"{article:<20}{quantite:>5}{prix_unitaire:>10}{montant:>11}")


def afficher_recapitulatif(
    nombre_articles: int, brut: int, remise: int, frais: int, net_a_payer: int
) -> None:
    """Affiche le bas du ticket."""
    print("=" * LARGEUR)
    print(f"{'Nombre d’articles':<24}{nombre_articles:>22}")
    print(f"{'Montant brut':<24}{formater_montant(brut):>22}")
    print(f"{'Remise':<24}{formater_montant(remise):>22}")
    print(f"{'Frais':<24}{formater_montant(frais):>22}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<24}{formater_montant(net_a_payer):>22}")
    print("=" * LARGEUR)


def main() -> None:
    """Saisit les articles, puis calcule et affiche le ticket."""
    total = 0
    nombre_articles = 0
    print("Saisie des articles (validez un nom vide pour terminer)")
    while True:
        nom = input("Article : ").strip()
        if not nom:
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi : pas de ticket.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    if mode == "C":
        print("Le montant est inscrit au cahier du client.")
    afficher_recapitulatif(nombre_articles, total, remise, frais, net + frais)


if __name__ == "__main__":
    main()