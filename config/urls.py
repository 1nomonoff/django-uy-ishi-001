from django.contrib import admin
from django.urls import path

from dars.views import dars_list
from komputer.views import komputer_list
from maxsulot.views import maxsulot_list
from poyezd.views import poyezd_list
from rang.views import rang_list
from shaxar.views import shaxar_list
from telefon.views import telefon_list
from uyishi.views import uyishi_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('uyishi/', uyishi_list),
    path('dars/', dars_list),
    path('telefon/', telefon_list),
    path('komputer/', komputer_list),
    path('rang/', rang_list),
    path('maxsulot/', maxsulot_list),
    path('shaxar/', shaxar_list),
    path('poyezd/', poyezd_list),
]
