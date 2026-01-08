from django.urls import path
from .views.index import index
from .views.register_view import RegisterView
from .views.login import login_view
from .views.otp_view import OTPVerifyView
from .views.resend_otp_view import resend_otp_view
from .views.home import home_view
from .views.depot_view import depot_wiew
from .views.transaction import transfer_view
from .views.retrais import retrait_view
from .views.retrais_otp_view import OTP_retrais_VerifyView
from .views.logout_view import logout_view
from .views.retrais_resend_otp import retrait_resend_otp_view







app_name = 'users'
urlpatterns = [
	path('', index, name='index'),
	path('register/', RegisterView, name='register'),
	path('login/', login_view, name='login'),
	path('logout/', logout_view, name='logout'),
	path('otp/', OTPVerifyView, name='otp_verify'),
	path('retrais_otp/', OTP_retrais_VerifyView, name='retrais_otp'),
	path('otp/resend/<int:user_id>/', resend_otp_view, name='resend_otp'),
	path('home/<int:user_id>', home_view, name='home'),
	path('transfer', transfer_view, name='transfer'),
	path('depot/<int:user_id>', depot_wiew, name='depot'),
	path('retrais', retrait_view, name='retrais'),
	path('retrais_resend_otp/<int:user_id>/', retrait_resend_otp_view, name='retrais_resend_otp'),
]
