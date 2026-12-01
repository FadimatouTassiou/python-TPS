# TP11 — Caisse du restaurant universitaire (POO & Héritage)

## Réponses aux questions du TP

1.   
    Justification de l'héritage pour Boursier

    Oui, la relation « est un » est respectée : un étudiant boursier **est un** étudiant du restaurant universitaire.

    On y gagne la réutilisation des attributs (nom) et du calcul de tarif de la classe mère (super().calculer_prix(prix_public)), tout en appliquant la réduction spécifique aux boursiers (moitié du tarif étudiant).

 2. 
    Nature des relations (composition ou héritage)

    - Entre Commande et Client : composition (une commande *a un* client).
    - Entre Commande et Plat : composition (une commande *contient une liste de* plats).

3. 
    Instanciation de la classe abstraite Client

    - Instancier directement Client("Nom") provoque une TypeError : la classe abstraite ne peut pas être instanciée tant que calculer_prix n'est pas implémentée.
    - Supprimer calculer_prix d'une classe fille concrète comme Visiteur la rend abstraite aussi, avec la même TypeError à l'instanciation.