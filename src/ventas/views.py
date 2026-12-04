from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.html import escape
from django.views.generic import DetailView, RedirectView

from .mixins import TemplateTitleMixin
from .models import ItemCarrito, ProductoModel


def _obtener_items_carrito(request):
    """Devuelve la lista de productos en el carrito y el total acumulado."""
    items_carrito = []
    total = 0.0

    if request.user.is_authenticated:
        items_db = ItemCarrito.objects.filter(usuario=request.user).select_related("producto")
        for item in items_db:
            subtotal = item.subtotal()
            items_carrito.append(
                {
                    "producto": item.producto,
                    "cantidad": item.cantidad,
                    "subtotal": subtotal,
                }
            )
            total += subtotal
    else:
        carrito_sesion = request.session.get("carrito", {})
        ids_productos = [int(pid) for pid in carrito_sesion.keys()]
        productos = ProductoModel.objects.filter(pk__in=ids_productos)
        for producto in productos:
            cantidad = int(carrito_sesion.get(str(producto.pk), 0))
            if cantidad > 0:
                subtotal = producto.price * cantidad
                items_carrito.append(
                    {
                        "producto": producto,
                        "cantidad": cantidad,
                        "subtotal": subtotal,
                    }
                )
                total += subtotal

    return items_carrito, total


def _vaciar_carrito(request):
    """Elimina todos los productos del carrito actual."""
    if request.user.is_authenticated:
        ItemCarrito.objects.filter(usuario=request.user).delete()
    else:
        request.session["carrito"] = {}
        request.session.modified = True


def ventas_view(request):
    """Vista principal de ventas: lista de productos, carrito de compras y formulario de pedido."""
    query = request.GET.get("q", "").strip()
    productos = ProductoModel.objects.all()

    if query:
        productos = productos.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(seller__icontains=query)
            | Q(color__icontains=query)
        )

    carrito_items, total_carrito = _obtener_items_carrito(request)

    context = {
        "title": "Gestión de Ventas",
        "productos": productos,
        "query": query,
        "carrito_items": carrito_items,
        "total_carrito": total_carrito,
    }
    return render(request, "ventas/ventas.html", context)


def agregar_al_carrito(request, producto_id):
    """Agrega un producto al carrito (en BD si inició sesión, o en sesión si es visitante)."""
    if request.method != "POST":
        return redirect("ventas:lista")

    producto = get_object_or_404(ProductoModel, pk=producto_id)
    try:
        cantidad = int(request.POST.get("cantidad", 1))
        if cantidad < 1:
            cantidad = 1
    except (TypeError, ValueError):
        cantidad = 1

    if request.user.is_authenticated:
        item, creado = ItemCarrito.objects.get_or_create(
            usuario=request.user,
            producto=producto,
            defaults={"cantidad": cantidad},
        )
        if not creado:
            item.cantidad += cantidad
            item.save()
    else:
        carrito = request.session.get("carrito", {})
        clave = str(producto.pk)
        carrito[clave] = int(carrito.get(clave, 0)) + cantidad
        request.session["carrito"] = carrito
        request.session.modified = True

    messages.success(request, f"Se agregó '{producto.title}' (x{cantidad}) al carrito.")
    return redirect("ventas:lista")


def eliminar_del_carrito(request, producto_id):
    """Elimina un producto específico del carrito."""
    if request.method != "POST":
        return redirect("ventas:lista")

    if request.user.is_authenticated:
        ItemCarrito.objects.filter(usuario=request.user, producto_id=producto_id).delete()
    else:
        carrito = request.session.get("carrito", {})
        carrito.pop(str(producto_id), None)
        request.session["carrito"] = carrito
        request.session.modified = True

    messages.info(request, "Producto eliminado del carrito.")
    return redirect("ventas:lista")


def vaciar_carrito(request):
    """Vacía por completo el carrito de compras."""
    if request.method == "POST":
        _vaciar_carrito(request)
        messages.info(request, "El carrito ha sido vaciado.")
    return redirect("ventas:lista")


def procesar_pedido(request):
    """Procesa el formulario de pedido, limpia el carrito y devuelve la confirmación."""
    if request.method != "POST":
        return redirect("ventas:lista")

    nombre = request.POST.get("nombre", "").strip()
    correo = request.POST.get("correo", "").strip()
    direccion = request.POST.get("direccion", "").strip()

    carrito_items, total_carrito = _obtener_items_carrito(request)

    if not carrito_items:
        messages.warning(request, "No puedes procesar un pedido con el carrito vacío.")
        return redirect("ventas:lista")

    if not nombre or not correo or not direccion:
        messages.error(request, "Por favor completa tu nombre, correo y dirección.")
        return redirect("ventas:lista")

    _vaciar_carrito(request)

    lista_html = "".join(
        f"<li>{escape(item['producto'].title)} - Cantidad: {item['cantidad']} - Subtotal: ${item['subtotal']:.2f}</li>"
        for item in carrito_items
    )
    url_volver = reverse("ventas:lista")

    html_confirmacion = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Pedido confirmado</title>
</head>
<body>
    <h1>¡Pedido procesado con éxito!</h1>
    <p><strong>Cliente:</strong> {escape(nombre)}</p>
    <p><strong>Correo:</strong> {escape(correo)}</p>
    <p><strong>Dirección de envío:</strong> {escape(direccion)}</p>
    <h2>Resumen de tu compra</h2>
    <ul>
        {lista_html}
    </ul>
    <p><strong>Total pagado:</strong> ${total_carrito:.2f}</p>
    <p><a href="{url_volver}">Volver a la tienda</a></p>
</body>
</html>"""
    return HttpResponse(html_confirmacion)


class ProductoDetailView(TemplateTitleMixin, DetailView):
    model = ProductoModel
    template_name = "ventas/producto_detail.html"
    title = "Detalle del producto"


class ProductoIDRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        pk = self.kwargs.get("pk")
        obj = get_object_or_404(ProductoModel, pk=pk)
        return f"/ventas/producto/{obj.slug}/"


class ProductoRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        slug = self.kwargs.get("slug")
        return f"/ventas/producto/{slug}/"
