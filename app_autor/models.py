from django.db import models


class Autor(models.Model):
	nombre = models.CharField(max_length=200)
	correo = models.EmailField(blank=True, null=True)
	biografia = models.TextField(blank=True)

	class Meta:
		verbose_name = 'Autor'
		verbose_name_plural = 'Autores'

	def __str__(self):
		return self.nombre
