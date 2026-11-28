5.
    ValueError: invalid literal for int() with base 10: '850,5'. int() n'accepte qu'un entier écrit en chiffres : ni virgule, ni point décimal (même "850.5" échoue)

6.
    Le programme ne s'arrête pas à la ligne brut = prix * quantite : 850 * "6" est légal, c'est une répétition de chaîne (le texte "6" répété 850 fois). Il s'arrête à la ligne suivante, remise = round(brut * TAUX_REMISE), avec TypeError: can't multiply sequence by non-int of type 'float'

7.
    Remplace {brut:>9} par {brut:>9_} et ajoute .replace("_", " ") à la fin du print (ex. : print(f"{brut:>9_} FCFA".replace("_", " ")))
    