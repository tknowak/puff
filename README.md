# PUFF! – Poznań Ultimate Fun Frisbee (Strona internetowa)

Oficjalna, dwujęzyczna (**PL / EN**) strona informacyjna drużyny **Poznań Ultimate Fun Frisbee (PUFF)**.
Projekt nie wymaga żadnych zewnętrznych bibliotek ani `npm install` – działa jako czysty, błyskawiczny statyczny HTML/CSS/JS z lekkim generatorem w standardowym Pythonie 3.

## Szybki podgląd lokalny

W katalogu projektu uruchom wbudowany serwer HTTP Pythona:

```bash
python3 -m http.server 8000
```

Następnie otwórz w przeglądarce:
- Wersja polska: `http://localhost:8000/`
- Wersja angielska: `http://localhost:8000/en/`

## Jak zmienić grafik treningów lub wkleić link do Discorda?

1. Otwórz plik [`data/site-content.json`](data/site-content.json).
2. Aby podpiąć bezpośredni link z zaproszeniem na serwer Discord (`PUFF - Poznań Ultimate Fun Frisbee`), wpisz go w polu `"discordInviteUrl"` (np. `"https://discord.gg/twoj-kod"`):
   - Gdy pole jest puste (`""`), kliknięcie przycisku Discorda wyświetla pomocne okienko z nazwą serwera do skopiowania i szybkimi przyciskami do napisania DM na Instagramie/Facebooku.
   - Gdy wkleisz tam link `https://discord.gg/...`, wszystkie przyciski Discorda na stronie automatycznie kierują prosto na serwer!
3. W sekcji `"trainings"` możesz zmienić dni, godziny, adresy lub przełączyć `"activeSeason"` (`"auto"` automatycznie podświetla halę od października do marca, a Cytadelę od kwietnia do września; możesz też wymusić `"winter"` lub `"summer"`).
4. Po zapisaniu zmian wygeneruj zaktualizowane pliki HTML jedną komendą:

```bash
python3 scripts/build.py
```

*(Jeśli używacie GitHub Pages z dołączonym workflow `.github/workflows/deploy.yml`, wystarczy zedytować `data/site-content.json` prosto w przeglądarce na GitHubie – strona przebuduje się i opublikuje automatycznie!).*

## Struktura katalogów

- `index.html` – wygenerowana strona główna (PL)
- `en/index.html` – wygenerowana wersja angielska (EN)
- `data/site-content.json` – centralna konfiguracja linków, treningów i podpisów galerii
- `scripts/build.py` – generator statycznego HTML (czysty Python 3, zero zależności)
- `assets/brand/` – logo „Kozowca”, favicon, wizualizacje koszulek oraz tło z mapą Poznania
- `assets/fonts/` – oficjalne fonty klubowe (`Titillium Web`, `Colleged`, `JI Chubby Caps`)
- `assets/photos/` – wyselekcjonowane zdjęcia z Cytadeli, hali UP oraz turniejów
- `assets/css/styles.css` i `assets/js/main.js` – style oraz interakcje (galeria, lightbox, przełącznik koszulek, menu mobilne)
- `materials/` – surowe archiwa ZIP z Google Drive (**zignorowane w `.gitignore`**, nie trafiają do repozytorium ani na serwer)
