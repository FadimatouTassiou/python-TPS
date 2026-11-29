# TP07 : groupes du projet intégrateur

Forme des groupes au hasard et calcule les dates des jalons du projet.

## Lancer

    uv run groupes        # groupes de 3
    uv run groupes 4      # groupes de 4

## Réponses aux questions

**Question 8 : les groupes changent-ils d'une exécution à l'autre ? Quand fixer la graine ?**
Sans `random.seed`, les groupes sont différents à chaque exécution, car la graine
change à chaque fois. Avec `random.seed(...)`, on obtient toujours les mêmes groupes.
On fixe la graine pour mettre au point le programme ou reproduire un résultat (tests,
recherche d'un bug). On ne la fixe surtout pas pour le vrai tirage au sort : le résultat
serait prévisible et le tirage ne serait plus équitable.

**Question 9 : pourquoi `jours_restants` reçoit-elle la date du jour en paramètre ?**
Ainsi la fonction ne dépend que de ses arguments : avec les mêmes dates, elle renvoie
toujours le même résultat, quel que soit le jour où on l'exécute. Elle est donc facile
à vérifier avec un test. C'est `main` qui décide de la date de référence
(`date.today()`).
