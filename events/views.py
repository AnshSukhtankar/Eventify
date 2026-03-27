from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Event, Registration
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    events = Event.objects.all()
    registrations = Registration.objects.all()
    return render(request, 'admin_dashboard.html', {
        'events': events,
        'registrations': registrations
    })

@login_required
def events(request):
    data = Event.objects.all()
    return render(request, 'events.html', {'events': data})


@login_required
def event_detail(request, id):
    event = Event.objects.get(id=id)
    return render(request, 'event_detail.html', {'event': event})

# FIRST PAGE
def role_selection(request):
    return render(request, 'role.html')


# ADMIN LOGIN
def admin_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user and user.is_superuser:
            login(request, user)
            return redirect('/admin-dashboard/')
    return render(request, 'admin_login.html')
def home(request):
    return render(request, 'home.html')


def events(request):
    data = Event.objects.all()
    return render(request, 'events.html', {'events': data})


def event_detail(request, id):
    event = Event.objects.get(id=id)
    return render(request, 'event_detail.html', {'event': event})


@login_required
def create_event(request):
    if request.method == "POST":
        Event.objects.create(
            title=request.POST['title'],
            date=request.POST['date'],
            location=request.POST['location'],
            description=request.POST['description']
        )
        return redirect('/events/')
    return render(request, 'create_event.html')


@login_required
def register_event(request, id):
    event = Event.objects.get(id=id)
    Registration.objects.create(user=request.user, event=event)
    return redirect('/events/')


# AUTH
def register(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('/login/')
    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)

            # 🔥 REDIRECTION FIX
            if user.is_superuser:
                return redirect('/admin-dashboard/')
            else:
                return redirect('/events/')
    return render(request, 'login.html')



def user_logout(request):
    logout(request)
    return redirect('/')