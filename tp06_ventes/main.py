"""TP06 — Ventes de la semaine d'une boutique."""

Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix_unitaire)

SEUIL_GROSSE_VENTE = 3_000
LARGEUR = 40


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def montant_vente(vente: Vente) -> int:
    """Renvoie le montant d'une vente : quantité multipliée par prix unitaire."""
    return vente[3] * vente[4]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for vente in ventes:
        article = vente[2]
        totaux[article] = totaux.get(article, 0) + montant_vente(vente)
    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    totaux: dict[str, int] = {}
    for vente in ventes:
        client = vente[1]
        totaux[client] = totaux.get(client, 0) + montant_vente(vente)
    return totaux


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon de ses articles."""
    achats: dict[str, set[str]] = {}
    for vente in ventes:
        achats.setdefault(vente[1], set()).add(vente[2])
    return {client: sorted(articles) for client, articles in achats.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {vente[1] for vente in ventes if vente[0] == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)
    return fideles


def grosses_ventes(ventes: list[Vente]) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse le seuil."""
    return [vente for vente in ventes if montant_vente(vente) > SEUIL_GROSSE_VENTE]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {vente[2] for vente in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le prix unitaire de chaque article."""
    return {vente[2]: vente[4] for vente in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    totaux = chiffre_par_client(ventes)
    meilleur = ""
    record = -1
    for client, total in totaux.items():
        if total > record:
            meilleur = client
            record = total
    return meilleur


def montant_du_total(element: tuple[str, int]) -> int:
    """Renvoie le montant d'un couple (nom, montant), pour trier."""
    return element[1]


def main() -> None:
    """Affiche le bilan de la semaine."""
    ventes = creer_ventes()

    print("=" * LARGEUR)
    print("Chiffre d'affaires par article")
    print("-" * LARGEUR)
    classement = sorted(chiffre_par_article(ventes).items(), key=montant_du_total, reverse=True)
    for article, total in classement:
        print(f"{article:<20}{total:>12} FCFA")

    client = meilleur_client(ventes)
    depense = chiffre_par_client(ventes)[client]
    print("=" * LARGEUR)
    print(f"Meilleur client : {client} ({depense} FCFA)")

    print("=" * LARGEUR)
    print("Articles achetés par client")
    print("-" * LARGEUR)
    for nom, articles in articles_par_client(ventes).items():
        print(f"{nom:<12}{', '.join(articles)}")

    print("=" * LARGEUR)
    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print("Venus lundi, mardi et mercredi :", ", ".join(sorted(fideles)) or "aucun")
    print("=" * LARGEUR)


if __name__ == "__main__":
    main()