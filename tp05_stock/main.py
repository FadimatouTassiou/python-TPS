"""TP05 — Suivi du stock d'une boutique (liste de tuples)."""

Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)


def creer_stock_initial() -> list[Article]:
    """Renvoie un stock de départ de six articles, dont deux presque épuisés."""
    return [
        ("Sucre 1 kg", 850, 40),
        ("Riz 5 kg", 3200, 12),
        ("Huile 1 L", 1500, 3),
        ("Lait en poudre", 2500, 8),
        ("Mil 5 kg", 2000, 2),
        ("Savon", 300, 60),
    ]


def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'un article : prix unitaire multiplié par quantité."""
    return article[1] * article[2]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print(f"{'N°':>3}  {'Article':<18}{'Prix':>8}{'Qté':>6}{'Valeur':>10}")
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:>3}  {nom:<18}{prix:>8}{quantite:>6}{prix * quantite:>10}")


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += valeur_article(article)
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    a_commander = []
    for nom, _prix, quantite in stock:
        if quantite < seuil:
            a_commander.append(nom)
    return a_commander


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une NOUVELLE liste triée de la plus grande valeur à la plus petite."""
    return sorted(stock, key=valeur_article, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (casse ignorée), ou None."""
    for position, article in enumerate(stock):
        if article[0].lower() == nom.lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si le nom existe déjà. Modifie le stock."""
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article ; renvoie False si impossible.

    Modifie la liste reçue : l'élément vendu est remplacé par un nouveau tuple.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_stock, prix, disponible = stock[position]
    if quantite <= 0 or quantite > disponible:
        return False
    stock[position] = (nom_stock, prix, disponible - quantite)
    return True


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()
    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
                print(f"Valeur totale : {valeur_totale(stock)} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                seuil = int(input("Seuil : "))
                print("À commander :", ", ".join(articles_a_commander(stock, seuil)) or "aucun")
            case "4":
                nom = input("Article : ").strip()
                quantite = int(input("Quantité vendue : "))
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom : ").strip()
                prix = int(input("Prix unitaire : "))
                quantite = int(input("Quantité : "))
                if chercher(stock, nom) is None:
                    ajouter_article(stock, (nom, prix, quantite))
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà.")
            case "0":
                print("Fin du programme.")
                break
            case _:
                print("Choix invalide.")


if __name__ == "__main__":
    main()