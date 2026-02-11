from django.shortcuts import render
from .models import Contact

# Create your views here.
# from django.shortcuts import render

def index(request):
    return render(request, 'index.html')
def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

    return render(request, 'templates/index.html')