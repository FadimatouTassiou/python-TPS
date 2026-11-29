# TP03 — Caisse


7.
    while True: avec break. On ne sait pas d'avance combien d'articles seront saisis ; on boucle jusqu'à ce qu'un événement arrive (nom vide)
8.
    Sans correction, le programme demande quand même un mode de paiement et affiche un récapitulatif à 0 article, 0 FCFA : absurde. Correction : le test if nombre_articles == 0: ci-dessus affiche « Aucun article saisi » et saute tout le reste