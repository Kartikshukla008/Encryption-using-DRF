from django.contrib import admin
from .models import Spy

class SpyAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "code_name", "location", "secret_mission")

admin.site.register(Spy, SpyAdmin)