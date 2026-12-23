from django import forms
from .models import Product

class ProductModelForm(forms.ModelForm):
    labels = {
        "title":"Etiqueta personalizada para titulo",
        "slig":"Etiqueta personalizada para slug",
        "price":"Etiqueta personalizada para precio"
    }
    class Meta:
        model = Product
        fields = ["title",
                  "slug",
                  "price"]
        exclude = []
    def clean_title(self, *args, **kwargs):
        title = self.cleaned_data.get("title")
        if len(title) < 10:
            raise forms.ValidationError("El titulo debe tener más de 10 caracteres")
        return title
    
    def clean_slug(self, *args, **kwargs):
        slug = self.cleaned_data.get("slug")
        if len(slug) <= 10:
            raise forms.ValidationError("El titulo debe tener más de 10 caracteres")
        if " " in slug:
            raise forms.ValidationError("El slug no puede contener espacios, solo guiones(-)")
        return slug


YEARS = [x for x in range(1900,2030)]
CHOICES = [
    {'o1', 'Opcion 1'},
    {'o2', 'Opcion 2'},
    {'o3', 'Opcion 3'},
]


class TestForm(forms.Form):
    fecha = forms.DateField(widget=forms.SelectDateWidget(years=YEARS))
    un_texto = forms.CharField(initial="Texto de ejemplo", label="Ingresa un texto:", widget=forms.Textarea(attrs={"rows":4, "cols":10})) #<------------------------ Cambiar label y widget
    booleano = forms.BooleanField()
    entero = forms.IntegerField(initial="80")
    email = forms.EmailField()
    opciones = forms.CharField(label="Selecciona una opcion:", widget=forms.Select(choices=CHOICES))
    opciones_radio = forms.CharField(label="Selecciona una opcion:", widget=forms.RadioSelect(choices=CHOICES))
    opciones_checkbox = forms.CharField(label="Selecciona una opcion:", widget=forms.CheckboxSelectMultiple(choices=CHOICES))

    def clean_entero(self, *args, **kwargs):
        entero = self.cleaned_data.get("entero")
        if entero > 100:
            raise forms.ValidationError("El numero debe ser menor o igual a 100")
        return entero

    def clean_un_texto(self, *args, **kwargs):
        un_texto = self.cleaned_data.get("un_texto")
        if len(un_texto) < 10:
            raise forms.ValidationError("El texto debe contener más de 10 caracteres")
        return un_texto
    
        

