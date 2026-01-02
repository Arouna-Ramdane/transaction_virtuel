from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from users.forms.register_form import RegisterForm
from users.models.otp import OTP

def RegisterView(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()

            otp_code = OTP.generate_code()
            OTP.objects.create(user=user, code=otp_code)

            send_mail(
                subject='Activation de votre compte',
                message=f'Votre code OTP est : {otp_code}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
            )

            request.session['otp_user_id'] = user.id
            return redirect('users:otp_verify')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})
