from django.shortcuts import render, redirect
from django.utils import timezone
from users.forms.otp_form import OTPForm
from users.models.otp import OTP
from users.models.virtual_account import VirtualAccount
from django.contrib.auth import get_user_model

User = get_user_model()


def OTPVerifyView(request):
    user_id = request.session.get('otp_user_id')
    if not user_id:
        return redirect('users:register')

    if request.method == 'POST':
        form = OTPForm(request.POST)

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
                # ⏳ Vérification expiration
                if timezone.now() > otp.expire_at:
                    otp.is_expire = True
                    otp.save()
                    form.add_error('code', 'Code expiré')
                else:
                    # ✅ OTP consommé
                    otp.is_expire = True
                    otp.save()

                    # ✅ Activation utilisateur
                    user = User.objects.get(id=user_id)
                    user.is_active = True
                    user.save()

                    # ✅ Création du compte virtuel (si inexistant)
                    VirtualAccount.objects.get_or_create(
                        user=user,
                        defaults={
                            'balance': 0,
                            'is_active': True
                        }
                    )

                    # Nettoyage session
                    del request.session['otp_user_id']

                    return redirect('users:login')
    else:
        form = OTPForm()

    return render(
        request,
        'users/otp_verify.html',
        {
            'form': form,
            'user': user_id
        }
    )
