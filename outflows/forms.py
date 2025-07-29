from django import forms
from .models import Outflow
from django.core.exceptions import ValidationError



class OutflowForm(forms.ModelForm):
    class Meta:
        model = Outflow
        fields = [ 'product', 'quantity', 'description']
        
        widgets ={
        "product": forms.Select(attrs={"class": "form-control"}),
        "quantity": forms.NumberInput(attrs={"class": "form-control"}),
        "description": forms.Textarea(attrs={"class": "form-control"}),
        }
        labels = {
            'name':'Nome',
            'product':'Produto',
            'quantity':'Quantidade',
            'description':'Descrição'
        }
        
        def clean_quantity(self):
            quantity = self.cleaned_data.get('quantity')
            product = self.cleaned_data.get('product')
            print(product.quantity, quantity)
            if quantity > product.quantity:
                raise ValidationError(
                    f'A quantidade disponivel para o produto {product.title} no estoque é {product.quantity}'
                    )
            return quantity
        
        

