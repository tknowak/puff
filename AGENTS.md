# PUFF – Poznań Ultimate Fun Frisbee (Instrukcje dla Agenta / Antigravity)

Ten projekt to dwujęzyczna (**PL / EN**), statyczna strona informacyjna drużyny **Poznań Ultimate Fun Frisbee (PUFF)**.

## Architektura i złota zasada edycji
- **Nie edytuj bezpośrednio wygenerowanych plików `index.html` oraz `en/index.html`**, ponieważ są one nadpisywane przez generator.
- **Dane, linki, grafik treningów i galeria:** znajdują się w [`data/site-content.json`](data/site-content.json).
- **Teksty sekcji (PL i EN) oraz szablon HTML/SVG:** znajdują się w [`scripts/build.py`](scripts/build.py).
- **Wygląd, kolory, typografia i responsywność:** znajdują się w [`assets/css/styles.css`](assets/css/styles.css) (zmienne kolorystyczne `:root` na górze pliku).
- **Interakcje JS (lightbox, filtry galerii, przełącznik koszulek, menu mobilne):** [`assets/js/main.js`](assets/js/main.js).

Po każdej zmianie w `data/site-content.json` lub `scripts/build.py` **zawsze uruchom**:
```bash
python3 scripts/build.py
```
aby zsynchronizować obie wersje językowe (`index.html` oraz `en/index.html`).

## Zasoby graficzne (dla grafików)
- `assets/brand/` – logo „Kozowca” (`puff-logo.png`, `puff-logo-full.svg`), `favicon.svg`, wizualizacje koszulek (`jersey-blue.png`, `jersey-white.png`) oraz tło z mapą ulic Poznania (`poznan-map-bg.png`).
- `assets/photos/` – zoptymalizowane zdjęcia WWW używane w Hero, sekcji treningów i galerii. Dodając nowe zdjęcie do galerii, wrzuć je do `assets/photos/` (najlepiej JPG/WebP poniżej 800 KB) i dopisz pozycję w tablicy `"gallery"` w `data/site-content.json` (z podpisem `pl` i `en` oraz kategorią: `cytadela`, `hala` lub `ekipa`).
- `assets/fonts/` – oficjalne fonty drużyny (`Titillium Web`, `Colleged`, `JI Chubby Caps`). Uwaga: do tekstów zawierających polskie znaki diakrytyczne używaj `Titillium Web` (font `Colleged` nie posiada polskich znaków `Ł`, `Ń`, `Ą` itd.).
- `materials/` – surowe archiwum ZIP z Google Drive (18 GB). Nigdy nie dodawaj plików z `materials/` do Gita ani nie publikuj wewnętrznych arkuszy rozliczeniowych.

## Podgląd lokalny
```bash
python3 -m http.server 8123
```
Podgląd dostępny pod `http://localhost:8123/` (PL) oraz `http://localhost:8123/en/` (EN).
