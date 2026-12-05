import json, datetime
ID='lln-poradnik-podatki-0512'
GH='https://raw.githubusercontent.com/Oliwiana/solysol-media/main/_lln/tools/_up/'+ID+'/'
now=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).replace(microsecond=0).isoformat()+'Z'
SLUG='podatki-przy-zakupie-nieruchomosci-hiszpania-andaluzja'
LINK='https://llnmarbella.com/'+SLUG+'/'
DISC='To informacja ogólna – w swojej sprawie skonsultuj się z prawnikiem lub doradcą podatkowym. Pomagamy przejść przez cały proces.'
ig=['img/'+ID+'/ig-01.jpg']+[GH+'ig-%02d.jpg'%i for i in range(2,11)]
st=[GH+'story-%02d.jpg'%i for i in range(1,9)]
credits='Zdjęcia: Turista Inglesa (CC BY-SA 4.0), Zarateman (CC0), Peter & Michelle S (CC BY 2.0), Adam Cli (CC BY-SA 4.0), PortlandAppraisalBlog (CC BY-SA 4.0), Hidith (CC BY-SA 4.0), Shixart1985 (CC BY 2.0), BrayLockBoy (CC BY-SA 4.0) – wszystkie Wikimedia Commons.'
sources=('Agencia Tributaria de Andalucía – ITPAJD: tipos (7% TPO, 1,2% AJD, tipos reducidos), sujeto pasivo, plazo 2 meses (art. 69 Ley 5/2021) – juntadeandalucia.es/organismos/economiahaciendayfondoseuropeos/…/impuestos-cedidos-transmisiones.html; '
 'ATRIAN – „¿Cómo autoliquidar el impuesto sobre TP y AJD?” (7%, modelo 600, valor de referencia); ATRIAN – „¿Cómo aplicar el ITP?” (1,2%, IVA vs AJD); ATRIAN – Guía ITPAJD (2 meses, incompatibilidad con el IVA) i Guía conceptos modelo 600 (03.2026); '
 'Junta de Andalucía – „Trámites a realizar para la compraventa de una vivienda” (valor de referencia, IVA 10%/4%); '
 'AEAT – Manual IVA 2026, tipo reducido 10% (viviendas, garajes maks. 2, anexos) i „Tipos impositivos en el IVA 2026” (21%, 4% VPO); '
 'AEAT – modelo 211, instrukcje (3%, 1 miesiąc) i „Modelos de declaraciones de retenciones IRNR” (1 miesiąc); Wikimedia Commons')

igCap='''Ile podatku zapłacisz przy zakupie nieruchomości w Andaluzji? 🧾

Poradnik zakupu, odcinek 2:
🏠 Rynek wtórny (od osoby prywatnej): ITP 7%
🏗️ Nowe od dewelopera: IVA 10% + AJD 1,2%
📐 Podstawa: cena albo wartość z Katastru – ta wyższa
🔑 Niższe stawki (6% / 3,5%) tylko dla głównego miejsca zamieszkania
📅 Formularz 600 – masz 2 miesiące
💶 Sprzedający nierezydent? Zatrzymujesz 3% ceny (formularz 211)

Przesuń ➡️ i zobacz przykłady dla 300 000 €.

Kupujesz z rynku wtórnego czy od dewelopera? Napisz w komentarzu 👇
Chcesz poznać pełny koszt konkretnej oferty? Napisz do nas w wiadomości.

#costadelsol #llnmarbella #nieruchomoscihiszpania #podatkiwhiszpanii #zakupwhiszpanii #domwhiszpanii #andaluzja #poradnik'''

fbCap=f'''Ile podatku zapłacisz przy zakupie nieruchomości w Andaluzji? Drugi odcinek cyklu „Poradnik zakupu” – tylko na podstawie oficjalnych źródeł: Agencia Tributaria de Andalucía i hiszpańskiego urzędu skarbowego (AEAT).

Krok 1. O podatku decyduje sprzedający. Gdy kupujesz od osoby prywatnej, płacisz podatek od przeniesienia własności (ITP). Gdy kupujesz nowe mieszkanie od dewelopera, zamiast ITP płacisz IVA i AJD.

Krok 2. ITP w Andaluzji wynosi ogólnie 7%. Apartament za 300 000 € z rynku wtórnego to 21 000 € podatku. Płaci kupujący.

Krok 3. Podatek liczy się od wyższej z kwot: ceny albo wartości referencyjnej ustalonej przez hiszpański Katastr (valor de referencia).

Krok 4. Mieszkanie od dewelopera to IVA 10% – razem z maksymalnie dwoma miejscami garażowymi i komórką kupowanymi w tym samym akcie. Lokale użytkowe mają stawkę 21%, a mieszkania VPO od dewelopera – 4%.

Krok 5. Przy zakupie z IVA dochodzi AJD, czyli podatek od aktu notarialnego – w Andaluzji ogólnie 1,2%. Nowy apartament za 300 000 € to 30 000 € IVA i 3600 € AJD.

Krok 6. Obniżone stawki ITP (6% lub 3,5%) dotyczą tylko zakupu głównego miejsca zamieszkania do 150 000 € (dla niektórych grup do 250 000 €). Przy domu wakacyjnym zwykle obowiązuje 7%.

Krok 7. ITP i AJD rozlicza się na formularzu 600 w ciągu dwóch miesięcy od dnia po zawarciu umowy.

Krok 8. Jeśli sprzedający nie jest rezydentem Hiszpanii, kupujący zatrzymuje 3% ceny i wpłaca je do AEAT na formularzu 211 – w ciągu miesiąca od transakcji.

Do tego dochodzą opłaty notariusza i rejestru – o nich za tydzień. {DISC}

📞 +48 882 819 306 (tel. / WhatsApp)
🌐 llnmarbella.com

{credits}'''

