
from django.shortcuts import render

def homefunction(request):
    return render(request,'companyapp/index.html')
