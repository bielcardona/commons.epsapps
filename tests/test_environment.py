"""Indicador d'entorn de proves (ENVIRONMENT_LABEL) a eps_commons/base.html."""
from django.test import TestCase, override_settings


class IndicadorEntornTests(TestCase):
    def _pagina(self):
        return self.client.get('/base/').content.decode()

    def test_sense_etiqueta_no_hi_ha_indicador(self):
        html = self._pagina()
        self.assertNotIn('environment-banner', html)
        self.assertNotIn('environment-badge', html)
        self.assertNotIn('navbar-entorn-proves', html)
        self.assertIn('navbar-dark bg-primary', html)
        self.assertIn('eps_commons/favicon.ico', html)
        self.assertNotIn('<title>[', html)

    @override_settings(ENVIRONMENT_LABEL='Entorn de proves',
                       PRODUCTION_URL='https://app.example')
    def test_amb_etiqueta_es_mostra_tot(self):
        html = self._pagina()
        self.assertIn('data-testid="environment-banner"', html)
        self.assertIn('data-testid="environment-badge"', html)
        self.assertIn('navbar-entorn-proves', html)
        self.assertNotIn('navbar-dark bg-primary', html)
        self.assertIn('<title>[ENTORN DE PROVES] ', html)
        self.assertNotIn('eps_commons/favicon.ico', html)
        self.assertIn('href="https://app.example"', html)

    @override_settings(ENVIRONMENT_LABEL='Entorn de proves')
    def test_sense_production_url_no_hi_ha_enllac(self):
        html = self._pagina()
        self.assertIn('data-testid="environment-banner"', html)
        self.assertNotIn("L'aplicació real és a", html)

    @override_settings(ENVIRONMENT_LABEL='Entorn de proves')
    def test_prefix_tambe_si_la_pagina_redefineix_el_titol(self):
        from django.template import engines
        from django.test import RequestFactory
        from django.contrib.auth.models import AnonymousUser
        request = RequestFactory().get('/')
        request.user = AnonymousUser()
        request.session = {}
        plantilla = engines['django'].from_string(
            '{% extends "eps_commons/base.html" %}{% block title %}Inici{% endblock %}')
        html = plantilla.render({}, request)
        self.assertIn('<title>[ENTORN DE PROVES] Inici</title>', html)
