from django import forms

class UsersForm(forms.Form):
    num1 = forms.IntegerField(label="Enter first number", widget=forms.NumberInput(attrs={'placeholder': 'First number'}))
    num2 = forms.IntegerField(label="Enter second number", widget=forms.NumberInput(attrs={'placeholder': 'Second number'}))
