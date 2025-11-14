from django.urls import path
from . import views

app_name = 'app_autor'

urlpatterns = [
    path('', views.AutorListView.as_view(), name='autor_list'),
    path('crear/', views.AutorCreateView.as_view(), name='autor_create'),
    path('<int:pk>/', views.AutorDetailView.as_view(), name='autor_detail'),
]
