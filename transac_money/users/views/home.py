from django.shortcuts import render
from users.models.user import User
from users.models.virtual_account import VirtualAccount
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404


@login_required
def home_view(request, user_id):
    user = get_object_or_404(User, id=user_id)
    account = get_object_or_404(VirtualAccount, user=user)
    return render(request, 'users/home.html', {
        'account': account
        })
