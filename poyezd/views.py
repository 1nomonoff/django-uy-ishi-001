from django.shortcuts import render


def poyezd_list(request):
    return render(request, 'poyezd.html')
