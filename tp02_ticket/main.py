"""Ticket de caisse d'une vente (un seul article)."""

BOUTIQUE = "Alimentation Al Baraka"
TAUX_REMISE = 0.05
LARGEUR = 36

# Partie A : saisie et nettoyage
client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

# Partie B : calculs
brut = prix * quantite
# round() renvoie un entier de francs et arrondit au plus proche ;
# int() se contenterait de tronquer, et / donnerait un réel.
remise = round(brut * TAUX_REMISE)
net = brut - remise

# Partie C : affichage
print("=" * LARGEUR)
print(BOUTIQUE.upper().center(LARGEUR))
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<20}: {article}")
print(f"{'Prix unitaire':<20}: {prix:>9} FCFA")
print(f"{'Quantité':<20}: {quantite:>9}")
print(f"{'Montant brut':<20}: {brut:>9} FCFA")
print(f"{f'Remise ({TAUX_REMISE * 100:.0f} %)':<20}: {remise:>9} FCFA")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<20}: {net:>9} FCFA")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")