from django.shortcuts import render, get_object_or_404
from .models import Center

def center_list(request):
    return render(request, 'centers/list.html', {'centers': Center.objects.filter(is_active=True)})

def center_detail(request, slug):
    return render(request, 'centers/detail.html', {'center': get_object_or_404(Center, slug=slug)})
