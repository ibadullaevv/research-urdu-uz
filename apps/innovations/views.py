from django.shortcuts import render, get_object_or_404
from .models import Innovation

def innovation_list(request):
    qs = Innovation.objects.all()
    it = request.GET.get('type')
    if it:
        qs = qs.filter(innovation_type=it)
    return render(request, 'innovations/list.html', {'innovations': qs, 'selected_type': it})

def innovation_detail(request, slug):
    return render(request, 'innovations/detail.html', {'innovation': get_object_or_404(Innovation, slug=slug)})
