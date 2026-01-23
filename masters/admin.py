from django.contrib import admin

from masters.models import Master

class MasterAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'experience']
    search_fields = ['name', 'position']
    list_filter = ['position']

# Register your models here.
admin.site.register(Master, MasterAdmin)