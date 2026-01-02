from django.shortcuts import render, redirect
from users.forms.otp_form import OTPForm
from users.models.otp import OTP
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
                    is_used=False
                )
            except OTP.DoesNotExist:
                form.add_error('code', 'Code invalide')
            else:
                if otp.is_expired():
                    form.add_error('code', 'Code expiré')
                else:
                    otp.is_used = True
                    otp.save()

                    user = User.objects.get(id=user_id)
                    user.is_active = True
                    user.save()

                    del request.session['otp_user_id']
                    return redirect('users:login')
    else:
        form = OTPForm()

    return render(request, 'users/otp_verify.html', {'form': form})
