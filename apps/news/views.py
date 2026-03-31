from django.shortcuts import render, get_object_or_404
from .models import News

def news_list(request):
    qs = News.objects.filter(is_published=True)
    cat = request.GET.get('category')
    if cat:
        qs = qs.filter(category=cat)
    return render(request, 'news/list.html', {'news_list': qs, 'selected_category': cat})

def news_detail(request, slug):
    article = get_object_or_404(News, slug=slug, is_published=True)
    article.views += 1
    article.save(update_fields=['views'])
    return render(request, 'news/detail.html', {'article': article})
