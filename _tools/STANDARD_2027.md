# Sol y Sól – STANDARD OKŁADEK I FILMÓW (od 25.12.2026, decyzja Oliwii)

Obowiązuje dla WSZYSTKIEGO, co trafia do Studio (karuzele, reelsy, Shorty, okładki YouTube).

## 1. Okładki – jeden styl dla całego profilu
Wzór: okładka „Skąd się wzięły nazwy hiszpańskich wybrzeży?” z 24.12.2026 (Oliwia: „szczególnie środkowa”).
Generator: `_tools/okladka.py dane.json out` → cover-feed.jpg (1080×1350) i cover-reel.jpg (1080×1920).
- KOLOROWE, jasne zdjęcie na cały kadr, które pokazuje temat (miejsce, budynek, obiekt). Nie panorama „na zapchajdziurę”.
- Granatowy gradient od dołu (#0A1230), złote akcenty (#C9A24A), logo „SOL y SÓL” w Playfair, u góry „COSTA DEL SOL PO POLSKU”.
- Kicker złoty wersalikami: „– Czy wiesz · DD.MM.RRRR”, „– Temat tygodnia · Marbella”, „– Zagadki Costa del Sol #N”.
- Tytuł Playfair Display 700, 4–9 słów, JEDNO słowo kursywą w <em>. Pod spodem 1 zdanie (do ~110 znaków) Montserrat.
- Złote kółko z 2 linijkami: karuzela „N FAKTÓW / przesuń →”, reel „▶ FILM / z dźwiękiem”, Short „CZ. 1/4 / z dźwiękiem”.
- Credit zdjęcia na dole. Ilustracyjne – „zdjęcie ilustracyjne”.
- ZAKAZANE na okładkach: naklejki-wycinanki, rastrowe kółka (halftone), losowe przedmioty (konie, daktyle, zegarki), tekst nachodzący na obiekty, polskie znaki rozjechane – zawsze czcionki z latin-ext, każdą okładkę obejrzyj (Read) przed wgraniem.
- Krótki myślnik „–”, nigdy „-” ani „—”.
- Akceptowane wyjątki: okładki kolażowe z żółtym tłem jak „Dzwonek do furtki to zwiad?” (czysty kolaż, 2–4 pasujące naklejki, tytuł czytelny) – najwyżej 1 na 6 postów.

## 2. Filmy (reelsy IG/FB/TikTok, Shorty YT) – jak reel o Bondzie
Wzór: `_assets/reel-noir/wzor-bond.mp4` (53 s) + silnik tablicy `_tools/tablica/` (board.py, gen.py, run.py, hook.py, rend.js – użyty przy „Gwiazdach”).
- Hak 0–3 s: duży napis-pytanie + lektor zadaje pytanie. Pierwsze słowa = najbardziej zaskakujący fakt.
- Potem TABLICA ŚLEDCZA: ciemne brązowe tło z rastrem, kartki i polaroidy przypinane PO KOLEI pinezkami, czerwona nitka łączy kolejne elementy, kamera zjeżdża w dół za historią.
- Elementy (mieszaj, każdy wchodzi animacją): polaroid ze zdjęciem i podpisem maszynowym; kartka z tekstem pisanym na maszynie (litera po literze); pieczątki (SPRZEDANA, UMORZONO, 1999); żółte naklejki-strzałki „→ BAHAMY”; licznik rosnący (5 → 63 → 72); akta sprawy; lista punktów odhaczanych z lektorem; banknoty/dokumenty jako wycinki; mapa z pinezką.
- MINIMUM 20 różnych zdjęć/elementów na 45–60 s, nowy element co 1,5–2,5 s, nic nie stoi dłużej niż 3 s. „Dużo dodatkowo”: do każdego zdania lektora coś nowego na ekranie.
- Napisy słowo po słowie na dole (biało-żółte, Inter 900), zsynchronizowane z transkrypcją lektora.
- Muzyka `_assets/zagadki/noir-bed.mp3` ~0,3 pod lektorem. Na końcu „Obserwuj @solysol.pl” + pytanie do komentarzy.
- Lektor ElevenLabs eleven_v4, voice mGixAdrjHFNdj6tN93zP, generations_count 1; marka „Sol i Sól”; „Marbeja”, nie „Marbella” w tekście dla lektora; liczby słownie.
- Tematy lżejsze (Czy wiesz, kulinaria, święta) – ta sama mechanika tablicy, ale tło jasne kremowe zamiast brązu i bez pieczątek kryminalnych.
- Plik < 4 MB (crf 28, veryfast, aac 128k; w razie potrzeby 720×1280). Przed wgraniem arkusz 14 kadrów (fps=1/4, tile 7x2) – obejrzyj.
- Okładka filmu = cover-reel.jpg z pkt 1 (NIE kadr z filmu).

## 3. Szybka ścieżka: _tools/reel_tablica/make.py
Stały szablon reela „tablica śledcza” (jak wzor-bond.mp4) – zamiast budować animację od zera piszesz tylko `film.json`.
- `python3 _tools/reel_tablica/make.py film.json out_dir` → `reel.mp4` (1080×1920 30 kl./s, crf 28 veryfast, −16 LUFS, < 4 MB, w razie potrzeby sam schodzi do 720×1280), `preview.mp4` 540×960, `sheet.jpg` (fps=1/4, 7x2), `render.json` (credity, ostrzeżenia o rytmie).
- Najpierw `--stills 1,5,12,…` (kilka sekund) – obejrzyj klatki, popraw film.json, dopiero potem pełny render (ok. 75 s na 25 s filmu, ok. 4–5 min na 50 s przy 2 rdzeniach).
- film.json: `theme` noir/krem, `audio` + `words` (dowolny format znaczników z repo), `hook` {line1, line2, photo}, `beats` z `at` albo `at_word`: photo, note, stamp, sticker, counter, list, map (ręcznie rysowane wybrzeże Tarifa–Nerja + Maroko, pinezki po nazwie), timeline, money (banknoty/wycinek), end (pytanie do komentarzy).
- Wzory: `_tools/reel_tablica/przyklad.json` (noir, 24 s) i `przyklad-krem.json` (jasny, 50 s, wszystkie typy). Pełna instrukcja: `_tools/reel_tablica/README.md`.
- Zasady z pkt 2 obowiązują dalej: element co 1,5–2,5 s (skrypt ostrzega o dziurach > 3 s), min. 20 elementów na 45–60 s, okładka z `okladka.py`, arkusz obejrzany przed wgraniem.

## 0. Logo (od 26.12.2026, wybór Oliwii)
Piętrowe: SOL / – y – / SÓL. Playfair Display 700, „y” kursywa złota #C9A24A ze złotymi kreskami po bokach, napisy białe (na jasnym tle granat #0A1230). Awatar IG: _assets/logo/avatar-ig.png. okladka.py rysuje je w lewym górnym rogu. Gradient okładki lżejszy – więcej zdjęcia, nadtytuł i tytuł z cieniem.

## 0b. Ciekawe okładki (26.12, prośba Oliwii)
Tytuł = haczyk (pytanie, zaskoczenie, „uważaj”, „kto…”), nie opis. Do wyboru w dane.json: "big" (duża złota liczba/data/znak, opcj. "big_note" kursywą, "big_size"), "mitfakt": true (pigułki MIT? / FAKT?). Liczby tylko potwierdzone. Zmieniaj układ co post, żeby siatka nie była monotonna.

## 2b. WZÓR FILMU od 26.12.2026 (wybór Oliwii): reel o La Bajadilli
Każdy nowy i każdy przerabiany film ma wyglądać jak `solysol/2026-12-27-bajadilla/reel.mp4` (arkusz kadrów: `solysol/2026-12-27-bajadilla/arkusz.jpg`). Pliki robocze: `/home/claude/agents/bajadilla/build.py` (jeśli brak – odtwórz wg opisu).
- Ciemna (noir) tablica śledcza, brązowe tło, czerwona nitka, pinezki; kamera jedzie od elementu do elementu.
- 50–60 s, 1080×1920 (jeśli > 4 MB – kodowanie dwuprzebiegowe ok. 380 kb/s, nie zmniejszaj do 720p bez potrzeby), 30 kl./s.
- 35–45 elementów, nowy co 1,3–2 s: kolorowe polaroidy z podpisem, mapa wybrzeża z pinezkami, licznik liczb (np. 268 → 750), oś czasu z latami, kartka maszynowa z faktami, wycinek dokumentu (BOE itp.), pieczątki (ZATWIERDZONE, PRZYZNANY, kwoty), szkic/rysunek techniczny, porównanie (np. vs Banús).
- Hak w 1–2 s: zdjęcie + duży napis z liczbą/pytaniem; napisy słowo po słowie (cyfry, nie słownie; „Sol y Sól”).
- Plansza końcowa: porównanie/pytanie + „Obserwuj @solysol.pl”.
- Lektor jeden fragment, „Marbeja”, przyspieszony do ok. 60 s; noir-bed 0,3, loudnorm −16 LUFS.
- Tylko fakty z 2 źródeł; zdjęcia ilustracyjne podpisane; bez twarzy osób prywatnych i publicznych.
- Przed oddaniem: 3 rundy klatek kontrolnych + arkusz 14 kadrów; okładka = cover-reel.jpg z repo (nie twórz nowej).
- Tematy lekkie (tradycje, kuchnia) – ta sama mechanika, ale tablica jasna (kremowa); reszta – noir.
