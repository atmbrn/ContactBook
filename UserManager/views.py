from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import SignUpForm, LoginForm

# Create your views here.


def sign_up(request):
    form = SignUpForm(data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request=request, user=user)
        messages.add_message(request=request, level=messages.SUCCESS, message="Registration successful. You can now log in.")
        return redirect("index")

    return render(request=request, template_name="UserManager/signup.html", context=dict(form=form))


def sign_in(request):
    form = LoginForm(data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            username=form.cleaned_data["username"],
            password=form.cleaned_data["password"]
        )
        if user is not None:
            login(request=request, user=user)
            messages.add_message(request=request, level=messages.SUCCESS, message="Login successful.")
            return redirect("index")

    return render(request=request, template_name="UserManager/login.html", context=dict(form=form))


@login_required
def index(request):
    return render(request=request, template_name="UserManager/index.html")