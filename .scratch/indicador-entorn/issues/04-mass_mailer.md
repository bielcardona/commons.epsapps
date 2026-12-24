Status: ready

# mass_mailer: passar a l'indicador d'entorn d'eps-commons 1.7.0

1. `uv lock --upgrade-package eps-commons` (1.6.0 → 1.7.0).
2. Treure la còpia local (favicon, CSS, prefix del títol i franja dins `block content`).
   El text propi («els correus no s'envien») passa al genèric (decisió 2026-12-15).
3. Treure el `(proves)` del `SITE_TITLE` de test: ara ho diu `ENVIRONMENT_LABEL`.
