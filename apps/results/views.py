from django.shortcuts import render, get_object_or_404
from .models import Result

def result_list(request):
    qs = Result.objects.all()
    rt = request.GET.get('type')
    year = request.GET.get('year')
    if rt:
        qs = qs.filter(result_type=rt)
    if year:
        qs = qs.filter(year=year)
    return render(request, 'results/list.html', {
        'results': qs,
        'years': Result.objects.values_list('year', flat=True).distinct().order_by('-year'),
        'selected_type': rt, 'selected_year': year,
    })

def result_detail(request, slug):
    return render(request, 'results/detail.html', {'result': get_object_or_404(Result, slug=slug)})
