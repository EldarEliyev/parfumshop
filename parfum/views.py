from django.shortcuts import render, redirect, get_object_or_404
from.tasks import check_perfume_status_5min
from.forms import PerfumeForm
from.models import Perfume

# Create your views here.

def perfume_list(request):
    perfumes = Perfume.objects.all()
    return render(request,  "perfume_list.html",  {"perfumes": perfumes})

def create_perfume(request):
    if request.method == "POST":
        form = PerfumeForm(request.POST, request.FILES)
        if form.is_valid():
            perfume = form.save()
            check_perfume_status_5min.delay()
            return redirect("perfume_list")
    else:
        form = PerfumeForm()
    return render(request, "create_perfume.html",  {"form": form})

def update_perfume(request, pk):
    perfume = get_object_or_404(Perfume, pk=pk)
    if request.method == "POST":
        form =  PerfumeForm(request.POST,  request.FILES,  instance=perfume)
        if form.is_valid():
            form.save()
            return redirect("perfume_list")
    else:
        form = PerfumeForm(instance=perfume)
    return render(request,  "update_perfume.html",  {"form": form})
    
def delete_perfume(request, pk):
    perfume = get_object_or_404(Perfume, pk=pk)
    if request.method == "POST":
        perfume.delete()
        return redirect("perfume_list")
    return render(request,  "delete_perfume.html",  {"perfume": perfume})

