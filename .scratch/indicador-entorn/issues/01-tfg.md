Status: ready

# tfg: passar a l'indicador d'entorn d'eps-commons 1.7.0

1. `uv lock --upgrade-package eps-commons` (1.6.0 → 1.7.0).
2. Treure de `tfg/templates/base.html`: el favicon, el `<style>` de la navbar
   dins `{% if ENVIRONMENT_LABEL %}`, el prefix dins `{% block title %}` (si no,
   el títol surt amb el prefix repetit) i l'`include` de
   `tfg/partials/environment_banner.html`. Esborrar el partial.
3. Treure `ENVIRONMENT_LABEL`/`PRODUCTION_URL` de `tfg/context_processors.py`
   (ja els dona `eps_commons.context_processors.site_settings`, que tfg carrega).
4. Adaptar `tfg/tests/test_environment_banner.py` (ara la franja la posa commons; comprovar que no surt repetida).
5. Mantenir els settings a `tfg_site/configs/`.
