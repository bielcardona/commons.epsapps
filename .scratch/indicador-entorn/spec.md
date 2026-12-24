Status: done — publicat a la 1.7.0 (2026-12-24)

Origen: `tfg.epsapps/.scratch/indicador-entorn-commons/spec.md` (traslladada aquí el 2026-12-15).

# Portar l'indicador d'entorn de proves a `eps_commons`

## Context

El 30/09/2026 un membre de tribunal va fer el tancament de la nota final
d'un TFG a l'entorn de **test** creient que era prod (test i prod eren
visualment idèntics). Arran d'això, al commit `a7c5eea` de l'app TFG (repo `tfg.epsapps`) es va
afegir un indicador visual d'entorn, controlat per settings:

- `ENVIRONMENT_LABEL` (buit a prod; `"Entorn de proves"` a `epsapps_test`)
- `PRODUCTION_URL` (`https://tfg.epsapps.uib.es`)

Quan `ENVIRONMENT_LABEL` té valor: barra de navegació vermella amb
franges, insígnia blanca amb l'etiqueta al costat del nom, franja d'avís
amb enllaç a prod, prefix `[ENTORN DE PROVES]` al títol de la pestanya i
favicon propi. Al mateix commit, `SITE_TITLE = "Aplicació TFG-EPS"` passa
a `tfg.epsapps/tfg_site/configs/base.py` (a prod no estava definit i sortia buit).

La pregunta és si convé moure-ho a `eps_commons`
(`github.com/bielcardona/commons.epsapps`, avui v1.6.0) perquè ho
aprofitin totes les apps que l'usen: **tfg**, **avaluacio**, **vertical**,
**vigila**, **mass_mailer** i **votacions**.

### Estat a 2026-12-15

| App | Indicador |
|---|---|
| tfg | sí (original) |
| vertical | sí, còpia de tfg + JS que posa el prefix al títol (les pàgines redefineixen `block title`) |
| vigila | sí, còpia idèntica a la de vertical (amb el JS) |
| mass_mailer | sí, còpia; franja dins `block content` i text propi («els correus no s'envien») |
| avaluacio | **no**: amb configuració `epsapps_test`, però indistingible de prod |
| votacions | **no**: només `SITE_TITLE = "Eleccions EPS (proves)"` a test |

Les quatre còpies tenen els mateixos settings i gairebé el mateix partial.
Això fa que moure-ho a commons sigui més útil que quan es va plantejar.

**Decisió (2026-12-15):** totes les apps fan servir el mateix text de franja.
mass_mailer també fa servir el genèric, i no cal cap setting per
personalitzar-lo.

## Com es traslladaria

| Peça | A TFG avui | A `eps_commons` |
|---|---|---|
| Settings al context | context processor propi `tfg.context_processors.environment` | ampliar el `site_settings` existent |
| Navbar vermella | override CSS amb `!important` a `base.html` | triar la classe de la navbar directament |
| Franja d'avís | dins `block content` (depèn que totes les pàgines facin `block.super`) | damunt la navbar, com la franja d'impersonació — surt sempre |
| Insígnia | primer element de `navbar_links` (es plega en mòbil) | just al costat de `navbar-brand`, visible també en mòbil |
| Prefix del títol | override de `block title` | **fora** del bloc: `<title>{% if ENVIRONMENT_LABEL %}[…] {% endif %}{% block title %}…{% endblock %}</title>` |
| Favicon | SVG inline | igual |

Implementació de referència (repo `tfg.epsapps`): `tfg/templates/base.html`,
`tfg/templates/tfg/partials/environment_banner.html`,
`tfg/context_processors.py`, `tfg/tests/test_environment_banner.py`.

## Punts a tenir en compte

- **vertical sobreescriu `block title` a cada pàgina** ("Inici — Coordinació
  Vertical", …). Per això el prefix ha d'anar fora del bloc a commons; amb
  l'enfocament actual de TFG no li sortiria.
- **`PRODUCTION_URL` és diferent per a cada app** → cada app la defineix; si
  no hi és, la franja no mostra l'enllaç.
- **Retrocompatible**: si una app no defineix `ENVIRONMENT_LABEL`, no canvia
  res.
- votacions marca test amb `SITE_TITLE = '… (proves)'`, i mass_mailer també (a més de l'indicador) → passaria a
  `ENVIRONMENT_LABEL`.
- **avaluacio no carrega `eps_commons.context_processors.site_settings`.**
  El seu `SITE_TITLE` no ve dels settings: el calcula el context processor
  propi `parcials.context_processors.any_academic_context` a partir de
  `SiteConfiguration` a la BD (`site_name` + curs abreujat; editable des de
  gestió). Si `ENVIRONMENT_LABEL` i `PRODUCTION_URL` es passen a les
  plantilles amb `site_settings`, avaluacio no els rebria. Cal afegir-li
  `site_settings` als context processors, **abans** de
  `any_academic_context`, perquè el seu `SITE_TITLE` continuï guanyant.
  Tampoc no pot marcar test amb el `SITE_TITLE` dels settings.
- ParcialsApp-2526 no usa `eps_commons` → caldria fer-ho a part.

## Passos si es fa

1. Canvi a `eps_commons` i pujar la versió (1.7.0).
2. A cada app: actualitzar el lock i definir `ENVIRONMENT_LABEL` (i
   `PRODUCTION_URL`) als settings de test.
3. A tfg, vertical, vigila i mass_mailer: treure els overrides de
   `base.html` (CSS, favicon, prefix i JS del títol), el partial i les claus
   del context processor propi, i quedar-se només amb els settings. A tfg,
   adaptar el test.
4. A avaluacio i votacions: definir `ENVIRONMENT_LABEL` i `PRODUCTION_URL`.
   A avaluacio, a més, afegir `eps_commons.context_processors.site_settings`
   abans de `parcials.context_processors.any_academic_context`.

Estimació: ~1 h a commons + provar-ho a cada app.

## Comments

- 2026-12-24: a la 1.7.1 l'estètica torna a ser la del TFG. Sense insígnia a la
  navbar (el TFG la va treure el 2026-11-02, commit `e430246`) i amb la franja dins
  el contenidor de la pàgina, arrodonida i amb vora, però a `base.html` de commons
  i fora de `block content`, de manera que surt sempre.
