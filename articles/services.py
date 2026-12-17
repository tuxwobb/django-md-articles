import datetime
import re
from dataclasses import dataclass
from pathlib import Path

import markdown
from django.conf import settings

SLUG_RE = re.compile(r'^[\w-]+$')


@dataclass
class Article:
    slug: str
    title: str
    date: datetime.datetime
    html: str = ''


def _title(text, fallback):
    m = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
    return m.group(1).strip() if m else fallback


def _build(path, with_html=False):
    text = path.read_text(encoding='utf-8')
    article = Article(
        slug=path.stem,
        title=_title(text, path.stem.replace('-', ' ').capitalize()),
        date=datetime.datetime.fromtimestamp(path.stat().st_mtime),
    )
    if with_html:
        article.html = markdown.markdown(
            text, extensions=['fenced_code', 'tables', 'toc', 'codehilite']
        )
    return article


def list_articles():
    files = Path(settings.ARTICLES_DIR).glob('*.md')
    articles = [_build(f) for f in files]
    return sorted(articles, key=lambda a: a.date, reverse=True)


def get_article(slug):
    if not SLUG_RE.match(slug):
        return None
    path = Path(settings.ARTICLES_DIR) / f'{slug}.md'
    return _build(path, with_html=True) if path.is_file() else None
