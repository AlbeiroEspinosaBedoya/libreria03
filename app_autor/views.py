from django.shortcuts import render
from django.views import View
from django.views.generic import ListView, DetailView

from .models import Autor
from .forms import AutorForm


class AutorCreateView(View):
	template_name = 'app_autor/autor_form.html'

	def get(self, request):
		form = AutorForm()
		return render(request, self.template_name, {'form': form})

	def post(self, request):
		form = AutorForm(request.POST)
		if form.is_valid():
			autor = form.save()
			return render(request, 'app_autor/autor_success.html', {'autor': autor})
		return render(request, self.template_name, {'form': form})


class AutorListView(ListView):
	model = Autor
	template_name = 'app_autor/autor_list.html'
	context_object_name = 'autores'


class AutorDetailView(DetailView):
	model = Autor
	template_name = 'app_autor/autor_detail.html'
	context_object_name = 'autor'
