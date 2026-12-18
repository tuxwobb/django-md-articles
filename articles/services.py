import datetime
import re
from dataclasses import dataclass
from pathlib import Path

import markdown
from django.conf import settings

SLUG_PART_RE = re.compile(r'^[\w-]+$')


@dataclass
class Article:
    slug: str  # cesta bez přípony, např. "navody/instalace"
    title: str
    date: datetime.datetime
    html: str = ''
    folder: str = ''
    has_mermaid: bool = False


def _title(text, fallback):
    m = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
    return m.group(1).strip() if m else fallback


def _build(path, root, with_html=False):
    text = path.read_text(encoding='utf-8')
    rel = path.relative_to(root).with_suffix('')
    article = Article(
        slug=rel.as_posix(),
        folder=rel.parent.as_posix() if rel.parent != Path('.') else '',
        title=_title(text, path.stem.replace('-', ' ').capitalize()),
        date=datetime.datetime.fromtimestamp(path.stat().st_mtime),
    )
    if with_html:
        article.html = markdown.markdown(
            text, extensions=['fenced_code', 'tables', 'toc', 'codehilite'],
            extension_configs={'codehilite': {'use_pygments': False}},
        )
        article.has_mermaid = 'language-mermaid' in article.html.lower()
    return article


def list_articles():
    root = Path(settings.ARTICLES_DIR)
    files = (
        f for f in root.rglob('*.md')
        if not any(part.startswith('.') for part in f.relative_to(root).parts)
    )
    articles = [_build(f, root) for f in files]
    return sorted(articles, key=lambda a: a.date, reverse=True)


def grouped_articles():
    """Vrací [(složka, [články])]; kořenová složka ('') je první, ostatní abecedně."""
    groups = {}
    for article in list_articles():
        groups.setdefault(article.folder, []).append(article)
    return sorted(groups.items(), key=lambda g: (g[0] != '', g[0].lower()))


def get_article(slug):
    parts = slug.split('/')
    if not all(SLUG_PART_RE.match(p) for p in parts):
        return None
    root = Path(settings.ARTICLES_DIR).resolve()
    path = (root / f'{slug}.md').resolve()
    if not path.is_relative_to(root) or not path.is_file():
        return None
    return _build(path, root, with_html=True)
