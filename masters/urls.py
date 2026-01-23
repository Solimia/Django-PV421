from django.contrib import admin
from django.urls import path

import masters.views

urlpatterns = [
    path('', masters.views.master_index, name="master_index"),
    path('list', masters.views.master_list),
    path('<int:pk>/', masters.views.master_detail, name="master_detail"),
    path('delete/<int:pk>/', masters.views.master_delete),
    path('create', masters.views.master_create),
    path('edit/<int:pk>/', masters.views.master_update),
]