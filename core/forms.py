from django import forms
from .models import User, Resource

# Formularul existent pentru Inregistrare (UC1)
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

# Formularul NOU pentru Adaugare Obiect (UC4)
class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        # Acestea sunt câmpurile pe care membrul le va completa [cite: 54, 55]
        fields = ['name', 'category', 'description', 'image', 'latitude', 'longitude']
        labels = {
            'name': 'Nume obiect',
            'category': 'Categorie',
            'description': 'Descriere',
            'image': 'Poză (fișier)',
            'latitude': 'Latitudine',
            'longitude': 'Longitudine',
        }

from .models import Loan

class LoanForm(forms.ModelForm):
    class Meta:
        model = Loan
        fields = ['start_date', 'end_date', 'message'] # Acum 'message' va fi recunoscut
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, i) for i in range(1, 6)]),
        }