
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
