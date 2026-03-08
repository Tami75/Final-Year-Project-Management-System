from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST['username'].strip()
        password = request.POST['password'].strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')  # replace with your page
        else:
            error = "Invalid username or password"

    return render(request, 'login.html', {'error': error})