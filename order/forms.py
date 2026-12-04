from django import forms
from .models import Order

class OrderForm(forms.ModelForm):






    class Meta:
        model=Order
        fields=['first_name','last_name','email','mobile','address']

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class']='form-control'