from django.contrib import messages
from django.shortcuts import render
from users.forms.depot_form import DepotForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from users.models.user import User
from users.models.transaction import Transaction

from users.models.userstatus import UserStatus
from users.models.type_transaction import TypeTransaction
from users.models.transaction_status import TransactionStatus
from users.models.virtual_account import VirtualAccount
from django.shortcuts import redirect, get_object_or_404



def depot_wiew(request, user_id):
    if request.method == 'POST':
        form = DepotForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']
            user = get_object_or_404(User, id=user_id)
            account = get_object_or_404(VirtualAccount, user=user)
            
            if user.status != UserStatus.ACTIVE:
                messages.error(request, "Utilisateur inactif")
                return redirect('users:home', user_id=user_id)

            if not account.is_active:
                messages.error(request, "Compte Suspendu")
                return redirect('users:home', user_id=user_id)

            if amount <= 0:
                messages.error(request, "Montant invalide")
                return redirect('users:home', user_id=user_id)

            
            
            transac = Transaction.objects.create(
                
                type=TypeTransaction.DEPOSIT,
                amount=amount,
                net_amount=amount,
                status=TransactionStatus.PENDING,
                receiver_account=account
            )
            
            if transac :
                account.balance += amount
                account.save()
                
                transac.status = TransactionStatus.SUCCESS
                transac.save()
                messages.success(request, f"Dépot de {amount} effectué avec succès")
                return redirect('users:home', user_id=user_id)
                
    else:
        form = DepotForm()
    return render(request, 'users/depot.html', {
            'form': form,
        })