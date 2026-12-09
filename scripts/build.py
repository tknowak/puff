#!/usr/bin/env python3
"""
Static Site Generator for PUFF – Poznań Ultimate Fun Frisbee.
Zero external dependencies (Python 3 standard library only).

Reads `data/site-content.json` and generates:
  - `index.html`    (Polish – default language)
  - `en/index.html` (English – full bilingual page for expats & international players)
"""

import html
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "data" / "site-content.json"

ICONS = {
    "discord": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.317 4.37a19.791 19.791 0 0 0-4.885-1.515.074.074 0 0 0-.079.037c-.21.375-.444.864-.608 1.25a18.27 18.27 0 0 0-5.487 0 12.64 12.64 0 0 0-.617-1.25.077.077 0 0 0-.079-.037A19.736 19.736 0 0 0 3.677 4.37a.07.07 0 0 0-.032.027C.533 9.046-.32 13.58.099 18.057a.082.082 0 0 0 .031.057 19.9 19.9 0 0 0 5.993 3.03.078.078 0 0 0 .084-.028c.462-.63.874-1.295 1.226-1.994.021-.041.001-.09-.041-.106a13.107 13.107 0 0 1-1.872-.892.077.077 0 0 1-.008-.128 10.2 10.2 0 0 0 .372-.292.074.074 0 0 1 .077-.01c3.928 1.793 8.18 1.793 12.061 0a.074.074 0 0 1 .078.01c.12.098.246.198.373.292a.077.077 0 0 1-.006.127 12.299 12.299 0 0 1-1.873.892.077.077 0 0 0-.041.107c.36.698.772 1.362 1.225 1.993a.076.076 0 0 0 .084.028 19.839 19.839 0 0 0 6.002-3.03.077.077 0 0 0 .032-.054c.5-5.177-.838-9.674-3.549-13.66a.061.061 0 0 0-.031-.028zM8.02 15.33c-1.183 0-2.157-1.085-2.157-2.419 0-1.333.956-2.419 2.157-2.419 1.21 0 2.176 1.096 2.157 2.42 0 1.333-.956 2.418-2.157 2.418zm7.975 0c-1.183 0-2.157-1.085-2.157-2.419 0-1.333.955-2.419 2.157-2.419 1.21 0 2.176 1.096 2.157 2.42 0 1.333-.946 2.418-2.157 2.418z"/></svg>',
    "instagram": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>',
    "facebook": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.878v-6.987h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.988C18.343 21.128 22 16.991 22 12z"/></svg>',
    "clock": '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "pin": '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "bag": '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
    "spark": '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "disc": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="12" rx="10" ry="5" transform="rotate(-18 12 12)"/><ellipse cx="12" cy="12" rx="6" ry="2.6" transform="rotate(-18 12 12)"/></svg>',
    "bolt": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    "heart": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>',
    "users": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "menu": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
    "chevron": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>',
    "globe": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1559d6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
}

