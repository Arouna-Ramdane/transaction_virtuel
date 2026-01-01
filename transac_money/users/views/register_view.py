from django.shortcuts import render, redirect
from users.forms.register_form import RegisterForm

def RegisterView(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.save()

            VirtualAccount.objects.create(owner=user)

            return redirect('/users/login')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', { 'form': form })
