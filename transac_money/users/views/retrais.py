

from django.contrib import messages
from django.shortcuts import render
from users.forms.depot_form import DepotForm
from django.http import HttpResponse
from django.db import transaction
from django.contrib.auth.decorators import login_required
from users.models.user import User
from users.models.otp import OTP
from django.core.mail import send_mail
from django.conf import settings
from users.models.transaction import Transaction

from users.models.userstatus import UserStatus
from users.models.type_transaction import TypeTransaction
from users.models.transaction_status import TransactionStatus
from users.models.virtual_account import VirtualAccount
from django.shortcuts import redirect, get_object_or_404



def retrait_view(request):
    if request.method == 'POST':
        form = DepotForm(request.POST)
        if form.is_valid():
            user_id= request.user.id
            amount = form.cleaned_data['amount']
            user = get_object_or_404(User, id=user_id)
            account_user = get_object_or_404(VirtualAccount, user=user)
            account_platform = get_object_or_404(VirtualAccount, plateform=1)

            if not account_user.is_active:
                messages.error(request, "Compte Suspendu")
                return redirect('users:home', user_id=user_id)

            if amount <= 0:
                messages.error(request, "Montant invalide")
                return redirect('users:home', user_id=user_id)
            
            
            if account_user.balance - amount  <=0 :
                messages.error(request, "Solde insuffusant pour effectué ce retrait")
                return redirect('users:home', user_id=user_id)
            
            otp_code = OTP.generate_code()
            OTP.objects.create(user=user, code=otp_code)

            send_mail(
                subject='Activation de votre compte',
                message=f'Votre code OTP est : {otp_code}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
            )

            request.session['otp_user_id'] = user.id
            request.session['otp_amount'] = amount
            request.session['otp_account_user'] = account_user.id
            

            return redirect('users:retrais_otp')
            
            
            # with transaction.atomic():
            #     transac = Transaction.objects.create(
            #         type=TypeTransaction.WITHDRAWAL,
            #         amount=amount,
            #         fee = 2.00,
            #         net_amount=amount  - ((amount * 2)/100),
            #         status=TransactionStatus.PENDING,
            #         sender_account=account_user
            #     )
                
            #     account_user.balance -= amount
            #     account_user.save()
            #     account_platform.balance += ((amount * 2)/100)
            #     account_platform.save()
            #     transac.status = TransactionStatus.SUCCESS
            #     transac.save()
                
            # messages.success(request, f"retrais de {amount - ((amount * 2)/100)} effectué avec succès. Frais : {((amount * 2)/100)}")
            # return redirect('users:home', user_id=user_id)
                
    else:
        form = DepotForm()
    return render(request, 'users/retrais.html', {
            'form': form,
        })