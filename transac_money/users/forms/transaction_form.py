from django import forms
from users.models.transaction import Transaction


class TransactionForm(forms.ModelForm):

    phone = forms.CharField(
        label="Téléphone du destinataire",
        max_length=20,
        required=True
    )

    class Meta:
        model = Transaction
        fields = [
            "amount",
        ]
