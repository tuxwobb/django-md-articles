from django.test import TestCase, override_settings
import tempfile
from pathlib import Path


class ArticleTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        Path(self.tmp.name, 'hello.md').write_text('# Ahoj\n\nText **tučně**', encoding='utf-8')
        Path(self.tmp.name, 'navody', 'django').mkdir(parents=True)
        Path(self.tmp.name, 'navody', 'django', 'start.md').write_text('# Start', encoding='utf-8')
        self.override = override_settings(ARTICLES_DIR=self.tmp.name)
        self.override.enable()

    def tearDown(self):
        self.override.disable()
        self.tmp.cleanup()

    def test_index_lists_article(self):
        r = self.client.get('/')
        self.assertContains(r, 'Ahoj')

    def test_detail_renders_markdown(self):
        r = self.client.get('/hello/')
        self.assertContains(r, '<strong>tučně</strong>', html=True)

    def test_missing_is_404(self):
        self.assertEqual(self.client.get('/nope/').status_code, 404)

    def test_nested_article(self):
        self.assertContains(self.client.get('/'), 'navody/django')
        self.assertContains(self.client.get('/navody/django/start/'), 'Start')

    def test_path_traversal_is_404(self):
        Path(self.tmp.name, '..', 'secret.md').resolve().write_text('# Tajne')
        try:
            self.assertEqual(self.client.get('/../secret/').status_code, 404)
            self.assertEqual(self.client.get('/navody/..%2F..%2Fsecret/').status_code, 404)
        finally:
            Path(self.tmp.name, '..', 'secret.md').resolve().unlink()

    def test_mermaid_block_loads_script(self):
        Path(self.tmp.name, 'diagram.md').write_text('# D\n\n```mermaid\ngraph TD; A-->B;\n```\n', encoding='utf-8')
        r = self.client.get('/diagram/')
        self.assertContains(r, 'language-mermaid')
        self.assertContains(r, 'mermaid.min.js')
        self.assertNotContains(self.client.get('/hello/'), 'mermaid.min.js')

    def test_mermaid_case_insensitive(self):
        Path(self.tmp.name, 'd2.md').write_text('```Mermaid\ngraph TD; A-->B;\n```\n', encoding='utf-8')
        self.assertContains(self.client.get('/d2/'), 'mermaid.min.js')
