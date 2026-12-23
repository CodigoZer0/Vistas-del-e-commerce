from django.urls import path

from . import views

app_name = "ventas"

urlpatterns = [
    path("", views.ventas_view, name="lista"),
    path("carrito/agregar/<int:producto_id>/", views.agregar_al_carrito, name="agregar_al_carrito"),
    path("carrito/eliminar/<int:producto_id>/", views.eliminar_del_carrito, name="eliminar_del_carrito"),
    path("carrito/vaciar/", views.vaciar_carrito, name="vaciar_carrito"),
    path("pedido/procesar/", views.procesar_pedido, name="procesar_pedido"),
    path("grafico/", views.VentasGraficoView.as_view(), name="ventas_grafico"),
    path("grafico/datos/", views.SalesAjaxView.as_view(), name="ventas_datos"),
    path("producto/<slug:slug>/", views.ProductoDetailView.as_view(), name="detalle_producto"),
    path("p/<int:pk>/", views.ProductoIDRedirectView.as_view(), name="producto_id_redirect"),
    path("p/<slug:slug>/", views.ProductoRedirectView.as_view(), name="producto_slug_redirect"),
]
