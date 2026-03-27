from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    #defining additional fields
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password'] #Specifies which fields of User model should be included in the form

    #defining clean() method for django default validation
    def clean(self):
        cleaned_data = super().clean() #return dictionary
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get('confirm_password')

        #custom validations
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("passwords do not match")
        return cleaned_data