wa=f'''🧾 Poradnik zakupu, odcinek 2: podatki przy zakupie w Andaluzji

• rynek wtórny: ITP 7% (300 000 € = 21 000 €)
• nowe od dewelopera: IVA 10% + AJD 1,2%
• podstawa: cena albo wartość z Katastru – ta wyższa
• formularz 600 – termin 2 miesiące
• sprzedający nierezydent: kupujący zatrzymuje 3% ceny (formularz 211)

Cały poradnik: {LINK}

Pytania? Napisz – +48 882 819 306 (WhatsApp).'''

art=f'''<p>Po numerze NIE i koncie w banku (odcinek 1) przychodzi pytanie, które zadaje każdy kupujący: ile podatku zapłacę przy zakupie? W Hiszpanii odpowiedź zależy przede wszystkim od tego, kto sprzedaje – osoba prywatna czy deweloper – oraz od regionu, bo stawki części podatków ustalają wspólnoty autonomiczne. Costa del Sol leży w Andaluzji, więc opisujemy zasady andaluzyjskie. Opieramy się wyłącznie na oficjalnych źródłach: Agencia Tributaria de Andalucía (ATRIAN) i hiszpańskim urzędzie skarbowym (AEAT).</p>

<h2>Krok 1. Kto sprzedaje, ten decyduje o podatku</h2>
<p>Według przewodnika ATRIAN zakup podlega podatkowi od przeniesienia własności (Transmisiones Patrimoniales Onerosas, w skrócie ITP), gdy sprzedający nie działa jako przedsiębiorca – czyli typowo na rynku wtórnym, gdy kupujesz od osoby prywatnej. Gdy sprzedaż podlega IVA (np. nowe mieszkanie kupowane od dewelopera), ITP nie płacisz – zamiast niego jest IVA, a do tego podatek od aktu notarialnego (AJD). ITP i IVA wzajemnie się wykluczają.</p>

<h2>Krok 2. Rynek wtórny: ITP 7%</h2>
<p>Agencia Tributaria de Andalucía podaje, że ogólna stawka ITP przy przeniesieniu własności nieruchomości wynosi w Andaluzji <strong>7%</strong> (dla zdarzeń od 28 kwietnia 2021 r.). Podatek płaci kupujący. Przykład: apartament z rynku wtórnego za 300 000 € oznacza 21 000 € ITP (o ile cena nie jest niższa od wartości referencyjnej – patrz krok 3).</p>

<h2>Krok 3. Cena czy wartość referencyjna z Katastru?</h2>
<p>Hiszpański Katastr (Dirección General del Catastro) ustala dla nieruchomości tzw. wartość referencyjną (valor de referencia). Według ATRIAN w deklaracji trzeba podać wyższą z kwot: zadeklarowaną wartość albo cenę z umowy – lub wartość referencyjną, jeśli jest wyższa. W praktyce: jeśli kupisz taniej niż wartość referencyjna, podatek i tak policzysz od wartości referencyjnej. Warto ją sprawdzić przed podpisaniem umowy przedwstępnej.</p>

<h2>Krok 4. Nowe od dewelopera: IVA 10%</h2>
<p>Według podręcznika IVA hiszpańskiego urzędu skarbowego (AEAT) stawka obniżona <strong>10%</strong> obejmuje budynki lub ich części przeznaczone na mieszkania, razem z miejscami garażowymi (maksymalnie dwoma) i pomieszczeniami dodatkowymi (np. komórką), jeśli są sprzedawane razem z mieszkaniem. Lokale użytkowe są wyłączone z tej stawki – obowiązuje dla nich stawka ogólna 21%. Stawka 4% dotyczy mieszkań w systemie ochrony państwa (VPO régimen especial lub promoción pública) sprzedawanych przez dewelopera. IVA płaci się deweloperowi razem z ceną.</p>

<h2>Krok 5. Przy zakupie z IVA: AJD 1,2%</h2>
<p>Gdy sprzedaż podlega IVA i jest udokumentowana aktem notarialnym, płaci się dodatkowo podatek od dokumentów prawnych – Actos Jurídicos Documentados (AJD). Ogólna stawka AJD w Andaluzji to <strong>1,2%</strong>. Przykład: nowy apartament za 300 000 € to 30 000 € IVA i 3600 € AJD – razem 33 600 € podatków.</p>

<h2>Krok 6. Niższe stawki – tylko dla głównego miejsca zamieszkania</h2>
<p>Andaluzja ma obniżone stawki, ale dotyczą one zakupu mieszkania, które będzie głównym miejscem zamieszkania kupującego (vivienda habitual). Według ATRIAN:</p>
<ul>
<li>ITP 6% – przy mieszkaniu o wartości do 150 000 €,</li>
<li>ITP 3,5% – do 150 000 €, gdy kupujący ma mniej niż 35 lat (oraz w innych wskazanych przypadkach),</li>
<li>ITP 3,5% – do 250 000 €, przy niepełnosprawności (min. 33%) lub rodzinie wielodzietnej,</li>
<li>AJD 1%, 0,3% lub 0,1% – w analogicznych przypadkach.</li>
</ul>
<p>Jeśli kupujesz apartament wakacyjny albo inwestycyjny, zwykle zapłacisz stawki ogólne: 7% ITP albo 1,2% AJD.</p>

<h2>Krok 7. Formularz 600 i termin: dwa miesiące</h2>
<p>ITP i AJD rozlicza się samodzielnie (autoliquidación) w Agencia Tributaria de Andalucía na formularzu 600. Termin na złożenie deklaracji i zapłatę wynosi <strong>dwa miesiące</strong> od dnia następującego po dniu zawarcia umowy – tak stanowi art. 69 andaluzyjskiej ustawy o podatkach cedowanych (Ley 5/2021).</p>

<h2>Krok 8. Sprzedający nierezydent – zatrzymujesz 3% ceny</h2>
<p>Jeśli kupujesz od osoby, która nie jest rezydentem podatkowym Hiszpanii (np. od Brytyjczyka, Niemca czy Polaka mieszkającego za granicą), AEAT wymaga, żeby kupujący zatrzymał <strong>3% ceny</strong> i wpłacił je do urzędu skarbowego na formularzu 211. Termin: <strong>jeden miesiąc</strong> od daty transakcji, osobna deklaracja dla każdej nieruchomości. To zaliczka na podatek sprzedającego – nie dodatkowy koszt kupującego, bo te 3% odejmuje się od kwoty przelewanej sprzedającemu.</p>

<h2>Podsumowanie – przykład dla 300 000 €</h2>
<ul>
<li>Rynek wtórny, od osoby prywatnej: ITP 7% = 21 000 €.</li>
<li>Nowe od dewelopera: IVA 10% = 30 000 € + AJD 1,2% = 3600 €.</li>
<li>Do tego: opłaty notariusza i rejestru oraz ewentualnie kredyt – o tym w kolejnych odcinkach.</li>
</ul>

<h2>FAQ</h2>
<h3>Czy jako Polak płacę inne stawki niż Hiszpan?</h3>
<p>Nie. Stawki ITP, IVA i AJD nie zależą od obywatelstwa. Obniżone stawki zależą od tego, czy mieszkanie będzie Twoim głównym miejscem zamieszkania, od jego wartości i od sytuacji kupującego.</p>
<h3>Kto płaci ITP – kupujący czy sprzedający?</h3>
<p>Kupujący. Według ATRIAN podatnikiem ITP przy przeniesieniu własności jest nabywca.</p>
<h3>Czy mogę zapłacić podatek od niższej ceny niż wartość z Katastru?</h3>
<p>Nie. Jeśli wartość referencyjna jest wyższa niż cena, podatek liczy się od wartości referencyjnej.</p>
<h3>Ile mam czasu na zapłatę ITP?</h3>
<p>Dwa miesiące od dnia następującego po zawarciu umowy (formularz 600). Przy zakupie od nierezydenta formularz 211 trzeba złożyć w ciągu miesiąca.</p>
<h3>Czy kupując nowe mieszkanie od dewelopera płacę ITP?</h3>
<p>Nie – płacisz IVA (zwykle 10%) i AJD (w Andaluzji ogólnie 1,2%).</p>

<p><em>{DISC}</em> Jeśli rozważasz konkretną ofertę na Costa del Sol, policzymy z Tobą pełny koszt zakupu – zanim podejmiesz decyzję. Zadzwoń lub napisz: +48 882 819 306 (tel. / WhatsApp).</p>

<h2>Źródła</h2>
<ul>
<li><a href="https://www.juntadeandalucia.es/organismos/economiahaciendayfondoseuropeos/areas/tributos-juego/tributos/paginas/impuestos-cedidos-transmisiones.html">Junta de Andalucía – Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados (stawki, podatnik, termin)</a></li>
<li><a href="https://www.juntadeandalucia.es/organismos/atrian/areas/informacion-tributaria/impuestos/preguntas-frecuentes/impuestos-transmisiones-actos/autoliquidar.html">Agencia Tributaria de Andalucía – ¿Cómo autoliquidar el impuesto sobre TP y AJD?</a></li>
<li><a href="https://www.juntadeandalucia.es/organismos/atrian/areas/informacion-tributaria/impuestos/preguntas-frecuentes/impuestos-transmisiones-actos/aplicar-tp.html">Agencia Tributaria de Andalucía – ¿Cómo aplicar el impuesto sobre transmisiones patrimoniales?</a></li>
<li><a href="https://www.juntadeandalucia.es/sites/default/files/2024-07/ATRIAN_GUIA_ITPAJD.pdf">Agencia Tributaria de Andalucía – Guía del ITPAJD</a></li>
<li><a href="https://www.juntadeandalucia.es/sites/default/files/inline-files/2023/06/Tr%C3%A1mites%20compraventa%2014-06-23.pdf">Junta de Andalucía – Trámites a realizar para la compraventa de una vivienda</a></li>
<li><a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-iva-2026/capitulo-04-sujetos-pasivos-repercusion-impositivo/tipo-impositivo/tipo-impositivo-reducido-10-ciento.html">AEAT – Manual práctico IVA 2026: tipo reducido 10%</a></li>
<li><a href="https://sede.agenciatributaria.gob.es/static_files/Sede/Tema/IVA/IVA_reperc/Tipos_IVA_2026_26_02_2026.pdf">AEAT – Tipos impositivos en el IVA 2026</a></li>
<li><a href="https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/impuesto-sobre-renta-no-residentes/modelo-211-irnr______es-no-residentes-permanente_/instrucciones.html">AEAT – Modelo 211, instrucciones</a></li>
<li><a href="https://sede.agenciatributaria.gob.es/Sede/no-residentes/irnr-sin-establecimiento-permanente/retenciones-irnr-sin-establecimiento-permanente/modelos-declaraciones-retenciones.html">AEAT – Modelos de declaraciones de retenciones (IRNR)</a></li>
</ul>'''

