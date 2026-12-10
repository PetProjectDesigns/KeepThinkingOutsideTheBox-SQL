from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to Django!</h1><p>Your first app is running.</p>")