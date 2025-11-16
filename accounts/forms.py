from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    is_vendor = forms.BooleanField(required=False, label='Register as Vendor')
    
    # Vendor fields (only required if is_vendor is checked)
    shop_name = forms.CharField(max_length=200, required=False)
    phone = forms.CharField(max_length=20, required=False)
    address = forms.CharField(widget=forms.Textarea, required=False)
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2', 'is_vendor', 'shop_name', 'phone', 'address')
    
    def clean(self):
        cleaned_data = super().clean()
        is_vendor = cleaned_data.get('is_vendor')
        
        if is_vendor:
            if not cleaned_data.get('shop_name'):
                self.add_error('shop_name', 'Shop name is required for vendors')
            if not cleaned_data.get('phone'):
                self.add_error('phone', 'Phone number is required for vendors')
            if not cleaned_data.get('address'):
                self.add_error('address', 'Address is required for vendors')
        
        return cleaned_data
