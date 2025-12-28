from django import forms
from.models import  PerfumeCategory, Perfume


class CategoryForm(forms.ModelForm):
    class Meta:
        model = PerfumeCategory
        fields = ["name"]

class PerfumeForm(forms.ModelForm):
    class Meta:
        model = Perfume 
        fields = ["brand",  "name",  "price",  "image",  "has_stock"]
        