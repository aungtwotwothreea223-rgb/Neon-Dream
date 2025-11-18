from django import forms
from .models import Category,SubCategory

class CatForm(forms.ModelForm):
     class Meta:
          model = Category
          fields = '__all__'
          labels = {
               'name':'Category Name',
          }
          widgets = {
            'name': forms.TextInput(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control'}),
            'description': forms.Textarea(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control', 'rows': 1}),
          }
     def __init__(self, *args, **kwargs):
          super(CatForm, self).__init__(*args, **kwargs)
          self.fields['description'].required = False



class SubCatForm(forms.ModelForm):
     class Meta:
          model = SubCategory
          fields = '__all__'
          labels = {
               'name':'Sub Category Name',
               'category':'Select Category',
          }
          widgets = {
            'name': forms.TextInput(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control'}),
            'parent': forms.Select(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-select'}),
            'image': forms.ClearableFileInput(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control'}),
            'description': forms.Textarea(attrs={'class': 'bg-dark text-white rounded-0 border-0 form-control', 'rows': 1}),
          }
     def __init__(self, *args, **kwargs):
          super(SubCatForm, self).__init__(*args, **kwargs)
          self.fields['parent'].empty_label = "Please Select Category"
          self.fields['description'].required = False
