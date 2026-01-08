from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.utils import timezone
from users.forms.otp_form import OTPForm
from users.models.otp import OTP
from users.models.user import User
from users.models.virtual_account import VirtualAccount
from django.contrib.auth import get_user_model
from users.models.transaction_status import TransactionStatus
from django.contrib import messages

from users.models.type_transaction import TypeTransaction



from users.models.transaction import Transaction





def OTP_retrais_VerifyView(request):
    user_id = request.session.get('otp_user_id')
    amount = request.session.get('otp_amount')
    account_user_id = request.session.get('otp_account_user')
    print(user_id)
    
    
    #print(user_id)
    
    if not user_id:
        return redirect('users:retrais_otp')

    if request.method == 'POST':
        form = OTPForm(request.POST)
        user = get_object_or_404(User, id=user_id)
        account_user = get_object_or_404(VirtualAccount, id=account_user_id)
        account_platform = get_object_or_404(VirtualAccount, plateform=1)
        
        if form.is_valid():
            code = form.cleaned_data['code']

            try:
                otp = OTP.objects.get(
                    user_id=user_id,
                    code=code,
                    is_expire=False
                )
            except OTP.DoesNotExist:
                form.add_error('code', 'Code invalide')
            else:
                
                if timezone.now() > otp.expire_at:
                    otp.is_expire = True
                    otp.save()
                    form.add_error('code', 'Code expiré')
                else:
                    
                    otp.is_expire = True
                    otp.save()
                    
                    with transaction.atomic():
                        transac = Transaction.objects.create(
                            type=TypeTransaction.WITHDRAWAL,
                            amount=amount,
                            fee = 2.00,
                            net_amount=amount  - ((amount * 2)/100),
                            status=TransactionStatus.PENDING,
                            sender_account=account_user
                        )
                        
                        account_user.balance -= amount
                        account_user.save()
                        account_platform.balance += ((amount * 2)/100)
                        account_platform.save()
                        transac.status = TransactionStatus.SUCCESS
                        transac.save()
                        #print("Coooooooooooooooooolllllll")
                        
                
                    messages.success(request, f"retrais de {amount - ((amount * 2)/100)} effectué avec succès. Frais : {((amount * 2)/100)}")
                    return redirect('users:home', user_id=user_id)
                    
    else:
        form = OTPForm()

    return render(
        request,
        'users/retrais_otp_verify.html',
        {
            'form': form,
            'user_id': user_id
        }
    )
