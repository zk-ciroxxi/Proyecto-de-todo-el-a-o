from django.shortcuts import render
def inicio(request):
    return render(request, "index.html")

def formulario(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        return render(request, "formulario.html, {"nombre": nombre})
    
    return render(request, "formulario.html")