import random
from datetime import timedelta

from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, get_object_or_404
from django.utils import timezone

from users.models.user import User
from users.models.otp import OTP


def retrait_resend_otp_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    
    OTP.objects.filter(user=user, is_expire=False).update(is_expire=True)

    
    otp_code = str(random.randint(100000, 999999))

    OTP.objects.create(
        user=user,
        code=otp_code,
        expire_at=timezone.now() + timedelta(minutes=2)
    )

    
    send_mail(
        subject='Activation de votre compte',
        message=f'Votre code OTP est : {otp_code}',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )

    return redirect('users:retrais_otp')
