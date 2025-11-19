from django import forms
from .models import MenuItem

class MenuForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'price', 'image', 'description', 'item_type']
