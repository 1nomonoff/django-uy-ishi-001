from django.shortcuts import render


def komputer_list(request):
    return render(request, 'komputer.html')
