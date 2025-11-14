from django.urls import path
from . import views

app_name = 'app_libro'

urlpatterns = [
    path('', views.LibroListView.as_view(), name='libro_list'),
    path('crear/', views.LibroCreateView.as_view(), name='libro_create'),
    path('<int:pk>/', views.LibroDetailView.as_view(), name='libro_detail'),
]
