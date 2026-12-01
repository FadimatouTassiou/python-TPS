# TP12 — Caisse de la boutique et tests unitaires

## Réponses aux questions et explications des 3 fautes trouvées

### Faute 1 : seuil de 50 000 FCFA exclu dans calculer_taux_remise

- Test qui échouait : test_remise_seuil_exact_50000
- Valeur attendue : 0.10
- Valeur obtenue : 0.05
- Correction : if montant > SEUIL_GRANDE_REMISE: remplacé par if montant >= SEUIL_GRANDE_REMISE:.

### Faute 2 : quantité écrasée dans Panier.ajouter

- Test qui échouait : test_ajouter_article_existant_cumule_la_quantite
- Valeur attendue : 5
- Valeur obtenue : 3
- Correction : si l'article est déjà présent (if nom in self._lignes:), on additionne la nouvelle quantité à l'ancienne (anc_qte + quantite).

### Faute 3 : contrôle de quantité manquant dans Panier.retirer

- Test qui échouait : test_retirer_quantite_excessive_leve_quantite_invalide
- Correction : ajout de if quantite <= 0 or quantite > qte_presente: pour lever QuantiteInvalideError quand la quantité demandée dépasse la quantité présente.