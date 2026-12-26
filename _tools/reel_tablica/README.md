# reel_tablica – szybki szablon reela „tablica śledcza”

Jeden skrypt robi cały film w stylu `_assets/reel-noir/wzor-bond.mp4`: hak, tablicę z elementami przypinanymi po kolei,
czerwoną nitkę, ruch kamery, napisy słowo po słowie, muzykę, planszę „Obserwuj @solysol.pl”.
Nie budujesz animacji – piszesz tylko `film.json`.

```bash
cd /home/claude/solysol-media
python3 _tools/reel_tablica/make.py film.json /tmp/moj-reel             # pełny render
python3 _tools/reel_tablica/make.py film.json /tmp/moj-reel --stills 1,5.5,12,30   # tylko klatki kontrolne (3 s)
```

Wynik w `out_dir`:
- `reel.mp4` – 1080×1920, 30 kl./s, H.264 crf 28 veryfast, yuv420p, AAC 128k, głośność −16 LUFS, **< 4 MB** (jeśli wyjdzie więcej, skrypt sam przekoduje do 720×1280),
- `preview.mp4` – 540×960 do szybkiego podglądu,
- `sheet.jpg` – arkusz kontrolny (fps=1/4, tile 7x2) – **obejrzyj go przed wgraniem**,
- `index.html` – animacja (można otworzyć w Chrome i wywołać `setT(12.3)`),
- `render.json` – długość, liczba elementów, ostrzeżenia o rytmie, credity zdjęć, czas renderu.

## Ile to trwa
Maszyna z 2 rdzeniami (2 workery Chrome równolegle, ok. 10–11 kl./s):
- demo 24,5 s (`przyklad.json`) – **ok. 75 s** łącznie,
- film 50 s (`przyklad-krem.json`) – ok. 2,5–3 min.
Pisanie `film.json` przy gotowym lektorze i zdjęciach: 5–10 min. Razem 10–15 min na film.
Klatki kontrolne `--stills` – kilka sekund, używaj ich do poprawek przed pełnym renderem.

## Przygotowanie
1. Lektor (mp3) w `_tts/` + znaczniki słów z `creative_transcribe_audio` zapisane jako JSON.
   Skrypt czyta każdy spotykany w repo format: `[{w,start,end}]`, `[{text,start,end,type}]`, `{"words":[...]}` (ElevenLabs),
   `[["słowo",start,end]]`, `[["słowo",start]]`.
2. Zdjęcia w `_photos/commons/<slug>/NN.jpg` (z `credits.json` – credity zbierają się same i lądują pionowo przy prawej krawędzi
   oraz w `render.json` do opisu posta). Można podać też ścieżkę bezwzględną.
3. Napisz `film.json` (wzory: `przyklad.json` – noir, `przyklad-krem.json` – jasny, wszystkie typy elementów).

## film.json – pola główne
| pole | opis |
|---|---|
| `theme` | `"noir"` (ciemny brąz, zdjęcia cz-b, sprawy, zagadki) albo `"krem"` (jasne tło, kolorowe zdjęcia – Czy wiesz, kulinaria, święta) |
| `label` | napis w prawym górnym rogu, np. `"ZAGADKA KRYMINALNA"`, `"CZY WIESZ?"` |
| `audio`, `words` | ścieżki (względem repo albo pliku film.json) |
| `audio_end` | opcjonalnie: przytnij lektora – sekunda albo fraza, na której kończy się film (np. `"sześćdziesiąt kilometrów"`); przydaje się do wycięcia końcówki „Obserwuj Sol i Sól…”, bo plansza końcowa jest i tak |
| `speed` | opcjonalnie przyspieszenie lektora (np. 1.1) – czasy słów przeliczają się same |
| `music`, `music_volume` | domyślnie `_assets/zagadki/noir-bed.mp3`, 0.3 |
| `hook` | `{line1, line2, photo, scrap?, series?, tag?, until?}` – plansza haka 0–3 s. W tekście `*słowo*` = podkreślenie, `_słowo_` = kursywa szeryfowa, `|` = łamanie. Czcionka dopasowuje się sama. Hak trwa do pierwszego elementu (albo `until`: sekunda/słowo) |
| `beats` | lista elementów (niżej) |
| opcje | `caption_y` (1310), `focus_y` (790), `gap` (120), `zoom_max` (1.12), `photo_filter` (CSS), `end_dur` (3.2), `captions_in_hook` |

## Elementy (`beats`)
Każdy element ma czas: `at` (sekundy) **albo** `at_word` (słowo lub kilka słów z lektora; szukane od poprzedniego elementu,
więc powtarzające się słowa łapią się po kolei), opcjonalnie `offset` (+/− s). Kolejność w liście = kolejność na tablicy.

