
## Surface d'attaque du pipeline

| Élément | Exposition | Risque identifié |
|---|---|---|
| Dépôt Git (`root/vulnerable-webapp`) | Accessible à tout compte ayant le rôle Developer ou plus | Un Developer peut modifier `.gitlab-ci.yml` et lancer un pipeline arbitraire |
| Variables CI/CD (`DEPLOY_TOKEN`) | Non protégées avant remédiation | Lues par un job sur une branche non protégée (voir section Abus de pipeline) |
| GitLab Runner | Socket Docker de la VM monté dans le conteneur | Un job peut contrôler le démon Docker de l'hôte, donc obtenir des droits root sur la VM |
| Images Docker (`alpine:3.20`, `gitlab-ce`, `gitlab-runner`) | Téléchargées sans vérification de digest | Une image compromise ou vulnérable exécutée dans un job |
| Dépendances Python (`requirements.txt`) | Versions anciennes avant remédiation | Chaîne d'approvisionnement : une bibliothèque vulnérable entre dans l'application |
| Fichiers du dépôt (`app.py`) | Secrets fictifs en clair | Un lecteur du dépôt obtient les identifiants |
test

## Permissions et authentification

Comptes testés :
- `root` : Owner (administrateur du projet)
- `test` : Developer (compte de test)

Authentification Git : GitLab refuse le mot de passe seul pour les opérations Git en HTTP. Un **jeton d'accès personnel** (`glpat-…`) est requis, avec les scopes `read_repository` et `write_repository`.

| Action | Owner (`root`) | Developer (`test`) |
|---|---|---|
| Voir Settings → CI/CD → Variables | Oui | **Refusé** (page inaccessible) |
| Pousser sur `main` (branche protégée) | Oui | **Refusé** (`protected branches`) |
| Pousser sur une branche non protégée (`attaque-lab`) | Oui | Autorisé |
| Lancer un pipeline sur `attaque-lab` | Oui | Autorisé |

**Constat** : la protection de `main` et l'accès restreint aux variables empêchent un Developer de modifier le code de production ou de lire les secrets du projet. En revanche, un Developer peut pousser une branche non protégée et y lancer un pipeline : c'est pour cette raison que la variable `DEPLOY_TOKEN` a été protégée et que la branche `attaque-lab` doit rester un cas isolé dans le lab.

## Remédiation de l'abus de pipeline (vérifiée)

Le même job `abus-pipeline` (branche `attaque-lab`, `.gitlab-ci.yml` inchangé) a été relancé après protection de `DEPLOY_TOKEN` :

- Avant : la ligne du log était `ZmFrZS1kZXBsb3ktdG9rZW4tMTIzNDUK`, décodée en `fake-deploy-token-12345`.
- Après : la ligne du log est `Cg==` (valeur vide).

La seule différence entre les deux tests est la protection de la variable. Le secret n'est plus transmis aux branches non protégées.
test