TRANSLATIONS = {
    "pl": {
        "lang": "pl",
        "meta_title": "PUFF – Poznań Ultimate Fun Frisbee | Otwarte treningi w Poznaniu",
        "meta_desc": "Poznań Ultimate Fun Frisbee (PUFF) – rekreacyjna drużyna ultimate frisbee w Poznaniu. Pierwszy trening za darmo! Gramy cały rok: Park Cytadela oraz Hala UP (ul. Dojazd 7). Dołącz na Discorda!",
        "og_locale": "pl_PL",
        "skip_link": "Przejdź do treści głównej",
        "brand_sub": "Poznań Ultimate Fun Frisbee",
        "nav": [
            ("#o-nas", "O nas"),
            ("#ultimate", "Czym jest Ultimate?"),
            ("#treningi", "Treningi"),
            ("#galeria", "Galeria"),
            ("#faq", "FAQ"),
            ("#kontakt", "Dołącz"),
        ],
        "nav_cta": "Pierwszy trening",
        "menu_aria": "Otwórz menu nawigacji",
        "hero_badge": "NO RISK • NO FUN • POZNAŃ",
        "hero_h1": 'Latający dysk, zero sędziów i <span class="highlight">100% dobrej zabawy</span> w Poznaniu',
        "hero_lead": "Jesteśmy PUFF – otwartą, rekreacyjną drużyną Ultimate Frisbee. Nieważne, czy masz za sobą turnieje, czy nigdy nie trzymałeś/aś dysku w dłoni – wpadnij na trening, poznaj ludzi i zakochaj się w najbardziej fair-play sporcie świata!",
        "hero_cta_primary": "Sprawdź kiedy gramy",
        "hero_cta_discord": "Dołącz na Discorda",
        "hero_perks": [
            "Pierwszy trening za darmo",
            "Od zera – wszystkiego nauczymy",
            "Składy koedukacyjne (Mixed)",
            "English-friendly team",
        ],
        "hero_free_tag": "1. trening 0 zł!",
        "hero_photo_alt": "Drużyna Poznań Ultimate Fun Frisbee na Polanie pod Dzwonem Pokoju w Parku Cytadela",
        "hero_photo_caption": "Park Cytadela – Polana pod Dzwonem Pokoju",
        "hero_photo_tag": "Poznań",

        "about_id": "o-nas",
        "about_badge": "Kim jest PUFF?",
        "about_h2": "Więcej niż trening – ekipa z Funem w nazwie",
        "about_sub": "Stawiamy na ruch, śmiech, naukę od podstaw i świetną atmosferę na boisku oraz poza nim.",
        "about_p1": "<strong>Poznań Ultimate Fun Frisbee (PUFF)</strong> powstało z paczki znajomych (zaczęło się od wspólnych wypadów na gokarty i rzucania dyskiem w parku!), a z czasem przerodziło się w najbardziej otwartą frisbee-społeczność w Poznaniu.",
        "about_p2": "W odróżnieniu od klubów nastawionych wyłącznie na wyczynową ligę, u nas priorytetem jest <strong>radość z gry, progres bez spiny i integracja</strong>. Regularnie trenujemy w Poznaniu przez cały rok, organizujemy pikniki pod Dzwonem Pokoju i jeździmy razem na turnieje funowe oraz plażowe w całej Polsce (m.in. <em>Pomeranian</em>, <em>Lagoon</em>, <em>Dragon Cup</em> czy <em>Dopiewo</em>).",
        "intl_title": "We speak English! International players welcome",
        "intl_text": "Na naszych treningach regularnie grają osoby anglojęzyczne mieszkające lub studiujące w Poznaniu. Wszystkie ćwiczenia i zasady chętnie tłumaczymy po angielsku.",
        "stats": [
            ("CAŁY ROK", "Lato Cytadela / Zima Hala"),
            ("0 ZŁ", "Pierwsze wejście dla nowych"),
            ("100% FUN", "Zero sędziów, czysty Spirit"),
        ],
        "jersey_title": "Nasze barwy: Kozowca & Mapa Poznania",
        "jersey_blue_btn": "Niebieska (Mapa)",
        "jersey_white_btn": "Biała",
        "jersey_blue_alt": "Oficjalna niebieska koszulka meczowa PUFF z mapą ulic Poznania i logo Kozowcy",
        "jersey_white_alt": "Oficjalna biała koszulka meczowa PUFF z logo Kozowcy",
        "jersey_note": "Na naszych koszulkach nosimy puszystą poznańską „Kozowcę”, siatkę ulic Poznania (z Cytadelą w samym sercu!) i hasło <strong>NO RISK – NO FUN</strong>. Na swój trening zabierz po prostu dowolną jasną i ciemną koszulkę!",

        "ult_id": "ultimate",
        "ult_badge": "Zasady w 60 sekund",
        "ult_h2": "Czym właściwie jest Ultimate Frisbee?",
        "ult_sub": "Połączenie dynamiki koszykówki, podań z futbolu amerykańskiego i bezwarunkowego fair play.",
        "rules": [
            ("disc", "Złap w strefie = punkt", "Dwie drużyny podają sobie dysk. Z dyskiem w ręku nie wolno biegać (masz 10 sekund na podanie). Punkt zdobywasz, gdy złapiesz dysk w strefie punktowej (endzone) rywala."),
            ("bolt", "Dynamika bez kontaktu", "Ultimate to sport bezkontaktowy. Każde przechwyt, zbicie dysku lub niecelne podanie oznacza natychmiastową zmianę posiadania – akcja toczy się bez przestojów!"),
            ("heart", "Spirit of the Game", "To jedyny tak dynamiczny sport drużynowy bez sędziów – nawet na Mistrzostwach Świata! Wszelkie sporne sytuacje gracze rozwiązują sami na boisku z szacunkiem i uśmiechem."),
            ("users", "Gramy Mixed – razem", "Kobiety i mężczyźni trenują i grają wspólnie na jednym boisku. Liczy się spryt, współpraca, dobre ustawienie i komunikacja, a nie tylko siła fizyczna."),
        ],
        "pitch_title": "Boisko w pigułce (i nasze „Force na Dzwon!”)",
        "pitch_desc": "Grasz do przodu podaniami, ścinasz na wolne pole i bronisz strefy. Na Cytadeli często usłyszysz nasz lokalny okrzyk taktyczny <em>„Force na Dzwon!”</em> – czyli ustawienie obrony w stronę Dzwonu Pokoju.",
        "pitch_labels": ("STREFA (ENDZONE)", "POLE GRY – PODANIA & ŚCIĘCIA", "STREFA (ENDZONE)", "18 m", "64 m (Hala: 5 na 5 / Trawa: 7 na 7)", "18 m", "+1 PKT!"),

        "train_id": "treningi",
        "train_badge": "Grafik i lokalizacje",
        "train_h2": "Gdzie i kiedy trenujemy?",
        "train_sub": "Gramy przez okrągły rok niezależnie od pogody. Wybierz aktualny sezon i wpadnij przybić piątkę!",
        "season_active_pill": "Aktualny sezon – gramy tutaj!",
        "season_standby_pill": "Druga część roku",
        "steps_title": "Jak wpaść na pierwszy trening? 3 proste kroki:",
        "steps": [
            ("Daj nam znać na Discordzie (lub IG/FB)", "Używamy Discorda do potwierdzania obecności na treningach – napisz śmiało, przywitamy Cię i podpowiemy jak trafić do szatni lub na polanę."),
            ("Spakuj strój, wodę i 2 koszulki", "Weź wygodne buty (czyste halówki na halę lub biegówki/korki na trawę), wodę oraz jasną i ciemną koszulkę do podziału na składy. Dyski mamy!"),
            ("Wejdź na boisko (1. raz za darmo!)", "Na początku pokażemy Ci podstawowe rzuty (backhand i forehand), wytłumaczymy zasady i od razu zagrasz swój pierwszy mecz z ekipą."),
        ],

        "gal_id": "galeria",
        "gal_badge": "Atmosfera PUFF",
        "gal_h2": "Zobacz jak bawimy się z dyskiem",
        "gal_sub": "Kadry z poznańskiej Cytadeli, treningów na hali, turniejów plażowych i wspólnych wyjść.",
        "filters": [
            ("all", "Wszystkie"),
            ("cytadela", "Cytadela (Plener)"),
            ("hala", "Hala"),
            ("ekipa", "Turnieje i Ekipa"),
        ],
        "lightbox_close": "Zamknij podgląd",
        "lightbox_prev": "Poprzednie zdjęcie",
        "lightbox_next": "Następne zdjęcie",

        "faq_id": "faq",
        "faq_badge": "Zero stresu na starcie",
        "faq_h2": "Najczęstsze pytania przed pierwszym treningiem",
        "faq_sub": "Wszystko, co warto wiedzieć zanim pierwszy raz złapiesz dysk z PUFF-em.",
        "faqs": [
            ("Nigdy wcześniej nie rzucałem/am frisbee. Czy sobie poradzę?",
             "Zdecydowanie tak! Większość osób przychodzi do nas zupełnie od zera. Profesjonalny dysk do ultimate (175 g) lata o wiele stabilniej i przyjemniej niż plażowe zabawki – już po kilkunastu minutach z naszymi wskazówkami poślesz swoje pierwsze celne podania."),
            ("Ile kosztują treningi?",
             "Twój pierwszy trening jest zawsze całkowicie darmowy – przychodzisz i sprawdzasz bez zobowiązań, czy ten sport Ci się podoba. Latem gra w plenerze na Cytadeli nic nie kosztuje, a w sezonie jesienno-zimowym robimy uczciwą koleżeńską zrzutkę wyłącznie na pokrycie wynajmu hali UP."),
            ("Jak zapisać się na najbliższy trening?",
             "Naszym głównym centrum dowodzenia jest Discord (serwer: PUFF - Poznań Ultimate Fun Frisbee) – tam odklikujemy obecność na najbliższy wtorek lub środę i umawiamy wspólne podwózki autem. Jeśli nie masz jeszcze linku do naszego Discorda, napisz krótką wiadomość na naszym Instagramie lub Facebooku, a od razu wyślemy zaproszenie!"),
            ("Co dokładnie muszę ze sobą zabrać?",
             "Wygodny strój sportowy, butelkę wody, dwie koszulki na zmianę (jedną białą/jasną i jedną ciemną – dzięki temu szybko dzielimy składy do meczu) oraz odpowiednie obuwie: na halę przy ul. Dojazd 7 czyste buty halowe niebrudzące parkietu, a na Cytadelę zwykłe buty sportowe lub korki/turfy."),
            ("Czy muszę mieć świetną kondycję albo przychodzić co tydzień?",
             "Nie ma żadnego obowiązku obecności ani testów wydolnościowych! Gramy ze zmianami po każdym punkcie, więc każdy biega tyle, na ile ma siłę i ochotę. Przychodzisz wtedy, kiedy pozwala Ci czas."),
            ("Czy osoby mówiące tylko po angielsku odnajdą się na treningu?",
             "Oczywiście! Regularnie trenują z nami osoby anglojęzyczne (studenci, ekspaci mieszkający w Poznaniu). Bez problemu dogadujemy się po angielsku zarówno na boisku, jak i na Discordzie."),
        ],

        "contact_id": "kontakt",
        "contact_badge": "Dołącz do nas",
        "contact_h2": "Złap z nami kontakt i wpadaj na boisko!",
        "contact_sub": "Nie używamy zakurzonych skrzynek mailowych – najłatwiej złapiesz nas na Discordzie oraz przez wiadomość na Instagramie lub Facebooku.",
        "discord_badge": "Główny kanał drużyny",
        "discord_h3": "Discord PUFF",
        "discord_p": "Tu tętni życie drużyny! Na Discordzie potwierdzamy obecność na treningach, wrzucamy pinezki, organizujemy podwózki na halę i wyjazdy na turnieje.",
        "discord_server_label": "Serwer:",
        "discord_btn": "Dołącz na Discorda PUFF",
        "ig_h3": "Instagram",
        "ig_p": "Zdjęcia z treningów, relacje z turniejów funowych i najszybszy sposób na krótką wiadomość DM (np. po link na Discorda!).",
        "ig_btn": "Napisz na Instagramie",
        "fb_h3": "Facebook",
        "fb_p": "Nasz profil i wydarzenia treningowe na Facebooku – tu też zawsze odpowiemy na Twoją wiadomość na Messengerze.",
        "fb_btn": "Odwiedź nas na Facebooku",

        "modal_title": "Dołącz na nasz serwer Discord!",
        "modal_desc": "Cała bieżąca komunikacja i zapisy na treningi odbywają się na naszym serwerze Discord. Skopiuj nazwę serwera lub napisz do nas krótkie „Hej!” na Instagramie albo Facebooku, a prześlemy Ci świeży link z zaproszeniem:",
        "modal_copy": "Kopiuj nazwę",
        "modal_copied": "Skopiowano!",
        "modal_ig_cta": "Poproś o link na IG",
        "modal_fb_cta": "Napisz na FB",

        "footer_rights": "Poznań Ultimate Fun Frisbee (PUFF). Do zobaczenia pod Dzwonem Pokoju i na hali!",
    },

    "en": {
        "lang": "en",
        "meta_title": "PUFF – Poznań Ultimate Fun Frisbee | Open Ultimate Trainings in Poznań",
        "meta_desc": "Poznań Ultimate Fun Frisbee (PUFF) – friendly, English-speaking recreational ultimate frisbee team in Poznań, Poland. First session FREE! Year-round trainings at Cytadela Park & UP Sports Hall.",
        "og_locale": "en_US",
        "skip_link": "Skip to main content",
        "brand_sub": "Poznań Ultimate Fun Frisbee",
        "nav": [
            ("#about", "About Us"),
            ("#ultimate", "What is Ultimate?"),
            ("#trainings", "Trainings"),
            ("#gallery", "Gallery"),
            ("#faq", "FAQ"),
            ("#contact", "Join Us"),
        ],
        "nav_cta": "First Training",
        "menu_aria": "Open navigation menu",
        "hero_badge": "NO RISK • NO FUN • POZNAŃ",
        "hero_h1": 'Flying disc, zero referees, and <span class="highlight">100% pure fun</span> in Poznań',
        "hero_lead": "Welcome to PUFF – Poznań's friendliest recreational Ultimate Frisbee community! Whether you've played tournaments before or never thrown a disc in your life, come play with us, meet great people, and enjoy an English-friendly sport built on fair play.",
        "hero_cta_primary": "See training schedule",
        "hero_cta_discord": "Join our Discord",
        "hero_perks": [
            "First session is 100% FREE",
            "Complete beginners welcome",
            "Mixed-gender & inclusive",
            "English-speaking players at trainings",
        ],
        "hero_free_tag": "1st session FREE!",
        "hero_photo_alt": "Poznań Ultimate Fun Frisbee team at the Peace Bell meadow in Cytadela Park",
        "hero_photo_caption": "Cytadela Park – Peace Bell Meadow",
        "hero_photo_tag": "Poznań",

        "about_id": "about",
        "about_badge": "Who is PUFF?",
        "about_h2": "More than a workout – a community with Fun in its name",
        "about_sub": "We play for joy, fitness, great throws, and an open, welcoming vibe on and off the field.",
        "about_p1": "<strong>Poznań Ultimate Fun Frisbee (PUFF)</strong> started among friends (originally bonding over go-kart meetups and tossing a disc in the park!) and grew into Poznań's go-to recreational ultimate frisbee squad.",
        "about_p2": "Unlike strictly competitive league clubs, our top priority is <strong>having fun, learning together without pressure, and building friendships</strong>. We train year-round in Poznań, host sunny frisbee picnics at Cytadela, and travel together to fun & beach tournaments across Poland (<em>Pomeranian</em>, <em>Lagoon</em>, <em>Dragon Cup</em>, <em>Dopiewo</em>).",
        "intl_title": "Expats & Erasmus students – you'll feel right at home!",
        "intl_text": "We regularly have international, English-only players at our practices. Drills, rules, and game calls are happily explained in English.",
        "stats": [
            ("ALL YEAR", "Cytadela Summer / Indoor Winter"),
            ("FREE", "First training for newcomers"),
            ("100% FUN", "Self-officiated Spirit of the Game"),
        ],
        "jersey_title": "Our Colors: The 'Kozowca' & Poznań Street Map",
        "jersey_blue_btn": "Blue (Poznań Map)",
        "jersey_white_btn": "White",
        "jersey_blue_alt": "Official PUFF blue jersey featuring Poznań street map background and Kozowca mascot",
        "jersey_white_alt": "Official PUFF white jersey featuring the Kozowca mascot",
        "jersey_note": "Our jerseys feature our fluffy Poznań goat-sheep mascot ('Kozowca'), Poznań's street map (with Cytadela Park right in the center!), and our motto <strong>NO RISK – NO FUN</strong>. For practice, just bring any light and dark T-shirt!",

        "ult_id": "ultimate",
        "ult_badge": "Rules in 60 seconds",
        "ult_h2": "What is Ultimate Frisbee?",
        "ult_sub": "Fast-paced like basketball, endzones like American football, and unmatched fair play.",
        "rules": [
            ("disc", "Catch in the Endzone = 1 pt", "Two teams pass the disc upfield. You can't run while holding the disc (you pivot and have 10 seconds to throw). Catching a pass in the opponent's endzone scores a point!"),
            ("bolt", "Non-contact & Continuous", "Ultimate is strictly non-contact. Any drop, interception, or out-of-bounds pass is an immediate turnover – keeping the game fast, fluid, and exciting."),
            ("heart", "Spirit of the Game", "Even at World Championships, Ultimate is played without referees! Players make their own calls honestly and resolve any dispute respectfully on the field."),
            ("users", "Mixed & Open to Everyone", "Men and women play side-by-side on the same pitch. Smart cuts, teamwork, and communication matter way more than raw athleticism."),
        ],
        "pitch_title": "The Pitch at a Glance (and our 'Force Peace Bell!')",
        "pitch_desc": "Pass upfield, cut into open space, and defend your endzone. At Cytadela Park you'll hear our signature Poznań defense call <em>'Force na Dzwon!'</em> – forcing the thrower toward the Peace Bell tower.",
        "pitch_labels": ("ENDZONE", "PLAYING FIELD – PASSES & CUTS", "ENDZONE", "18 m", "64 m (Indoor: 5v5 / Grass: 7v7)", "18 m", "+1 PT!"),

        "train_id": "trainings",
        "train_badge": "Schedule & Locations",
        "train_h2": "Where & When We Play",
        "train_sub": "We play 12 months a year in Poznań. Check the current season below and come join us!",
        "season_active_pill": "Current season – playing here!",
        "season_standby_pill": "Off-season venue",
        "steps_title": "How to join your first session in 3 easy steps:",
        "steps": [
            ("Say hi on Discord (or DM us on IG/FB)", "Discord is our main hub for attendance polls and ride-sharing. Drop us a message so we can welcome you and share exact entrance directions."),
            ("Pack sportswear, water & 2 T-shirts", "Bring comfortable shoes (clean non-marking indoor shoes for the hall, or running shoes/cleats for Cytadela), water, plus 1 light & 1 dark shirt. We provide all discs!"),
            ("Hit the field (1st session is FREE!)", "We'll teach you the basic throws (backhand & forehand), walk you through the rules in English, and get you playing real points right away."),
        ],

        "gal_id": "gallery",
        "gal_badge": "PUFF Vibe",
        "gal_h2": "See PUFF in Action",
        "gal_sub": "Moments from Cytadela Park, winter indoor sessions, beach tournaments, and Poznań hangouts.",
        "filters": [
            ("all", "All Photos"),
            ("cytadela", "Cytadela (Outdoor)"),
            ("hala", "Indoor Hall"),
            ("ekipa", "Tournaments & Crew"),
        ],
        "lightbox_close": "Close preview",
        "lightbox_prev": "Previous photo",
        "lightbox_next": "Next photo",

        "faq_id": "faq",
        "faq_badge": "Beginner FAQ",
        "faq_h2": "Frequently Asked Questions",
        "faq_sub": "Everything you need to know before throwing your first disc with PUFF.",
        "faqs": [
            ("I've never thrown a frisbee properly before. Can I still come?",
             "100% yes! Many of our regulars started from scratch at PUFF. An official 175g Ultimate disc flies much smoother and straighter than cheap beach discs – within 15 minutes of friendly coaching you'll be completing crisp passes."),
            ("How much do trainings cost?",
             "Your first training is completely FREE so you can try Ultimate zero-risk. Outdoor summer sessions at Cytadela Park are completely free all season, while during the indoor winter season regulars split the UP sports hall rental cost fairly."),
            ("How do I sign up for the next training?",
             "Discord (server: PUFF - Poznań Ultimate Fun Frisbee) is where we coordinate weekly attendance and carpools. If you don't have our Discord invite link yet, just send us a quick DM on Instagram or Facebook and we'll send you an invite link right away!"),
            ("What gear should I bring?",
             "Sportswear, a bottle of water, two T-shirts (one white/light and one dark so we can balance teams easily), and proper footwear: clean non-marking indoor court shoes for Hala UP (ul. Dojazd 7), or running shoes/molded cleats for Cytadela grass."),
            ("Do I need top fitness or weekly commitment?",
             "Not at all! Substitutions happen after every single point, so you take breaks whenever you want. Come every week or drop in whenever your schedule allows."),
            ("I only speak English – is that okay?",
             "Absolutely! We regularly have English-speaking players at practice. Our team speaks English on the pitch and on Discord, so you'll feel welcome from minute one."),
        ],

        "contact_id": "contact",
        "contact_badge": "Join the Crew",
        "contact_h2": "Connect With PUFF & Come Play!",
        "contact_sub": "We don't use dusty email inboxes – Discord is our daily home, and you can always DM us on Instagram or Facebook.",
        "discord_badge": "Main Team Hub",
        "discord_h3": "PUFF Discord",
        "discord_p": "This is where our team lives! Weekly training sign-ups, map pins, carpools to the sports hall, tournament trips, and team chat all happen on Discord.",
        "discord_server_label": "Server:",
        "discord_btn": "Join PUFF on Discord",
        "ig_h3": "Instagram",
        "ig_p": "Training highlights, fun tournament stories, and the fastest place to shoot us a DM (e.g. to grab a fresh Discord invite!).",
        "ig_btn": "Message us on Instagram",
        "fb_h3": "Facebook",
        "fb_p": "Our Facebook page & training events – you can also message us anytime via Facebook Messenger.",
        "fb_btn": "Visit our Facebook",

        "modal_title": "Join our Discord server!",
        "modal_desc": "All weekly training check-ins and team chat happen on our Discord server. Copy the server name below or send us a quick 'Hi!' on Instagram or Facebook and we'll reply with a fresh invite link:",
        "modal_copy": "Copy name",
        "modal_copied": "Copied!",
        "modal_ig_cta": "Request link via IG",
        "modal_fb_cta": "Message on FB",

        "footer_rights": "Poznań Ultimate Fun Frisbee (PUFF). See you at Cytadela Park and indoors!",
    },
}