| typ | pola | uwagi |
|---|---|---|
| `photo` | `src`, `caption`, `size` (`l`/`m`/`s`/`xl`), `pos` („50% 30%” – kadrowanie), `aspect` | polaroid z podpisem pisanym na maszynie; dwa małe (`m`/`s`) obok siebie układają się w parę |
| `note` | `text`, `lab` (mała linijka nad), `dark`, `folder`, `type_word`/`type_at` (kiedy zacząć pisać), `fs`, `w` | kartka – tekst pisany litera po literze |
| `stamp` | `text`, `green`, `color`, `fs`, `pos` (`tr`,`ml`,`mr`,`out`,`c`) | przybija się do poprzedniego elementu z „uderzeniem” kamery |
| `sticker` | `text`, `fs`, `pos` (`bc`,`bl`,`br`) | żółta naklejka „→ …” na dolnej krawędzi poprzedniego elementu |
| `counter` | `from`, `to`, `unit`, `label`, `dec`, `dur`, `count_word`, `cells` | licznik; przy małych liczbach (≤80) rosną czerwone klocki jak „5 → 72” u Bonda |
| `list` | `title`, `items: [{text, at_word}]` | lista odhaczana w rytm słów |
| `map` | `title`, `pins: [{name, at_word}]`, `routes: [{from, to, at_word, label}]`, `bbox`, `note`, `labels` | ręcznie rysowana mapa wybrzeża (Tarifa–Nerja + Maroko), sama dobiera wycinek do pinezek. Znane miejsca: tarifa, algeciras, gibraltar, la linea, sotogrande, manilva, casares, estepona, san pedro, puerto banus, marbella, elviria, cabopino, ronda, mijas, fuengirola, benalmadena, torremolinos, malaga, rincon, torre del mar, nerja, frigiliana, alhaurin, tanger, ceuta, dzebel musa, tetuan. Inne: `{"name":"X","lon":-4.9,"lat":36.5}` |
| `timeline` | `title`, `items: [{year, label, at_word}]` (2–5) | oś czasu na czerwonej nitce |
| `money` | `style: "notes"` + `notes: [500,200,100]`, `amount`, `amount_word` – albo `style: "clip"` + `kicker`, `headline` | banknoty (rysowane, nie prawdziwe wzory) albo wycinek prasowy |
| `end` | `question`, `at`/`at_word` (domyślnie tuż po ostatnim słowie), `dur` | plansza „Obserwuj @solysol.pl” + pytanie do komentarzy; tablica oddala się i rozmywa |

## Zasady (STANDARD_2027)
- Nowy element co 1,5–2,5 s, nic nie stoi dłużej niż 3 s – skrypt wypisuje `UWAGA: przerwa…`, jeśli jest dziura (pinezki mapy, punkty listy i osi czasu liczą się jako ruch).
- 45–60 s → min. 20 elementów. Do każdego zdania lektora coś nowego.
- Na ekranie „Marbella” (lektor czyta „Marbeja”), krótki myślnik „–”.
- Czcionki: Special Elite (latin + extra = polskie znaki), Inter 900, Oswald, Cormorant, Playfair – zawsze z latin-ext.
- Mapa jest schematem („schemat – nie w skali”), banknoty są rysowane – bez materiałów z prawami autorskimi.
- Motyw `krem` = tematy lżejsze: pieczątki tylko neutralne (nazwa miejsca, liczba), bez „UMORZONO/SPRZEDANA”.
- Okładka filmu to nadal `cover-reel.jpg` z `_tools/okladka.py`, nie kadr z filmu.

## Jak to działa (dla poprawek)
- `make.py` – czyta film.json, liczy czasy ze słów, przycina zdjęcia (PIL), składa `index.html` (CSS + elementy + `tpl/runtime.js`), odpala render i ffmpeg.
- `tpl/runtime.js` – układ tablicy liczony w przeglądarce po załadowaniu czcionek i zdjęć (zygzak, pary małych elementów), nitka (SVG z „ugięciem”), kamera (keyframe na każdy element, easeInOut, lekki „oddech”, wstrząs przy pieczątce, oddalenie na końcu), wszystkie animacje jako czysta funkcja `setT(t)`.
- `render.js` – worker puppeteer-core: klatki JPEG przez CDP → ffmpeg (libx264 crf 28 veryfast) w segmentach po 6 s; segmenty łączone `concat -c copy`, potem dźwięk: lektor + muzyka 0,3 → `loudnorm I=-16`.
