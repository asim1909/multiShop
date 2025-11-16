from django import forms
from .models import Vendor

class VendorRegistrationForm(forms.ModelForm):
    class Meta:
        model = Vendor
        fields = ('shop_name', 'description', 'phone', 'address')
