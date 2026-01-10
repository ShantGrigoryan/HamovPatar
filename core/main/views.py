from django.shortcuts import render , redirect

# Create your views here.
def index(request):
    if request.method =="POST":
        info = request.POST.get('value')
        if info == "home_button_clicked":
            return render(request , 'main/home.html')
    return render(request , 'main/home.html')
def home(request):
    return render(request , 'main/home.html')


def catch_all(request):
    return render(request , 'main/404.html') 