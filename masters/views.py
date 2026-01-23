from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.forms import ModelForm

from masters.forms import MasterForm
from masters.models import Master
from django.contrib import messages

from favorites.favorites import get_count_of_favorite_masters, get_favorite_masters

def master_list(request):
    masters = Master.objects.all()

    return render(request, "masters/list.html", {"masters": masters})

def master_index(request):
    masters = Master.objects.all()

    return render(request, "masters/index.html", {"masters": masters, "fav_count": get_count_of_favorite_masters(request), "fav_masters": get_favorite_masters(request)})

def master_detail(request, pk):
    master = get_object_or_404(Master, pk=pk)
    return render(request, "masters/detail.html", {"master": master})

# метод додавання нового майстра
def master_create(request):
    # якщо запит є POST, тоді додаємо елемент в базу
    if (request.method == "POST"):
        form = MasterForm(request.POST, request.FILES)
        if form.is_valid():
            master = form.save()
            messages.success(request, f"Master {master.name} has been created successfully")
            return redirect(reverse("master_detail", args=[master.pk]))
    else:
        # якщо запит не є POST, тоді показуємо порожню форму
        form = MasterForm()
    return render(request, "masters/create.html", {"form": form})

def master_update(request, pk):
    # шукаємо майстра за id
    master = get_object_or_404(Master, pk=pk)

    if request.method == "POST":
        # створюємо форму з даними з запиту та існуючого майстра
        form = MasterForm(request.POST, request.FILES, instance=master)
        if form.is_valid():
            # зберігаємо зміни в базу
            master = form.save()
            messages.success(request, f"Master {master.name} has been updated successfully")
            return redirect(reverse("master_detail", args=[master.pk]))
    else:
        # створюємо форму з даними знайденого майстра
        form = MasterForm(instance=master)

    return render(request, "masters/edit.html", {"form": form})


def master_delete(request, pk):
    master = get_object_or_404(Master, pk=pk)
    master.delete()
    messages.error(request, f"Master {master.name} has been deleted successfully")
    return redirect('/masters/list')