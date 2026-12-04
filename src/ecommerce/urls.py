from django.urls import path
from django.views.generic import RedirectView, TemplateView

from ecommerce import views
urlpatterns = [
    path('', views.product_model_list_view, name='list'),
    path('<int:product_id>', views.product_model_detail_view, name='detail'), #Obtener product ID para la view
    path('create/', views.product_model_create_view, name='create'),
    path('update/<int:product_id>', views.product_model_update_view, name='update'), #Anadiemos el id para saber que id de producto estamos modificando
    path('delete/<int:product_id>', views.product_model_delete_view, name='delete'), #Anadiemos el id para saber que id de producto estamos modificando
    #path('redirect/', views.redirect_to_test, name='redirect_to_test'),


]