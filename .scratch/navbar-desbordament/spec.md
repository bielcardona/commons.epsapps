Status: done — publicat a la 1.7.0 (2026-12-24)

Origen: detectat a `vertical.epsapps` (2026-12-15), on s'ha aplicat un pegat local a `vertical/templates/base.html`.

# La barra de navegació desborda i amaga el menú d'usuari

## Problema

A `eps_commons/templates/eps_commons/base.html` la navbar és
`navbar-expand-lg`. A partir de 992 px tots els elements queden en una sola
línia i no es poden partir. Si el contingut no hi cap, la barra no creix:
el final surt per la vora dreta. Allà hi ha el `<ul class="navbar-nav">`
amb el menú d'usuari (nom, canvi de rol, impersonació, **Sortir**), així que
l'usuari no hi pot arribar.

Hi passa entre 992 px i ~1300 px quan l'app omple `navbar_links` i
`navbar_center` amb força coses. A vertical: Guia, RAs, Assignatures,
Gestió i Sobre, més grau, curs i la insígnia de fase.

## Canvi proposat

A `base.html` de commons, permetre que el contingut del `navbar-collapse`
passi a la línia següent quan no hi cap. El menú d'usuari ha de quedar
alineat a la dreta:

```css
@media (min-width: 992px) {
  .navbar-expand-lg .navbar-collapse { flex-wrap: wrap; row-gap: .25rem; min-width: 0; }
  .navbar-expand-lg .navbar-collapse > .navbar-nav:last-child { margin-left: auto; }
}
```

O bé, sense CSS propi, amb classes al marcatge:

- `<div class="collapse navbar-collapse flex-wrap" id="navbarMain" style="min-width:0">`
- el `<ul class="navbar-nav">` de l'usuari → `<ul class="navbar-nav ms-auto">`

`min-width: 0` cal perquè el collapse és un element flex dins el
`container-fluid`: sense això no s'encongeix per sota del seu contingut i
no arriba a partir la línia.

### Alternatives descartades

- **Passar a `navbar-expand-xl`**: retarda el problema fins a 1200 px, però
  no el resol si una app hi posa més coses. A més, entre 992 i 1200 px
  plega el menú en pantalles on sí que hi cabria.
- **`overflow-x: auto`**: la barra es podria desplaçar, però els dropdowns
  quedarien retallats.

## Punts a tenir en compte

- **Retrocompatible**: si la barra hi cap, no canvia res.
- Per sota de 992 px el collapse ja és un bloc vertical i el canvi no hi té efecte.
- Totes les apps sobreescriuen blocs de la navbar a `base.html` (tfg,
  avaluacio, vigila, mass_mailer, votacions, vertical). Cal comprovar a cadascuna
  que la segona línia es veu bé, sobretot els `navbar_center` amb `d-flex`.
- El `.navbar-nav` de l'usuari ha de continuar sent l'últim fill del
  collapse perquè el selector `:last-child` funcioni (amb l'opció
  de classes, `ms-auto`, no cal).

## Passos

1. Canvi a `eps_commons/templates/eps_commons/base.html` i pujar la versió.
2. Provar-ho a mà amb amplades de 992–1300 px i el menú d'usuari obert.
3. A vertical: actualitzar el lock i treure el pegat local de
   `vertical/templates/base.html` (bloc `@media (min-width: 992px)` del
   `<style>` del `head`).
4. A la resta d'apps: actualitzar el lock quan toqui.

Estimació: ~15 min a commons + revisar-ho a cada app.
