Status: ready

# vertical: passar a l'indicador d'entorn d'eps-commons 1.7.0

1. `uv lock --upgrade-package eps-commons` (1.5.0 → 1.7.0).
2. Treure de `vertical/templates/base.html` el favicon, el `<style>` de la navbar i
   el `<script>` del prefix del títol, i l'`include` de `partials/environment_banner.html`
   (esborrar el partial).
3. Treure també el pegat del desbordament de la navbar (bloc `@media (min-width: 992px)`
   del `<style>` del `head`): ja és a commons.
4. Afegir `eps_commons.context_processors.site_settings` als context processors (abans
   de `vertical.context_processors.active_context` si aquest també dona `SITE_TITLE`)
   i treure'n `ENVIRONMENT_LABEL`/`PRODUCTION_URL` del context processor propi.
5. Comprovar la impersonació: la 1.5+ afegeix «Impersonar usuari» al menú d'usuari.
