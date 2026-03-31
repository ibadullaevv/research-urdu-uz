from django.shortcuts import render, get_object_or_404
from .models import Laboratory

def laboratory_list(request):
    return render(request, 'laboratories/list.html', {'laboratories': Laboratory.objects.filter(is_active=True)})

def laboratory_detail(request, slug):
    return render(request, 'laboratories/detail.html', {'lab': get_object_or_404(Laboratory, slug=slug)})
