from django.test import TestCase, override_settings
import tempfile
from pathlib import Path


class ArticleTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        Path(self.tmp.name, 'hello.md').write_text('# Ahoj\n\nText **tučně**', encoding='utf-8')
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
