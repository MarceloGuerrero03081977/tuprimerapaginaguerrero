from django import forms

class AutorForm(forms.Form):
    nombre = forms.CharField()
    apellido = forms.CharField()
    email = forms.EmailField()

class ArticuloForm(forms.Form):
    titulo = forms.CharField()
    contenido = forms.CharField(widget=forms.Textarea)
    fecha = forms.DateField()

class SeccionForm(forms.Form):
    nombre = forms.CharField()