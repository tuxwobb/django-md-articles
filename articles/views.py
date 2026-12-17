from django.http import Http404
from django.shortcuts import render

from . import services


def index(request):
    return render(request, 'articles/index.html', {'groups': services.grouped_articles()})


def detail(request, slug):
    article = services.get_article(slug)
    if article is None:
        raise Http404('Článek nenalezen')
    return render(request, 'articles/detail.html', {'article': article})
