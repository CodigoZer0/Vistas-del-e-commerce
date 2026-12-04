from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404 
from django.http import HttpResponse, HttpResponseRedirect
from django.db.models import Q
from .forms import ProductModelForm
from .models import ProductModel

# Create your views here.
# def home(request):
#     html = """
#     <!DOCTYPE html>
#     <html>
#         <head>
#             <style>
#                h1 {
#                 color: blue;
#                 } 
#             </style>
#             <title> 
#              Ecommerce - Prueba
#             </title>
#         </head>
#         <body>
#             <h1>Hola Mundo</h1>
#         </body>    
#     </html>
#     """

    # return HttpResponse(html)

# def home(request):
#     response = HttpResponse()
#     """response.write("<p>Texto de prueba de respuesta</p>") # X Incorrecta sintaxis
#     response.write("<p>Texto de prueba de respuesta</p>")
#     response.write("<p>Texto de prueba de respuesta</p>")
#     response.write("<p>Texto de prueba de respuesta</p>")
#     response.content = "Algun contenido de prueba" """
#     response.content = "Algun contenido de prueba"
#     response.write("<p>Texto de prueba de respuesta</p>") # Correcta sintaxis ya que primero asignamos el contenido y despues escribimos html
#     response.write("<p>Texto de prueba de respuesta</p>")
#     response.write("<p>Texto de prueba de respuesta</p>")
#     response.write("<p>Texto de prueba de respuesta</p>")
#     return response

#Devolver html estatico y un codigo de estado
# def home(request):
#     response = HttpResponse()
#     response.write("<p>Pagina no encontrada</p>")
#     response.status_code = 404
#     return response
# #Redireccionar a otra pagina
# def redirect_to_test(request):
#     return HttpResponseRedirect("/ecommerce/")
def product_model_delete_view(request, product_id):
    instance = get_object_or_404(ProductModel, id=product_id)
    if request.method == "POST":
        instance.delete()
        messages.success(request,"Producto eliminado con éxito")
        return HttpResponseRedirect("/ecommerce/")
    context = {"product": instance}
    template = "ecommerce/delete-view.html"
    return render(request,template,context)

def product_model_detail_view(request, product_id):
    instance = get_object_or_404(ProductModel, id=product_id)
    context = {"product": instance}
    template = "ecommerce/detail-view.html"
    return render(request,template,context)
# @login_required
def product_model_list_view(request):
    query = request.GET.get("q", None)
    queryset = ProductModel.objects.all()
    if query is not None:
        queryset = queryset.filter(
            Q(title__icontains=query) | #icontains asegura que no se distinga entre mayusculas y minusculas
            Q(price__icontains=query) |
            Q(description__icontains=query) |
            Q(seller__icontains=query) |
            Q(color__icontains=query) |
            Q(product_dimensions__icontains=query)
        )
    template = "ecommerce/list-view.html"
    context = {"products": queryset}

    if request.user.is_authenticated:
        template = "ecommerce/list-view.html"
    else:
        template = "ecommerce/list-view-public.html"
    return render(request, template, context)
#Vista de creacion
def product_model_create_view(request):
    form = ProductModelForm(request.POST or None)
    if form.is_valid():
        instance = form.save(commit=False)
        instance.save()
        messages.success(request, "Producto creado con éxito")
        return HttpResponseRedirect("/ecommerce/{product_id}".format(product_id=instance.id))
    context = {"form": form}
    template = "ecommerce/create-view.html"
    return render(request, template, context)

def product_model_update_view(request, product_id=None):
    instance = get_object_or_404(ProductModel, id=product_id)
    form = ProductModelForm(request.POST or None, instance=instance) #Añadiendo la instancia podemos obtener la informacion de la que ya esta creada para actualizarla
    if form.is_valid():
        instance = form.save(commit=False)
        instance.save()
        messages.success(request, "Producto actualizado con éxito")
        return HttpResponseRedirect("/ecommerce/{product_id}".format(product_id=instance.id))
    context = {"form": form}
    template = "ecommerce/update-view.html"
    return render(request, template, context)    