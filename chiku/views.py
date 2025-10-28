from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from .forms import UsersForm

def homepage(request):
    data = {
        'title': 'Home - Ultimate Product',
        'clist': ['PHP', 'Java', 'Python'],
        'student_details': [
            {'name': 'Chiku', 'phone': 8984678191},
            {'name': 'Amit', 'phone': 7655501447},
            {'name': 'Nayak', 'phone': 9078712195},
        ],
        'standard': ['5th', '6th', '7th'],
        'numbers': [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
    }
    return render(request, "index.html", data)

def contactus(request):
    return render(request, "contact.html")

def price(request):
    return render(request, "price.html")

def submitform(request):
    form = UsersForm(request.POST or None)
    output = None

    if request.method == "POST" and form.is_valid():
        n1 = form.cleaned_data['num1']
        n2 = form.cleaned_data['num2']
        output = n1 + n2

    return render(request, "userform.html", {"form": form, "output": output})

def coursedetails(request, courseid):
    return HttpResponse(f"Course Details for: {courseid}")

def home(request):
    if request.method == "POST":
        n1 = request.POST.get('name')
        n2 = request.POST.get('email')
        n3 = request.POST.get('message')
        print("Form Data Submitted:", n1, n2, n3)
        return HttpResponseRedirect('/contactus/')
    return render(request, "userform.html")

def calculator(request):
    return render(request, "calculator.html")

def feature(request):
    return render(request, "feature.html")