def render_pitch_svg(labels):
    ez1, mid, ez2, d1, d2, d3, score_lbl = [html.escape(x) for x in labels]
    return f"""<svg class="pitch-svg" viewBox="0 0 600 220" role="img" aria-label="Ultimate Frisbee Pitch Diagram">
  <defs>
    <linearGradient id="grassGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0f3478"/>
      <stop offset="18%" stop-color="#1559d6"/>
      <stop offset="18.1%" stop-color="#e8f4ff"/>
      <stop offset="81.9%" stop-color="#e8f4ff"/>
      <stop offset="82%" stop-color="#1559d6"/>
      <stop offset="100%" stop-color="#0f3478"/>
    </linearGradient>
  </defs>
  <rect x="6" y="10" width="588" height="175" rx="14" fill="url(#grassGrad)" stroke="#1559d6" stroke-width="3"/>
  <line x1="112" y1="10" x2="112" y2="185" stroke="#1559d6" stroke-width="2.5" stroke-dasharray="6 4"/>
  <line x1="488" y1="10" x2="488" y2="185" stroke="#1559d6" stroke-width="2.5" stroke-dasharray="6 4"/>
  <text x="58" y="98" fill="#ffffff" font-size="11" font-weight="800" text-anchor="middle" transform="rotate(-90 58 98)">{ez1}</text>
  <text x="568" y="98" fill="#ffffff" font-size="11" font-weight="800" text-anchor="middle" transform="rotate(90 568 98)">{ez2}</text>
  <text x="300" y="42" fill="#0e2248" font-size="12.5" font-weight="800" text-anchor="middle">{mid}</text>
  <path d="M 145 130 Q 230 66 325 98 T 514 82" fill="none" stroke="#169be6" stroke-width="3" stroke-dasharray="7 5"/>
  <circle cx="145" cy="130" r="7" fill="#0e2248"/>
  <circle cx="325" cy="98" r="7" fill="#1559d6"/>
  <circle cx="520" cy="80" r="9" fill="#ffb800" stroke="#0e2248" stroke-width="2"/>
  <rect x="495" y="102" width="52" height="20" rx="10" fill="#ffb800"/>
  <text x="521" y="116" fill="#0e2248" font-size="10.5" font-weight="900" text-anchor="middle">{score_lbl}</text>
  <text x="59" y="207" fill="#4b6085" font-size="11.5" font-weight="700" text-anchor="middle">{d1}</text>
  <text x="300" y="207" fill="#4b6085" font-size="11.5" font-weight="700" text-anchor="middle">{d2}</text>
  <text x="541" y="207" fill="#4b6085" font-size="11.5" font-weight="700" text-anchor="middle">{d3}</text>
</svg>"""


