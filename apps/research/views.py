from django.shortcuts import render, get_object_or_404
from .models import ResearchDirection

def direction_list(request):
    return render(request, 'research/list.html', {'directions': ResearchDirection.objects.filter(is_active=True)})

def direction_detail(request, slug):
    direction = get_object_or_404(ResearchDirection, slug=slug)
    return render(request, 'research/detail.html', {'direction': direction, 'laboratories': direction.laboratories.filter(is_active=True)})
