"""TP03 — Caisse : plusieurs articles, remise et mode de paiement."""

SEUIL_GRANDE_REMISE = 50_000
SEUIL_PETITE_REMISE = 20_000
TAUX_GRANDE_REMISE = 0.10
TAUX_PETITE_REMISE = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 46

# Partie A : saisie des articles
total = 0
nombre_articles = 0

print("Saisie des articles (validez un nom vide pour terminer)")
while True:
    nom = input("Article : ").strip()
    if not nom:
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Le prix et la quantité doivent être strictement positifs : article ignoré.")
        continue
    montant = prix * quantite
    total += montant
    nombre_articles += 1
    print(f"{nom:<20}{quantite:>5}{prix:>10}{montant:>11}")

if nombre_articles == 0:
    print("Aucun article saisi : pas de ticket.")
else:
    # Partie B : remise (du seuil le plus élevé au plus bas)
    if total >= SEUIL_GRANDE_REMISE:
        taux = TAUX_GRANDE_REMISE
    elif total >= SEUIL_PETITE_REMISE:
        taux = TAUX_PETITE_REMISE
    else:
        taux = 0
    remise = round(total * taux)
    net = total - remise

    # Partie C : mode de paiement
    while True:
        mode = input("Mode de paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Réponse invalide : tapez E, M ou C.")

    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = round(net * TAUX_FRAIS_MOBILE)
        case "C":
            print("Le montant est inscrit au cahier du client.")
    net_a_payer = net + frais

    print("=" * LARGEUR)
    print(f"{'Nombre d’articles':<28}{nombre_articles:>12}")
    print(f"{'Montant brut':<28}{total:>12} FCFA")
    print(f"{'Remise':<28}{remise:>12} FCFA")
    print(f"{'Frais':<28}{frais:>12} FCFA")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<28}{net_a_payer:>12} FCFA")
    print("=" * LARGEUR)