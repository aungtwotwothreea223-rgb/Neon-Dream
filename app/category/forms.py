from django import forms
from .models import Category,SubCategory

class CatForm(forms.ModelForm):
     class Meta:
          model = Category
          fields = '__all__'

class SubCatForm(forms.ModelForm):
     class Meta:
          model = SubCategory
          fields = '__all__'