def render_page(lang: str, cfg: dict) -> str:
    t = TRANSLATIONS[lang]
    prefix = "." if lang == "pl" else ".."
    pl_href = "./" if lang == "pl" else "../"
    en_href = "./en/" if lang == "pl" else "./"

    site_url = cfg["siteUrl"].rstrip("/")
    canonical = f"{site_url}/" if lang == "pl" else f"{site_url}/en/"
    og_image = f"{site_url}/assets/photos/hero-cytadela-team.jpg"

    socials = cfg["socials"]
    discord_url = socials.get("discordInviteUrl", "").strip()
    discord_href = html.escape(discord_url) if discord_url else "#discord-join"
    discord_target = ' target="_blank" rel="noopener noreferrer"' if discord_url else " data-discord-trigger"
    discord_server = html.escape(socials["discordServerName"])
    fb_url = html.escape(socials["facebookUrl"])
    ig_url = html.escape(socials["instagramUrl"])

    # Navigation links
    nav_items_html = "\n          ".join(
        f'<li><a href="{href}">{html.escape(label)}</a></li>' for href, label in t["nav"]
    )

    # Hero perks
    perks_html = "\n              ".join(
        f'<div class="hero-perk"><span class="hero-perk-icon" aria-hidden="true">✓</span><span>{html.escape(p)}</span></div>'
        for p in t["hero_perks"]
    )

    # About stats
    stats_html = "\n              ".join(
        f'<div class="stat-box"><span class="stat-num">{html.escape(num)}</span><span class="stat-label">{html.escape(lbl)}</span></div>'
        for num, lbl in t["stats"]
    )

    # Rules cards
    rules_html = "\n          ".join(
        f"""<article class="rule-card">
            <div class="rule-icon">{ICONS[icon_key]}</div>
            <h3>{html.escape(r_title)}</h3>
            <p>{html.escape(r_desc)}</p>
          </article>"""
        for icon_key, r_title, r_desc in t["rules"]
    )

    # Season cards (Winter & Summer)
    season_cards = []
    for season_key in ("winter", "summer"):
        s_cfg = cfg["trainings"][season_key]
        s_txt = s_cfg[lang]
        is_default_active = (season_key == "winter")
        active_cls = " is-active-season" if is_default_active else ""
        pill_default = t["season_active_pill"] if is_default_active else t["season_standby_pill"]
        season_cards.append(f"""<article class="season-card{active_cls}" data-season="{season_key}">
            <div class="season-photo">
              <img src="{prefix}/{html.escape(s_cfg['photo'])}" alt="{html.escape(s_txt['title'])}" loading="lazy" decoding="async">
              <span class="season-status-pill" data-label-active="{html.escape(t['season_active_pill'])}" data-label-standby="{html.escape(t['season_standby_pill'])}">{html.escape(pill_default)}</span>
            </div>
            <div class="season-body">
              <span class="season-eyebrow">{html.escape(s_txt['eyebrow'])}</span>
              <h3>{html.escape(s_txt['title'])}</h3>
              <ul class="season-meta">
                <li>{ICONS['clock']}<span><strong>{html.escape(s_txt['dayTime'])}</strong></span></li>
                <li>{ICONS['pin']}<span>{html.escape(s_txt['location'])}</span></li>
                <li>{ICONS['bag']}<span>{html.escape(s_txt['gear'])}</span></li>
                <li>{ICONS['spark']}<span>{html.escape(s_txt['cost'])}</span></li>
              </ul>
              <div class="season-footer">
                <a class="btn btn-sm btn-outline-light" href="{html.escape(s_cfg['mapsUrl'])}" target="_blank" rel="noopener noreferrer">{ICONS['pin']} {html.escape(s_txt['mapsLabel'])}</a>
                <a class="btn btn-sm btn-discord" href="{discord_href}"{discord_target}>{ICONS['discord']} Discord</a>
              </div>
            </div>
          </article>""")
    seasons_html = "\n          ".join(season_cards)

    # 3 steps to join
    steps_html = "\n            ".join(
        f"""<div class="step-item">
              <span class="step-num">{idx}</span>
              <div>
                <strong>{html.escape(st_title)}</strong>
                <p>{html.escape(st_desc)}</p>
              </div>
            </div>"""
        for idx, (st_title, st_desc) in enumerate(t["steps"], start=1)
    )

    # Gallery filters & items
    filters_html = "\n          ".join(
        f'<button type="button" class="filter-btn{" active" if idx == 0 else ""}" data-filter="{f_key}">{html.escape(f_lbl)}</button>'
        for idx, (f_key, f_lbl) in enumerate(t["filters"])
    )

    gallery_html = "\n          ".join(
        f"""<button type="button" class="gallery-item" data-category="{html.escape(g['category'])}" data-full="{prefix}/{html.escape(g['file'])}" data-caption="{html.escape(g[lang])}" aria-label="{html.escape(g[lang])}">
            <img src="{prefix}/{html.escape(g['file'])}" alt="{html.escape(g[lang])}" loading="lazy" decoding="async">
            <span class="gallery-caption">{html.escape(g[lang])}</span>
          </button>"""
        for g in cfg["gallery"]
    )

    # FAQ items
    faqs_html = "\n          ".join(
        f"""<details class="faq-item"{' open' if idx == 0 else ''}>
            <summary>
              <span>{html.escape(q)}</span>
              <span class="faq-chevron">{ICONS['chevron']}</span>
            </summary>
            <div class="faq-answer"><p>{html.escape(a)}</p></div>
          </details>"""
        for idx, (q, a) in enumerate(t["faqs"])
    )

    # Structured data JSON-LD
    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "SportsTeam",
        "name": "PUFF – Poznań Ultimate Fun Frisbee",
        "alternateName": "PUFF Poznań",
        "sport": "Ultimate Frisbee",
        "url": canonical,
        "logo": f"{site_url}/assets/brand/puff-logo.png",
        "image": og_image,
        "description": t["meta_desc"],
        "location": {
            "@type": "Place",
            "name": "Poznań (Park Cytadela & Hala Sportowa UP ul. Dojazd 7)",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Poznań",
                "addressCountry": "PL"
            }
        },
        "sameAs": [
            socials["facebookUrl"],
            socials["instagramUrl"]
        ]
    }, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(t['meta_title'])}</title>
  <meta name="description" content="{html.escape(t['meta_desc'])}">
  <meta name="theme-color" content="#0e2248">

  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="pl" href="{site_url}/">
  <link rel="alternate" hreflang="en" href="{site_url}/en/">
  <link rel="alternate" hreflang="x-default" href="{site_url}/">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="PUFF – Poznań Ultimate Fun Frisbee">
  <meta property="og:title" content="{html.escape(t['meta_title'])}">
  <meta property="og:description" content="{html.escape(t['meta_desc'])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:locale" content="{t['og_locale']}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(t['meta_title'])}">
  <meta name="twitter:description" content="{html.escape(t['meta_desc'])}">
  <meta name="twitter:image" content="{og_image}">

  <link rel="icon" type="image/svg+xml" href="{prefix}/assets/brand/favicon.svg">
  <link rel="apple-touch-icon" href="{prefix}/assets/brand/puff-logo.png">
  <link rel="stylesheet" href="{prefix}/assets/css/styles.css">

  <script type="application/ld+json">{json_ld}</script>
