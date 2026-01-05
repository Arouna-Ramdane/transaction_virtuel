from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.core.exceptions import ValidationError

from users.forms.transaction_form import TransactionForm
from users.models.virtual_account import VirtualAccount
from users.models.transaction import Transaction
from users.models.type_transaction import TypeTransaction
from users.models.transaction_status import TransactionStatus



from users.models.user import User



@login_required
def transfer_view(request):
    sender_account = request.user.virtualaccount

    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            amount = form.cleaned_data['amount']
            user_id= request.user.id

            if sender_account.balance < amount:
                messages.error(request, "Solde insuffisant")
                return redirect('users:transfer')

            try:
                receiver_account = VirtualAccount.objects.get(
                    user__phone=phone,
                    is_active=True
                )
            except VirtualAccount.DoesNotExist:
                messages.error(request, "Destinataire introuvable")
                return redirect('users:transfer')

            try:
                with transaction.atomic():
                    # Débit
                    sender_account.balance -= amount
                    sender_account.save()

                    # Crédit
                    receiver_account.balance += amount
                    receiver_account.save()

                    # Transaction
                    Transaction.objects.create(
                        sender_account=sender_account,
                        receiver_account=receiver_account,
                        type=TypeTransaction.TRANSFER,
                        amount=amount,
                        fee=0,
                        net_amount=amount,
                        status=TransactionStatus.SUCCESS
                    )

                messages.success(request, "Transfert effectué avec succès")
                return redirect('users:home', user_id=user_id)

            except Exception:
                messages.error(request, "Erreur lors du transfert")

    else:
        form = TransactionForm()

    return render(request, 'users/transfer.html', {'form': form})
