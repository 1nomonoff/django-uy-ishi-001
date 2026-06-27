from django.contrib import admin

from .models import Komputer, Meva, SmartSoat, Telefon

admin.site.register(Meva)
admin.site.register(Telefon)
admin.site.register(Komputer)
admin.site.register(SmartSoat)
