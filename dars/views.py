from django.shortcuts import render


def dars_list(request):
    return render(request, 'dars.html')
