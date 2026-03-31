from django.shortcuts import render, get_object_or_404
from .models import Project
from apps.research.models import ResearchDirection
from apps.laboratories.models import Laboratory

def project_list(request):
    projects = Project.objects.all()
    pt = request.GET.get('type')
    year = request.GET.get('year')
    direction = request.GET.get('direction')
    lab = request.GET.get('lab')
    if pt:
        projects = projects.filter(project_type=pt)
    if year:
        projects = projects.filter(start_year=year)
    if direction:
        projects = projects.filter(direction__slug=direction)
    if lab:
        projects = projects.filter(laboratory__slug=lab)
    return render(request, 'projects/list.html', {
        'projects': projects,
        'years': Project.objects.values_list('start_year', flat=True).distinct().order_by('-start_year'),
        'directions': ResearchDirection.objects.filter(is_active=True),
        'laboratories': Laboratory.objects.filter(is_active=True),
        'selected_type': pt, 'selected_year': year,
        'selected_direction': direction, 'selected_lab': lab,
    })

def project_detail(request, slug):
    return render(request, 'projects/detail.html', {'project': get_object_or_404(Project, slug=slug)})
