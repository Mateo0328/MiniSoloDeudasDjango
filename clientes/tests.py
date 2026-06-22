from django.test import Client, SimpleTestCase
from django.urls import resolve, reverse

from . import views


class ProyectoViewsTests(SimpleTestCase):
    def setUp(self):
        self.client = Client()

    def test_raiz_redirige_al_login(self):
        response = self.client.get('/')
        self.assertRedirects(response, '/clientes/login/', fetch_redirect_response=False)

    def test_logout_rechaza_get(self):
        response = self.client.get('/clientes/logout/')
        self.assertEqual(response.status_code, 405)


class ClientesUrlsTests(SimpleTestCase):
    def test_lista_prestamos_url_resuelve_correctamente(self):
        self.assertEqual(reverse('lista_prestamos'), '/clientes/prestamos/')
        self.assertIs(resolve('/clientes/prestamos/').func, views.lista_prestamos)

    def test_lista_clientes_url_resuelve_correctamente(self):
        self.assertEqual(reverse('lista_clientes'), '/clientes/')
        self.assertIs(resolve('/clientes/').func, views.lista_clientes)

    def test_crear_cliente_url_resuelve_correctamente(self):
        self.assertEqual(reverse('crear_cliente'), '/clientes/nuevo/')
        self.assertIs(resolve('/clientes/nuevo/').func, views.crear_cliente)

    def test_editar_cliente_url_resuelve_correctamente(self):
        self.assertEqual(reverse('editar_cliente', args=[1]), '/clientes/editar/1/')
        self.assertIs(resolve('/clientes/editar/1/').func, views.editar_cliente)

    def test_eliminar_cliente_url_resuelve_correctamente(self):
        self.assertEqual(reverse('eliminar_cliente', args=[1]), '/clientes/eliminar/1/')
        self.assertIs(resolve('/clientes/eliminar/1/').func, views.eliminar_cliente)

    def test_crear_prestamo_url_resuelve_correctamente(self):
        self.assertEqual(reverse('crear_prestamo'), '/clientes/prestamos/nuevo/')
        self.assertIs(resolve('/clientes/prestamos/nuevo/').func, views.crear_prestamo)

    def test_eliminar_prestamo_url_resuelve_correctamente(self):
        self.assertEqual(
            reverse('eliminar_prestamo', args=[1]),
            '/clientes/prestamos/eliminar/1/'
        )
        self.assertIs(
            resolve('/clientes/prestamos/eliminar/1/').func,
            views.eliminar_prestamo
        )

    def test_login_y_logout_urls_resuelven_correctamente(self):
        self.assertEqual(reverse('login'), '/clientes/login/')
        self.assertEqual(reverse('logout'), '/clientes/logout/')
        self.assertIs(resolve('/clientes/login/').func, views.login_view)
        self.assertIs(resolve('/clientes/logout/').func, views.logout_view)