</head>
<body>
  <a class="skip-link" href="#main">{html.escape(t['skip_link'])}</a>

  <!-- Top Sticky Header -->
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand-link" href="#">
        <img class="brand-logo" src="{prefix}/assets/brand/puff-logo.png" alt="Logo PUFF Kozowca" width="48" height="54">
        <span class="brand-text">
          <span class="brand-title">PUFF!</span>
          <span class="brand-subtitle">{html.escape(t['brand_sub'])}</span>
        </span>
      </a>

      <nav aria-label="Primary">
        <ul class="nav-links" id="primary-nav">
          {nav_items_html}
        </ul>
      </nav>

      <div class="nav-actions">
        <div class="lang-switch" role="group" aria-label="Language switcher">
          <a href="{pl_href}" class="{'active' if lang == 'pl' else ''}" lang="pl" hreflang="pl">PL</a>
          <a href="{en_href}" class="{'active' if lang == 'en' else ''}" lang="en" hreflang="en">EN</a>
        </div>
        <a class="btn btn-sm btn-primary nav-cta-desktop" href="#{t['train_id']}">{html.escape(t['nav_cta'])}</a>
        <button type="button" class="menu-toggle" aria-expanded="false" aria-controls="primary-nav" aria-label="{html.escape(t['menu_aria'])}">
          {ICONS['menu']}
        </button>
      </div>
    </div>
  </header>

  <main id="main">
    <!-- 1. Hero Section -->
    <section class="hero">
      <div class="container hero-grid">
        <div class="hero-copy">
          <span class="pill-badge pill-badge--map hero-catchphrase">{html.escape(t['hero_badge'])}</span>
          <h1>{t['hero_h1']}</h1>
          <p class="hero-lead">{html.escape(t['hero_lead'])}</p>

          <div class="hero-ctas">
            <a class="btn btn-primary" href="#{t['train_id']}">{html.escape(t['hero_cta_primary'])}</a>
            <a class="btn btn-discord" href="{discord_href}"{discord_target}>{ICONS['discord']} {html.escape(t['hero_cta_discord'])}</a>
          </div>

          <div class="hero-perks">
            {perks_html}
          </div>
        </div>

        <div class="hero-visual">
          <div class="hero-photo-frame">
            <img src="{prefix}/assets/photos/hero-cytadela-team.jpg" alt="{html.escape(t['hero_photo_alt'])}" width="960" height="720" fetchpriority="high">
            <div class="hero-photo-caption">
              <span>{ICONS['pin']} {html.escape(t['hero_photo_caption'])}</span>
              <strong>{html.escape(t['hero_photo_tag'])}</strong>
            </div>
          </div>
          <span class="hero-free-tag">{html.escape(t['hero_free_tag'])}</span>
          <div class="hero-mascot-badge" aria-hidden="true">
            <img src="{prefix}/assets/brand/puff-logo.png" alt="">
          </div>
        </div>
      </div>
    </section>

    <!-- 2. About PUFF & Official Jerseys -->
    <section class="section" id="{t['about_id']}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--section">{html.escape(t['about_badge'])}</span>
          <h2>{html.escape(t['about_h2'])}</h2>
          <p>{html.escape(t['about_sub'])}</p>
        </div>

        <div class="about-grid">
          <div class="about-story">
            <p>{t['about_p1']}</p>
            <p>{t['about_p2']}</p>

            <div class="intl-callout">
              {ICONS['globe']}
              <div>
                <strong>{html.escape(t['intl_title'])}</strong>
                <span>{html.escape(t['intl_text'])}</span>
              </div>
            </div>

            <div class="stats-row">
              {stats_html}
            </div>
          </div>

          <div class="jersey-card">
            <div class="jersey-card-header">
              <h3 class="jersey-card-title">{html.escape(t['jersey_title'])}</h3>
              <div class="jersey-toggle" role="group" aria-label="Jersey color preview">
                <button type="button" class="active" aria-pressed="true" data-jersey-src="{prefix}/assets/brand/jersey-blue.png" data-jersey-alt="{html.escape(t['jersey_blue_alt'])}">{html.escape(t['jersey_blue_btn'])}</button>
                <button type="button" aria-pressed="false" data-jersey-src="{prefix}/assets/brand/jersey-white.png" data-jersey-alt="{html.escape(t['jersey_white_alt'])}">{html.escape(t['jersey_white_btn'])}</button>
              </div>
            </div>
            <div class="jersey-preview">
              <img id="jersey-showcase-img" src="{prefix}/assets/brand/jersey-blue.png" alt="{html.escape(t['jersey_blue_alt'])}" loading="lazy" decoding="async">
            </div>
            <p class="jersey-note">{t['jersey_note']}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. What is Ultimate Frisbee? -->
    <section class="section section--cloud" id="{t['ult_id']}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--section">{html.escape(t['ult_badge'])}</span>
          <h2>{html.escape(t['ult_h2'])}</h2>
          <p>{html.escape(t['ult_sub'])}</p>
        </div>

        <div class="rules-grid">
          {rules_html}
        </div>

        <div class="pitch-banner">
          <div>
            <h3>{html.escape(t['pitch_title'])}</h3>
            <p>{t['pitch_desc']}</p>
          </div>
          <div>
            {render_pitch_svg(t['pitch_labels'])}
          </div>
        </div>
      </div>
    </section>

    <!-- 4. Trainings Schedule & Locations -->
    <section class="section section--navy" id="{t['train_id']}" data-active-season-mode="{html.escape(cfg.get('activeSeason', 'auto'))}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--map">{html.escape(t['train_badge'])}</span>
          <h2>{html.escape(t['train_h2'])}</h2>
          <p>{html.escape(t['train_sub'])}</p>
        </div>

        <div class="schedule-grid">
          {seasons_html}
        </div>

        <div class="steps-strip">
          <h3>{html.escape(t['steps_title'])}</h3>
          <div class="steps-list">
            {steps_html}
          </div>
        </div>
      </div>
    </section>

    <!-- 5. Photo Gallery -->
    <section class="section" id="{t['gal_id']}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--section">{html.escape(t['gal_badge'])}</span>
          <h2>{html.escape(t['gal_h2'])}</h2>
          <p>{html.escape(t['gal_sub'])}</p>
        </div>

        <div class="gallery-filters" role="group" aria-label="Gallery filters">
          {filters_html}
        </div>

        <div class="gallery-grid">
          {gallery_html}
        </div>
      </div>
    </section>

    <!-- 6. Beginner FAQ -->
    <section class="section section--cloud" id="{t['faq_id']}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--section">{html.escape(t['faq_badge'])}</span>
          <h2>{html.escape(t['faq_h2'])}</h2>
          <p>{html.escape(t['faq_sub'])}</p>
        </div>

        <div class="faq-list">
          {faqs_html}
        </div>
      </div>
    </section>

    <!-- 7. Community & Contact (Discord + Instagram + Facebook) -->
    <section class="section" id="{t['contact_id']}">
      <div class="container">
        <div class="section-header">
          <span class="pill-badge pill-badge--section">{html.escape(t['contact_badge'])}</span>
          <h2>{html.escape(t['contact_h2'])}</h2>
          <p>{html.escape(t['contact_sub'])}</p>
        </div>

        <div class="community-grid">
          <article class="social-card social-card--discord">
            <div>
              <span class="social-card-badge">{ICONS['discord']} {html.escape(t['discord_badge'])}</span>
              <h3>{html.escape(t['discord_h3'])}</h3>
              <p>{html.escape(t['discord_p'])}</p>
              <div class="discord-server-chip">
                <span>{html.escape(t['discord_server_label'])} <strong>{discord_server}</strong></span>
              </div>
            </div>
            <a class="btn btn-primary" href="{discord_href}"{discord_target}>{ICONS['discord']} {html.escape(t['discord_btn'])}</a>
          </article>

          <article class="social-card">
            <div>
              <div class="rule-icon">{ICONS['instagram']}</div>
              <h3>{html.escape(t['ig_h3'])}</h3>
              <p>{html.escape(t['ig_p'])}</p>
            </div>
            <a class="btn btn-navy" href="{ig_url}" target="_blank" rel="noopener noreferrer">{ICONS['instagram']} {html.escape(t['ig_btn'])}</a>
          </article>

          <article class="social-card">
            <div>
              <div class="rule-icon">{ICONS['facebook']}</div>
              <h3>{html.escape(t['fb_h3'])}</h3>
              <p>{html.escape(t['fb_p'])}</p>
            </div>
            <a class="btn btn-navy" href="{fb_url}" target="_blank" rel="noopener noreferrer">{ICONS['facebook']} {html.escape(t['fb_btn'])}</a>
          </article>
        </div>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-brand">
        <img src="{prefix}/assets/brand/puff-logo.png" alt="Logo PUFF" loading="lazy">
        <div>
          <div class="footer-slogan">NO RISK • NO FUN • SPIRIT OF THE GAME</div>
          <div>© {html.escape(t['footer_rights'])}</div>
        </div>
      </div>
      <div class="footer-links">
        <a href="{discord_href}"{discord_target}>Discord</a>
        <a href="{ig_url}" target="_blank" rel="noopener noreferrer">Instagram</a>
        <a href="{fb_url}" target="_blank" rel="noopener noreferrer">Facebook</a>
        <a href="{en_href if lang == 'pl' else pl_href}">{'English (EN)' if lang == 'pl' else 'Polski (PL)'}</a>
      </div>
    </div>
  </footer>

  <!-- Lightbox Modal -->
  <div class="lightbox" id="gallery-lightbox" role="dialog" aria-modal="true" aria-label="Photo preview" hidden>
    <button type="button" class="lightbox-btn lightbox-close" aria-label="{html.escape(t['lightbox_close'])}">✕</button>
    <button type="button" class="lightbox-btn lightbox-prev" aria-label="{html.escape(t['lightbox_prev'])}">‹</button>
    <div class="lightbox-content">
      <img id="lightbox-img" src="" alt="">
      <div class="lightbox-caption" id="lightbox-caption"></div>
    </div>
    <button type="button" class="lightbox-btn lightbox-next" aria-label="{html.escape(t['lightbox_next'])}">›</button>
  </div>

  <!-- Discord Invite Helper Modal (used when discordInviteUrl is not yet set in site-content.json) -->
  <div class="modal-backdrop" id="discord-modal" role="dialog" aria-modal="true" aria-labelledby="discord-modal-title" hidden>
    <div class="modal-dialog">
      <button type="button" class="modal-close" aria-label="{html.escape(t['lightbox_close'])}">✕</button>
      <h3 id="discord-modal-title">{html.escape(t['modal_title'])}</h3>
      <p>{html.escape(t['modal_desc'])}</p>
      <div class="modal-server-box">
        <span>{discord_server}</span>
        <button type="button" class="copy-btn" data-copy-server="{discord_server}" data-default-label="{html.escape(t['modal_copy'])}" data-copied-label="{html.escape(t['modal_copied'])}">{html.escape(t['modal_copy'])}</button>
      </div>
      <div class="modal-actions">
        <a class="btn btn-sm btn-discord" href="{ig_url}" target="_blank" rel="noopener noreferrer">{ICONS['instagram']} {html.escape(t['modal_ig_cta'])}</a>
        <a class="btn btn-sm btn-navy" href="{fb_url}" target="_blank" rel="noopener noreferrer">{ICONS['facebook']} {html.escape(t['modal_fb_cta'])}</a>
      </div>
    </div>
  </div>

  <script src="{prefix}/assets/js/main.js" defer></script>
</body>
</html>
"""


def main():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    # Polish root page
    pl_html = render_page("pl", cfg)
    (ROOT / "index.html").write_text(pl_html, encoding="utf-8")

    # English /en/ page
    en_dir = ROOT / "en"
    en_dir.mkdir(exist_ok=True)
    en_html = render_page("en", cfg)
    (en_dir / "index.html").write_text(en_html, encoding="utf-8")

    print("Generated index.html (PL) and en/index.html (EN) successfully.")


if __name__ == "__main__":
    main()
