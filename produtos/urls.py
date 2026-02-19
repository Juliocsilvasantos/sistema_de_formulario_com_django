from django.urls import path
from . import views

urlpatterns = [
   path('cadastrar/', views.cadastrar, name="cadastrar"),
   path('excluir/<int:id>', views.excluir, name="excluir"),
   path('visualizar/', views.visualizar),
]
