from django import forms
from .models import Reservation

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['name', 'phone', 'date', 'guests']
        # Тут ми можемо додати віджети, щоб інпути виглядали гарно
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'name': forms.TextInput(attrs={'placeholder': "Ваше ім'я"}),
            'phone': forms.TextInput(attrs={'placeholder': "Номер телефону"}),
            'guests': forms.NumberInput(attrs={'placeholder': "Кількість гостей", 'min': 1}),
        }