post=dict(brand='lln',kind='post',tag='LLN Marbella · Poradnik',title='Podatki przy zakupie – ITP, IVA i AJD w Andaluzji',status='pending',created=now,date='05.12.2026',
 why='Sobotni „Poradnik zakupu” – odcinek 2 z 10 (podatki przy zakupie), po odcinku 1 „NIE i konto w banku” (28.11). Tylko oficjalne źródła (Agencia Tributaria de Andalucía, AEAT); każda stawka potwierdzona na 2 stronach. Uwaga: plan z 02.12 „Ile kosztuje zakup apartamentu – podatki i opłaty” pokrywa się z tym tematem – można go usunąć. Limit plików aplikacji (511) – w aplikacji tylko okładka i FB, pozostałe grafiki podpięte z GitHuba (_lln/tools/_up/'+ID+').',
 sources=sources, photo='img/'+ID+'/ig-01.jpg', igImages=ig, fbImage='img/'+ID+'/fb.jpg', igCaption=igCap, fbCaption=fbCap, waText=wa,
 articleTitle='Podatki przy zakupie nieruchomości w Hiszpanii (Andaluzja) – ITP, IVA i AJD krok po kroku',
 articleSlug=SLUG, articleCategory='Poradnik zakupu',
 articleTags=['podatki w Hiszpanii','ITP','IVA','AJD','zakup nieruchomości w Hiszpanii','poradnik zakupu','Costa del Sol','Andaluzja'],
 articleHtml=art)
rel=dict(brand='lln',kind='story',tag='LLN Marbella · Relacje',title=post['title']+' – relacje',status='pending',created=now,date='05.12.2026',why='Relacje na @llnmarbella',sources=[],photo='',igImages=st,fbImage='',igCaption='Relacje – 8 stories na @llnmarbella',fbCaption='')
json.dump(post,open('db/post.json','w'),ensure_ascii=False,indent=1)
json.dump(rel,open('db/rel.json','w'),ensure_ascii=False,indent=1)
import re
txt=re.sub('<[^>]+>',' ',art); print('words',len(txt.split()),'wa',len(wa),'hook',len(igCap.split('\n')[0]))
for s in [igCap,fbCap,wa,art,post['title'],post['why']]:
    assert '—' not in s
