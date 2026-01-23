from django.shortcuts import render, redirect

def home(request):
    host = request.get_host().split(":")[0]

    
    if host == "xn--11bx2e6a3b":
        return render(request, "careers/home_hi.html")

    return render(request, "careers/home_en.html")


def switch_language(request):
    lang = request.GET.get("lang")
    path = request.GET.get("path", "/")


    if not path.startswith("/"):
        path = "/" + path

  
    if lang == "hi":
        domain = "http://सीडैक:8000"

        if path == "/contact/":
            path = "/संपर्क/"

   
    else:
        domain = "http://cdac:8000"

        if path == "/संपर्क/":
            path = "/contact/"

    return redirect(domain + path)
    

def contact(request):
    host=request.get_host().split(":")[0]

    if host=="xn--11bx2e6a3b":
        return render(request,"careers/contact_hi.html")
    else:
        return render(request,"careers/contact_en.html")
