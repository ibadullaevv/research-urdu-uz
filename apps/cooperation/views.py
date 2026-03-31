from django.shortcuts import render, get_object_or_404
from .models import Partner

def partner_list(request):
    qs = Partner.objects.filter(is_active=True)
    pt = request.GET.get('type')
    if pt:
        qs = qs.filter(partner_type=pt)
    return render(request, 'cooperation/list.html', {'partners': qs, 'selected_type': pt})

def partner_detail(request, slug):
    return render(request, 'cooperation/detail.html', {'partner': get_object_or_404(Partner, slug=slug)})
