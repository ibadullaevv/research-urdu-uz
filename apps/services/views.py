from django.shortcuts import render, get_object_or_404
from .models import Service

def service_list(request):
    return render(request, 'services/list.html', {'services': Service.objects.filter(is_active=True)})

def service_detail(request, slug):
    return render(request, 'services/detail.html', {'service': get_object_or_404(Service, slug=slug)})
