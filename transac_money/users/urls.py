from django.urls import path
from .views.index import index
from .views.register_view import RegisterView
from .views.login import login_view
from .views.otp_view import OTPVerifyView






app_name = 'users' 
urlpatterns = [
	path('', index, name='index'),
	path('register/', RegisterView, name='register'),
	path('login/', login_view, name='login'),
	path('otp/', OTPVerifyView, name='otp_verify'),
	
]
