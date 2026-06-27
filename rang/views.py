from django.shortcuts import render


def rang_list(request):
    return render(request, 'rang.html')
