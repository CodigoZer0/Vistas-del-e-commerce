from django.forms import formset_factory, modelformset_factory
from django.shortcuts import render
from .forms import TestForm, ProductModelForm
from .models import Product

def homeView(request):
    ProductModelFormSet = modelformset_factory(Product, form=ProductModelForm)
    formset = ProductModelFormSet(request.POST or None, queryset=Product.objects.all())
    print("formset.data")
    print(formset.data)

    print("formset.errors")
    print()

    if formset.is_valid():
        print("ModelFormset es valido")
        formset.save()

    context = {
        "formset": formset
    }
    return render(request, "formset_view.html", context)



    '''initial_data = {
       #"un_texto":"Texto ejemplo",
        "booleano":True,
        #"entero":100,
        "correo": "ejemplo@correo.com"}
    #form = TestForm(request.POST or None, initial=initial_data)
    form = ProductModelForm(request.POST or None)
    if form.is_valid():
        print(form.cleaned_data)

    return render(request, "forms.html", {"form": form})
        '''
