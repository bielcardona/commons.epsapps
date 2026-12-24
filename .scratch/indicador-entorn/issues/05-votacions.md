Status: ready

# votacions: activar l'indicador d'entorn d'eps-commons 1.7.0

1. `uv lock --upgrade-package eps-commons` (1.4.0 → 1.7.0).
2. Definir `PRODUCTION_URL` a la config base i `ENVIRONMENT_LABEL = 'Entorn de proves'`
   a la de test; treure el `(proves)` de `SITE_TITLE`.
3. La 1.5+ afegeix «Impersonar usuari» al menú d'usuari: treure l'enllaç propi de
   `votacions/templates/base.html:7` perquè no surti repetit.
