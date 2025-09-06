# ManageCash/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import *

class ProfileForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = ['fullName','phone','profilePhoto']

        widgets = {
            'fullName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full Name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number'
            }),
            'profilePhoto': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }


class AddCashForm(forms.ModelForm):
    datetime = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))

    class Meta:
        model = AddCash
        fields = ['source', 'datetime', 'amount', 'description']


class ExpenseForm(forms.ModelForm):
    datetime = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))

    class Meta:
        model = Expense
        fields = ['description', 'amount', 'datetime']
