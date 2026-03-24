from django.shortcuts import render,redirect
from django.urls import reverse
from . import models

def add_information(request):
    if request.POST:
        ad=request.POST["name"]
        melumat=request.POST["info"]
        saxla=models.Infodb(name=ad,yourinfo=melumat)
        saxla.save()
        return redirect(reverse('info_app:show_info'))
    else:
        return render(request,"information_app/addinfo.html")

def show_information(request):
    all_info=models.Infodb.objects.all()
    info_dictionary={"info":all_info}
    return render(request,"information_app/showinfo.html",context=info_dictionary)

