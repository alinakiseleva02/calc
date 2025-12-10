from django import forms

class CalculatorForm(forms.Form):
    number1 = forms.FloatField(
        label="Первое число",
        required=True,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': 'any'})
    )
    number2 = forms.FloatField(
        label="Второе число",
        required=True,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': 'any'})
    )