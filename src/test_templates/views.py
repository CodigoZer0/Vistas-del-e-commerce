from django.shortcuts import render
from datetime import datetime
from django.contrib import messages
#Creamos una view de ejemplo

def test_view(request):
    my_list = ["Mouse", "Laptop", "Teclado", "Audifonos", "Bocinas", "Celular", "Modem"]
    context = {
        "view_title": "MI TITULO DE EJEMPLO",
        "my_number": 4229,
        "my_number2": 23451,
        "today": datetime.now().today(),
        "my_list": my_list
    }
    template = "test_templates/detail-view.html"

    messages.add_message(request, messages.INFO, 'Mensaje de Prueba 1')
    messages.add_message(request, messages.INFO, 'Mensaje de Prueba 2')
    return render(request, template, context)
