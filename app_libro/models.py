from django.db import models
from django.urls import reverse

from app_autor.models import Autor


class Libro(models.Model):
	titulo = models.CharField(max_length=250)
	autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name='libros')
	precio = models.DecimalField(max_digits=8, decimal_places=2, default=0)
	isbn = models.CharField(max_length=20, unique=True)
	resumen = models.TextField(blank=True)
	creado = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-creado']

	def __str__(self):
		return f"{self.titulo} ({self.isbn})"

	def get_absolute_url(self):
		return reverse('app_libro:libro_detail', args=[str(self.id)])
