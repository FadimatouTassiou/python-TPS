# TP10 — Compte de paiement mobile (POO)

## Réponses aux questions du TP

5. 
 Pourquoi la propriété historique renvoie-t-elle une copie ?

    La propriété historique renvoie une copie de la liste (list(self._historique)) afin de préserver l'encapsulation. Si elle renvoyait directement la liste interne, le code extérieur pourrait la vider (compte.historique.clear()) ou y ajouter des opérations sans passer par les méthodes du compte (deposer, retirer, transferer).

9. 
    Différence entre retirer(solde, montant) (TP08) et retirer(self, montant) (TP10)

    Dans le TP08, la fonction recevait le solde et renvoyait le nouveau solde. L'appelant pouvait oublier d'affecter le retour (retirer(solde, 1000) au lieu de solde = retirer(solde, 1000)), ce qui laissait le solde inchangé.

    Dans le TP10, la méthode modifie directement l'état interne de l'objet (self._solde -= total), il est donc impossible pour l'appelant d'oublier la mise à jour.

10. 
    Protection des attributs en Python (compte.solde vs compte._solde)

    Tenter d'écrire compte.solde = 1000000 provoque une erreur AttributeError car la propriété a été définie sans setter.

    En revanche, écrire compte._solde = 1000000 fonctionne : en Python, les attributs privés n'existent pas au sens strict (convention du tiret bas). La convention signale qu'il ne faut pas modifier _solde directement.