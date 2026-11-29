# TP08 — Compte de paiement mobile
8.
    - Montant en lettres : int() lève ValueError dans saisir_montant, qui la capture elle-même et redemande ; main ne voit rien.
    - Montant négatif : deposer/retirer lève MontantInvalideError, capturée dans main.
    - Retrait supérieur au solde : retirer lève SoldeInsuffisantError, capturée dans main.
    - Numéro de sept chiffres : transferer lève NumeroInvalideError (exception ajoutée), capturée dans main.
    - Ctrl+C : Python lève KeyboardInterrupt dans input, capturée dans main, qui quitte proprement.

9.
     Avec except Exception et une faute de frappe dans un nom de variable, l'utilisateur voit « Opération refusée : name '…' is not defined », comme si c'était sa faute, et le bug est caché. Avant (except CompteError), le programme s'arrêtait avec la trace d'appels qui montrait la ligne fautive. Conclusion : on capture seulement les exceptions précises que l'on sait traiter.