from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
#from django.views.generic import View, ListView, TemplateView
from django.views.generic import ListView, DetailView, RedirectView, CreateView, UpdateView, DeleteView
from django.views.decorators.http import require_http_methods
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ProductModelForm
from .models import Product, DigitalProduct
from .mixins import TemplateTitleMixin

class ProtectedListView(TemplateTitleMixin, LoginRequiredMixin, ListView):
    model = Product
    template_name = "products/product_list.html"
    title = "Productos Fisicos creados por ti"
    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)

class ProtectedProductUpdateView(LoginRequiredMixin, UpdateView):
    form_class = ProductModelForm
    template_name = "products/product_detail.html"

    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)

    def get_success_url(self):
        return self.object.get_edit_url()

class ProtectedProductDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "forms-delete.html"

    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)
    def get_success_url(self):
        return "/products/products"

class ProtectedProductCreateView(LoginRequiredMixin, CreateView):
    form_class = ProductModelForm
    template_name = "forms.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    

class ProductIDRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        pk = url_params.get("pk")
        obj = get_object_or_404(Product, pk=pk)
        slug = obj.slug
        return f"/products/products/{slug}/"
class ProductRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        slug = url_params.get("slug")
        return f"/products/products/{slug}/"

class ProductListView(TemplateTitleMixin, ListView):
    # app_label = "products"
    # model = "Product"
    # view_name = "list"
    # template_name = <app_name>/<model>_<view_name>.html
    model = Product
    title = "Productos Fisicos"


class DigitalProductListView(TemplateTitleMixin, ListView):
    model = DigitalProduct
    template_name = "products/product_list.html"
    title = "Productos Digitales"

class ProtectedProductDetailView(LoginRequiredMixin, DetailView):
    model = Product

class ProductDetailView(DetailView):
    model = Product
    # template_name = <app_name>/<model>_<view_name>.html
    # template_name = products/product_detail.html



# def about_us_redirect_view(request):
#     return HttpResponseRedirect("/about/")

# Ejemplo de vista basada en función y clases
# def product_list_view(request):
#     if request.method == "POST":
#         print(request.POST)
#     print(request.method == "POST" )
#     return render(request, "template", {})

# class ProductHomeView(View):
#     def get(self, *args, **kwargs):
#         return render(request, "template", {})

#     def post(self, *args, **kwargs):
#         print(request.POST)

# class ProductListView(ListView):
#     queryset = Product.objects.all()

# product_list_view = ProductListView.as_view()

# class BlogPostListView(ListView):
#     queryset = Post.objects.all()

# class UsersPostListView(ListView):
#     queryset = User.objects.all()

# def about_us_view(request):
#     return render(request, "about.html", {})

# class AboutUsView(View):
#     def get(self, request):
#         return render(request, "about.html", {})

# class AboutUsView(TemplateView):
#     template_name = "about.html"


