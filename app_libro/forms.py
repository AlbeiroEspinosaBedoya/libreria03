from django import forms

from .models import Libro


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'precio', 'isbn', 'resumen']
        widgets = {
            'resumen': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_isbn(self):
        isbn = self.cleaned_data.get('isbn', '').strip()
        if not isbn:
            raise forms.ValidationError('El ISBN es obligatorio')
        return isbn
