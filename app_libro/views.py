from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView

from .models import Libro
from .forms import LibroForm


class LibroCreateView(View):
	template_name = 'libro/libro_form.html'

	def get(self, request):
		form = LibroForm()
		return render(request, self.template_name, {'form': form})

	def post(self, request):
		form = LibroForm(request.POST)
		if form.is_valid():
			libro = form.save()
			return render(request, 'libro/libro_success.html', {'libro': libro})
		return render(request, self.template_name, {'form': form})


class LibroListView(ListView):
	model = Libro
	template_name = 'libro/libro_list.html'
	context_object_name = 'libros'


class LibroDetailView(DetailView):
	model = Libro
	template_name = 'libro/libro_detail.html'
	context_object_name = 'libro'
