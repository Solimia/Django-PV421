from django.contrib import admin
from django.urls import path

import favorites.views

urlpatterns = [
    path('', favorites.views.index, name='favorites_index'),
    path('add/<int:master_id>/<str:return_url>/', favorites.views.add_master, name='add_fav_master'),
    path('remove/<int:master_id>/<str:return_url>/', favorites.views.remove_master, name='remove_fav_master'),
]