from django import forms
from users.models.transaction import Transaction


class DepotForm(forms.ModelForm):
    
    class Meta:
        model = Transaction
        fields = [
            "amount",
            ]

    