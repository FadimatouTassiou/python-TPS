# TP09 — Rapports sur les ventes
8 
    Dans un tableur réglé en français, les colonnes sont bien séparées avec le point-virgule, car c'est le séparateur de liste de ces machines (la virgule y sert de séparateur décimal). Avec la virgule comme séparateur, tout le contenu irait dans une seule colonne.
9.
     Lancé depuis src, le programme affiche « Fichier des ventes introuvable » et se termine avec le code 1 : le chemin donnees/ventes.csv est relatif au dossier courant, donc src/donnees/ventes.csv n'existe pas.
10.
     Non, rapport.txt n'a pas de résultats en double. J'ai choisi le mode "w", qui remplace le contenu à chaque exécution ; le mode "a" aurait ajouté les résultats à la suite.