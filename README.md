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

## Podman / Docker

```bash
export DJANGO_SECRET_KEY="$(openssl rand -hex 32)"
podman compose up -d --build     # nebo: podman-compose up -d --build
```

Aplikace poběží na http://localhost:8000/. Složka `content/` je do kontejneru připojena,
takže nové `.md` soubory se zobrazí bez restartu. Host nastavíte přes `DJANGO_ALLOWED_HOSTS`.

## Přidání článku

Vložte soubor `nazev-clanku.md` do složky `content/` nebo do libovolné (i vnořené) podsložky,
např. `content/navody/django/start.md` → adresa `/navody/django/start/`. Na úvodní stránce jsou
články seskupené podle složek; složky a soubory začínající tečkou se ignorují. Adresa článku je jméno souboru,
titulek se bere z prvního nadpisu `# ...`. Články jsou řazeny podle data změny souboru.

## Konfigurace (proměnné prostředí)

`DJANGO_SECRET_KEY`, `DJANGO_DEBUG` (`1`/`0`), `DJANGO_ALLOWED_HOSTS` (čárkou oddělené).

## Frontend

Vzhled zajišťuje Bootstrap 5.3.3, vendorovaný v `articles/static/articles/` (funguje i offline).

## Mermaid diagramy

Bloky ```` ```mermaid ```` v Markdownu se na stránce vykreslí jako diagram (Mermaid 11, vendorovaný
v `articles/static/articles/`; načítá se jen u článků, které diagram obsahují).

## Testy

```bash
python manage.py test
```
