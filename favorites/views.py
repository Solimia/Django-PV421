from django.shortcuts import render, redirect
from django.urls import reverse

from favorites.favorites import (
    get_favorite_masters,
    add_master_to_favorites,
    remove_master_from_favorites,
    get_count_of_favorite_masters
)
from masters.models import Master

def index(request):
    favorite_master_ids = get_favorite_masters(request)
    masters = Master.objects.filter(id__in=favorite_master_ids)
    
    return render(request, "favorites/index.html", {
        "masters": masters,
        "fav_count": get_count_of_favorite_masters(request)
    })

def add_master(request, master_id, return_url):
    add_master_to_favorites(request, master_id)
    
    if return_url == "favorites_index":
        return redirect('favorites_index')
    elif return_url == "master_index":
        return redirect('master_index')
    else:
        return redirect('home')

def remove_master(request, master_id, return_url):
    remove_master_from_favorites(request, master_id)
    
    if return_url == "favorites_index":
        return redirect('favorites_index')
    elif return_url == "master_index":
        return redirect('master_index')
    else:
        return redirect('home')