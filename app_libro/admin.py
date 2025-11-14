from django.contrib import admin
from .models import Libro


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
	list_display = ('titulo', 'autor', 'precio', 'isbn')
	search_fields = ('titulo', 'isbn')
	list_filter = ('autor',)
