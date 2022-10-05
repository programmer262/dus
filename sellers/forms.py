from django import forms
from django.contrib.auth.models import User as us

class UserregistrationForm(forms.ModelForm):
    password = forms.CharField(label='Password',widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm Your password',widget=forms.PasswordInput)
    class Meta:
        model = us
        fields = ('username' , 'first_name','last_name','email')
    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            return forms.ValidationError('Password given doesn\'t match')
        return cd['password2']