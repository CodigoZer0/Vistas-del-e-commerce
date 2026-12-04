from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import ItemCarrito, ProductoModel

User = get_user_model()


class VentasViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="cliente", password="password123")
        self.producto = ProductoModel.objects.create(
            title="Laptop Gamer",
            price=15000.0,
            description="Equipo de alto rendimiento",
            seller="Tienda EBAC",
            color="Negro",
        )

    def test_lista_productos_renderiza_template_ventas(self):
        response = self.client.get(reverse("ventas:lista"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "ventas/ventas.html")
        self.assertContains(response, "Laptop Gamer")

    def test_flujo_carrito_y_pedido_anonimo(self):
        # Agregar al carrito en sesión
        res_add = self.client.post(
            reverse("ventas:agregar_al_carrito", args=[self.producto.pk]),
            {"cantidad": 2},
            follow=True,
        )
        self.assertEqual(res_add.status_code, 200)
        self.assertContains(res_add, "30000.00")

        # Procesar pedido
        res_order = self.client.post(
            reverse("ventas:procesar_pedido"),
            {
                "nombre": "Ana Pérez",
                "correo": "ana@example.com",
                "direccion": "Av. Reforma 123",
            },
        )
        self.assertEqual(res_order.status_code, 200)
        self.assertContains(res_order, "Pedido procesado con éxito")
        self.assertContains(res_order, "Ana Pérez")
        self.assertEqual(self.client.session.get("carrito"), {})

    def test_flujo_carrito_usuario_autenticado(self):
        self.client.login(username="cliente", password="password123")
        self.client.post(
            reverse("ventas:agregar_al_carrito", args=[self.producto.pk]),
            {"cantidad": 3},
        )
        self.assertEqual(ItemCarrito.objects.filter(usuario=self.user).count(), 1)
        self.assertEqual(ItemCarrito.objects.get(usuario=self.user).cantidad, 3)

        self.client.post(reverse("ventas:eliminar_del_carrito", args=[self.producto.pk]))
        self.assertEqual(ItemCarrito.objects.filter(usuario=self.user).count(), 0)

    def test_detalle_producto(self):
        response = self.client.get(
            reverse("ventas:detalle_producto", args=[self.producto.slug])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Laptop Gamer")
