from django.urls import path
from .views.index import index
from .views.register_view import RegisterView
from .views.login import login_view
from .views.otp_view import OTPVerifyView
from .views.resend_otp_view import resend_otp_view







app_name = 'users'
urlpatterns = [
	path('', index, name='index'),
	path('register/', RegisterView, name='register'),
	path('login/', login_view, name='login'),
	path('otp/', OTPVerifyView, name='otp_verify'),
	path('otp/resend/<int:user_id>/', resend_otp_view, name='resend_otp'),
]
