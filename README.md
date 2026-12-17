# django-md-articles

Jednoduchá Django aplikace, která zobrazuje Markdown soubory ze složky `content/` jako webové stránky.

## Spuštění

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Otevřete http://127.0.0.1:8000/.

## Přidání článku

Vložte soubor `nazev-clanku.md` do složky `content/`. Adresa článku je jméno souboru,
titulek se bere z prvního nadpisu `# ...`. Články jsou řazeny podle data změny souboru.

## Konfigurace (proměnné prostředí)

`DJANGO_SECRET_KEY`, `DJANGO_DEBUG` (`1`/`0`), `DJANGO_ALLOWED_HOSTS` (čárkou oddělené).

## Testy

```bash
python manage.py test
```
