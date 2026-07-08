from django.shortcuts import render, get_object_or_404

from .models import Article


def news_list(request):
    articles = Article.objects.all()
    return render(request, 'news/index.html', {'articles': articles})


def news_detail(request, news_id):
    article = get_object_or_404(Article, pk=news_id)
    return render(request, 'news/article.html', {'article': article})