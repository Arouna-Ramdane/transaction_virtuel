from django import forms

class OTPForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        label="Code de vérification",
        widget=forms.TextInput(attrs={
            'placeholder': 'Entrez le code reçu',
            'class': 'form-input'
        })
    )
