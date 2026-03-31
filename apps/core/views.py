from django.shortcuts import render, redirect
from django.contrib import messages as djmessages
from .models import Banner, AboutCenter, ContactInfo, ContactMessage
from apps.research.models import ResearchDirection
from apps.laboratories.models import Laboratory
from apps.projects.models import Project
from apps.results.models import Result
from apps.news.models import News


def home(request):
    context = {
        'banners': Banner.objects.filter(is_active=True),
        'about': AboutCenter.objects.first(),
        'directions': ResearchDirection.objects.filter(is_active=True)[:6],
        'laboratories': Laboratory.objects.filter(is_active=True)[:6],
        'grants': Project.objects.filter(status='active')[:4],
        'results': Result.objects.all()[:4],
        'news_list': News.objects.filter(is_published=True)[:3],
    }
    return render(request, 'core/home.html', context)


def contact(request):
    contact_info = ContactInfo.objects.first()
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            subject=request.POST.get('subject', ''),
            message=request.POST.get('message', ''),
        )
        djmessages.success(request, "Xabaringiz muvaffaqiyatli yuborildi!")
        return redirect('contact')
    return render(request, 'core/contact.html', {'contact_info': contact_info})
