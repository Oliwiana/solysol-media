import json, datetime, re
ID='lln-poradnik-notariusz-1212'
GH='https://raw.githubusercontent.com/Oliwiana/solysol-media/main/_lln/tools/_up/'+ID+'/'
now=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
SLUG='notariusz-i-rejestr-zakup-nieruchomosci-hiszpania'
LINK='https://llnmarbella.com/'+SLUG+'/'
DISC='To informacja ogólna – w swojej sprawie skonsultuj się z prawnikiem lub doradcą podatkowym. Pomagamy przejść przez cały proces.'
CRED=json.load(open('/home/claude/lln/poradnik3/credits.json'))
ig=[GH+'ig-%02d.jpg'%i for i in range(1,11)]
st=[GH+'story-%02d.jpg'%i for i in range(1,9)]
credits='Zdjęcia: '+', '.join(CRED)+' – Wikimedia Commons.'

sources=('Consejo General del Notariado – „Viviendas e inmuebles” (prawo kupującego do wyboru notariusza, informacja z rejestru przed podpisaniem, prezentacja telematyczna w dniu podpisu blokuje rejestr) – notariado.org/portal/viviendas-e-inmuebles; '
 'Notariado – „Comprar una vivienda” (wybór notariusza, ta sama taryfa, kopia elektroniczna do rejestru tego samego dnia, minuta) – notariado.org/comprar-una-vivienda/; '
 'Notariado – „¿Qué debería saber antes de adquirir una vivienda?” i komunikat „Los notarios explican los pasos…” (co sprawdza notariusz: obciążenia, wspólnota, IBI, świadectwo energetyczne, Katastr, środki płatności); '
 'Colegio de Registradores – „Registro de la Propiedad” (asiento de presentación 60 dni roboczych, kwalifikacja do 15 dni roboczych) i „Cómo inscribir la compraventa” (3 dokumenty: akt, formularz podatku, zgłoszenie plusvalía; 15 dni roboczych) – registradores.org; '
 'BOE – Ley Hipotecaria art. 18 (15 dni); Ley del Notariado art. 23 (NIF) i art. 24 (środki płatności); Instrucción DGRN 28.11.2006 (identyfikacja i testimonio środków płatności); Reglamento Notarial art. 150 (cudzoziemcy, tłumacz, dwie kolumny) i RD 45/2007; Código Civil art. 1455 (koszty); RD 1426/1989 i 1427/1989 (taryfy notariuszy i rejestratorów); rezolucje DGSJFP BOE-A-2020-8799 i BOE-A-2024-23145 (pełnomocnictwo zagraniczne z apostille); Wikimedia Commons')

igCap='''Notariusz i rejestr – jak wygląda dzień podpisu w Hiszpanii? ✍️

Poradnik zakupu, odcinek 3:
⚖️ Notariusza wybiera kupujący – taryfa jest wszędzie ta sama
📚 Przed podpisem notariusz sprawdza rejestr: właściciel, hipoteki, zajęcia
🛂 Paszport + NIE, albo pełnomocnik (pełnomocnictwo z apostille)
💶 Sposób zapłaty musi być wpisany do aktu
🗣️ Nie znasz hiszpańskiego? Tłumacz albo akt w dwóch kolumnach
🏛️ Tego samego dnia akt trafia elektronicznie do rejestru
🔑 Wpis – do 15 dni roboczych od złożenia kompletu dokumentów

Przesuń ➡️ i zobacz wszystkie 8 kroków.

Podpisywałeś już akt w Hiszpanii czy to dopiero przed Tobą? Napisz w komentarzu 👇
Chcesz, żebyśmy poprowadzili Cię przez cały proces? Napisz do nas w wiadomości.

#costadelsol #llnmarbella #nieruchomoscihiszpania #zakupwhiszpanii #notariusz #domwhiszpanii #andaluzja #poradnik'''

fbCap=f'''Notariusz i rejestr – jak wygląda zakup nieruchomości w Hiszpanii od wyboru notariusza do wpisu w księdze? Trzeci odcinek cyklu „Poradnik zakupu” – na podstawie oficjalnych źródeł: Consejo General del Notariado, Colegio de Registradores i hiszpańskich przepisów (BOE).

Krok 1. Notariusza wybiera kupujący – niezależnie od tego, czy sprzedaje osoba prywatna, czy deweloper. Opłaty notarialne wynikają z państwowej taryfy, więc każdy notariusz pobiera tyle samo za tę samą czynność.

Krok 2. Przed podpisaniem notariusz pobiera z Rejestru Nieruchomości informację, kto jest właścicielem i czy na nieruchomości ciążą hipoteki, zajęcia lub inne obciążenia. Sprawdza też zgodność opisu z Katastrem.

Krok 3. Na podpis potrzebny jest dokument tożsamości i numer NIE – numer identyfikacji podatkowej stron musi być wpisany do aktu. Jeśli nie możesz przyjechać, podpisze pełnomocnik. Pełnomocnictwo sporządzone u notariusza w Polsce musi mieć apostille.

Krok 4. Notariusz wpisuje do aktu, kiedy, ile i w jaki sposób zapłacono cenę – przelewem, czekiem bankowym czy inaczej – i dołącza do aktu okazane czeki i potwierdzenia.

Krok 5. Jeśli nie znasz hiszpańskiego, notariusz może przetłumaczyć akt ustnie (gdy zna Twój język) albo potrzebny jest tłumacz wskazany przez Ciebie. Na Twoją prośbę akt można sporządzić w dwóch kolumnach – po hiszpańsku i w drugim języku.

Krok 6. W dniu podpisu notariusz sprawdza m.in. opłaty wspólnoty, podatek IBI i świadectwo energetyczne, wyjaśnia obowiązki podatkowe i podział kosztów. Według Kodeksu cywilnego koszt sporządzenia aktu ponosi sprzedający, a pierwszy wypis i dalsze koszty – kupujący, chyba że strony umówią się inaczej.

Krok 7. Jeszcze tego samego dnia notariusz przesyła akt elektronicznie do Rejestru Nieruchomości. Taki wpis w dzienniku blokuje dokumenty złożone później, np. zajęcie wobec sprzedającego. Notariusz zgłasza też zmianę właściciela do Katastru.

Krok 8. Do wpisu potrzebne są: akt notarialny, potwierdzenie zapłaty podatku (w Andaluzji formularz 600 – o nim w odcinku 2) i potwierdzenie zgłoszenia plusvalía do gminy. Rejestr ma 15 dni roboczych na sprawdzenie dokumentów i wpis.

Za tydzień: kredyt w Hiszpanii dla nierezydenta. {DISC}

📞 +48 882 819 306 (tel. / WhatsApp)
🌐 llnmarbella.com

{credits}'''

wa=f'''✍️ Poradnik zakupu, odcinek 3: notariusz i rejestr

• notariusza wybiera kupujący – taryfa wszędzie ta sama
• przed podpisem notariusz sprawdza rejestr (właściciel, hipoteki, zajęcia)
• paszport + NIE albo pełnomocnik z apostille
• nie znasz hiszpańskiego – tłumacz lub akt w dwóch kolumnach
• tego samego dnia akt trafia do rejestru
• wpis: do 15 dni roboczych od złożenia dokumentów

Cały poradnik: {LINK}

Pytania? Napisz – +48 882 819 306 (WhatsApp).'''

art=f'''<p>Masz już NIE i konto w banku (odcinek 1), wiesz, ile podatku zapłacisz (odcinek 2). Teraz najważniejszy dzień całego zakupu: podpis aktu u notariusza, a potem wpis do Rejestru Nieruchomości (Registro de la Propiedad). W Hiszpanii akt notarialny (escritura pública) formalnie nie zawsze jest obowiązkowy, ale – jak podkreśla Consejo General del Notariado – praktycznie każdy kupujący go wybiera, bo daje pewność prawną i otwiera drogę do wpisu w rejestrze. Opisujemy cały proces krok po kroku, wyłącznie na podstawie oficjalnych źródeł: notariado.org, registradores.org i przepisów opublikowanych w BOE.</p>

<h2>Krok 1. Notariusza wybierasz Ty</h2>
<p>Według Consejo General del Notariado kupujący ma prawo wybrać notariusza – niezależnie od tego, czy sprzedaje osoba prywatna, czy deweloper. Colegio de Registradores również przypomina, że strony mogą swobodnie wybrać notarię. Wynagrodzenie notariusza określa państwowa taryfa (Real Decreto 1426/1989), dlatego – jak piszą notariusze – wszyscy pobierają tyle samo za tę samą czynność. Wybór notariusza nie zmienia więc ceny, ale możesz postawić np. na kancelarię blisko nieruchomości albo taką, w której ktoś mówi w Twoim języku.</p>

<h2>Krok 2. Najpierw sprawdzenie rejestru</h2>
<p>Przed podpisaniem notariusz pobiera z Rejestru Nieruchomości informację o nieruchomości: kto jest jej właścicielem i czy jest wolna od obciążeń, czy też ciążą na niej hipoteki, zajęcia (embargos) lub inne obciążenia. Sprawdza też, czy opis nieruchomości zgadza się z danymi Katastru. Własną weryfikację (nota simple, legalność, długi) warto zrobić dużo wcześniej – jeszcze przed umową przedwstępną. Poświęcimy jej osobny odcinek.</p>

<h2>Krok 3. Dokumenty, NIE i pełnomocnictwo</h2>
<p>Na podpis zabierasz dokument tożsamości (paszport lub dowód osobisty) i numer NIE. Ustawa o notariacie (Ley del Notariado, art. 23) wymaga, żeby przy aktach dotyczących nieruchomości strony okazały numery identyfikacji podatkowej, które zostają wpisane do aktu. Jeśli nie możesz przyjechać na podpis, akt może podpisać pełnomocnik. Pełnomocnictwo sporządzone u notariusza za granicą – np. w Polsce – musi mieć apostille, a hiszpański notariusz ocenia, czy jest wystarczające do zakupu (tak wynika z rezolucji Dirección General de Seguridad Jurídica y Fe Pública publikowanych w BOE).</p>

<h2>Krok 4. Każda płatność w akcie</h2>
<p>Zgodnie z art. 24 Ley del Notariado w akcie sprzedaży nieruchomości notariusz musi wskazać, jak zapłacono cenę: czy przed podpisem, czy w momencie podpisu, w jakiej kwocie i w jaki sposób – gotówką, czekiem (bankowym lub nie), innym instrumentem albo przelewem. Instrukcja Dirección General de los Registros y del Notariado z 28 listopada 2006 r. dodaje, że notariusz dołącza do aktu okazane czeki i dokumenty potwierdzające płatność. Jeśli strona odmówi wskazania sposobu zapłaty, zostaje to odnotowane w akcie. Bez identyfikacji środków płatności akt nie zostanie wpisany do rejestru.</p>

<h2>Krok 5. Akt w języku, który rozumiesz</h2>
<p>Art. 150 Reglamento Notarial przewiduje kilka możliwości dla cudzoziemców, którzy nie znają hiszpańskiego:</p>
<ul>
<li>notariusz, który zna Twój język, tłumaczy akt ustnie i zaznacza to w akcie,</li>
<li>na Twoją prośbę akt sporządza się w dwóch kolumnach – po hiszpańsku i w drugim języku (albo dołącza się tłumaczenie),</li>
<li>jeśli notariusz nie zna Twojego języka, w podpisie uczestniczy tłumacz wskazany przez Ciebie, który również podpisuje akt.</li>
</ul>
<p>Zasada jest prosta: nie podpisuj niczego, czego nie rozumiesz.</p>

<h2>Krok 6. Dzień podpisu – co sprawdza notariusz</h2>
<p>Według materiałów Consejo General del Notariado notariusz przy podpisie m.in.:</p>
<ul>
<li>sprawdza tożsamość, zdolność i uprawnienia sprzedającego i kupującego,</li>
<li>przedstawia stan obciążeń nieruchomości,</li>
<li>potwierdza opłacenie składek wspólnoty mieszkaniowej,</li>
<li>sprawdza płatność podatku od nieruchomości (IBI) i numer katastralny,</li>
<li>informuje o świadectwie charakterystyki energetycznej,</li>
<li>weryfikuje środki płatności,</li>
<li>wyjaśnia obowiązki podatkowe i terminy oraz podział kosztów.</li>
</ul>
<p>Kto płaci notariusza? Art. 1455 Kodeksu cywilnego mówi, że koszty sporządzenia aktu ponosi sprzedający, a koszt pierwszego wypisu i wszystkie późniejsze – kupujący, chyba że strony umówią się inaczej. Dlatego warto zapisać podział kosztów już w umowie przedwstępnej.</p>

<h2>Krok 7. Tego samego dnia – do rejestru</h2>
<p>Jeszcze w dniu podpisu notariusz przesyła elektroniczną kopię aktu do Rejestru Nieruchomości. Notariusze podkreślają, że taka natychmiastowa prezentacja blokuje rejestr dla dokumentów złożonych później – np. zajęcia albo pozwu wobec sprzedającego. Wpis w dzienniku rejestru (asiento de presentación) jest ważny 60 dni roboczych. Notariusz zgłasza też elektronicznie zmianę właściciela do Katastru.</p>

<h2>Krok 8. Wpis – do 15 dni roboczych</h2>
<p>Według Colegio de Registradores do wpisu sprzedaży potrzebne są trzy dokumenty: wypis aktu notarialnego, formularz potwierdzający zapłatę podatku (w Andaluzji ITP lub AJD na formularzu 600 – patrz odcinek 2) oraz potwierdzenie złożenia deklaracji podatku plusvalía w gminie. Rejestrator sprawdza, czy umowa spełnia wymogi prawa, i dokonuje wpisu w ciągu 15 dni roboczych (art. 18 Ley Hipotecaria). Jeśli znajdzie błąd, powiadamia o nim, żeby można go było poprawić. Po wpisie dokument wraca do składającego z adnotacją rejestratora.</p>

<h2>Podsumowanie</h2>
<ul>
<li>Notariusza wybiera kupujący, taryfa jest jednakowa.</li>
<li>Przed podpisem: sprawdzenie rejestru, Katastru, IBI i opłat wspólnoty.</li>
<li>Na podpis: dokument tożsamości i NIE – albo pełnomocnik z apostille.</li>
<li>Sposób zapłaty musi być wpisany do aktu.</li>
<li>Tego samego dnia akt trafia do rejestru, wpis – do 15 dni roboczych od złożenia kompletu dokumentów.</li>
</ul>

<h2>FAQ</h2>
<h3>Czy muszę być osobiście u notariusza?</h3>
<p>Nie. Możesz udzielić pełnomocnictwa. Jeśli sporządzasz je u notariusza poza Hiszpanią, potrzebna jest apostille, a hiszpański notariusz ocenia, czy pełnomocnictwo wystarcza do zakupu.</p>
<h3>Czy deweloper może narzucić swojego notariusza?</h3>
<p>Według Consejo General del Notariado prawo wyboru notariusza ma kupujący – także wtedy, gdy sprzedającym jest deweloper.</p>
<h3>Czy u różnych notariuszy zapłacę różnie?</h3>
<p>Nie. Wynagrodzenie notariuszy i rejestratorów wynika z państwowych taryf (RD 1426/1989 i RD 1427/1989).</p>
<h3>Ile trwa wpis do rejestru?</h3>
<p>Rejestr ma 15 dni roboczych od przyjęcia kompletu dokumentów, w tym potwierdzenia zapłaty podatku.</p>
<h3>Czy akt może być po polsku?</h3>
<p>Akt sporządza się po hiszpańsku, ale na Twoją prośbę może mieć drugą kolumnę w innym języku albo dołączone tłumaczenie. Możesz też przyjść z tłumaczem.</p>

<p><em>{DISC}</em> Umówimy notariusza i tłumacza, przygotujemy dokumenty i dopilnujemy wpisu do rejestru. Zadzwoń lub napisz: +48 882 819 306 (tel. / WhatsApp).</p>

<h2>Źródła</h2>
<ul>
<li><a href="https://www.notariado.org/portal/viviendas-e-inmuebles">Consejo General del Notariado – Viviendas e inmuebles</a></li>
<li><a href="https://www.notariado.org/comprar-una-vivienda/">Consejo General del Notariado – Comprar una vivienda: cómo le pueden ayudar los notarios</a></li>
<li><a href="https://www.notariado.org/portal/documents/176535/525113/Informaci%C3%B3n+%C3%BAtil+sobre+las+gestiones+iniciales+que+se+suelen+realizar+antes+de+comprar+un+inmueble+y+sobre+las+ventajas+de+hacerlo+ante+notario+y+en+escritura+p%C3%BAblica..pdf/b4dedafb-4cfc-20d6-ebc7-0574a8b12d96?t=1581685981742">Notariado – ¿Qué debería saber antes de adquirir una vivienda?</a></li>
<li><a href="https://www.registradores.org/el-colegio/registro-de-la-propiedad">Colegio de Registradores – Registro de la Propiedad</a></li>
<li><a href="https://www.registradores.org/web/blog-corpme/-/como-se-inscribe-la-compraventa-de-una-vivienda-en-el-registro-de-la-propiedad">Colegio de Registradores – Cómo inscribir la compraventa de una vivienda</a></li>
<li><a href="https://www.boe.es/buscar/act.php?id=BOE-A-1862-4073">BOE – Ley del Notariado (art. 23 i 24)</a></li>
<li><a href="https://www.boe.es/diario_boe/txt.php?lang=es&amp;id=BOE-A-2006-21992">BOE – Instrucción DGRN z 28.11.2006 (środki płatności)</a></li>
<li><a href="https://www.boe.es/buscar/act.php?id=BOE-A-1944-6578">BOE – Reglamento Notarial (art. 150)</a></li>
<li><a href="https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763">BOE – Código Civil (art. 1455)</a></li>
<li><a href="https://www.boe.es/buscar/act.php?id=BOE-A-1989-28112">BOE – RD 1427/1989, taryfa rejestratorów</a></li>
<li><a href="https://www.boe.es/diario_boe/txt.php?lang=es&amp;id=BOE-A-2024-23145">BOE – Rezolucja DGSJFP (pełnomocnictwo zagraniczne z apostille)</a></li>
</ul>'''

post=dict(brand='lln',kind='post',tag='LLN Marbella · Poradnik',title='Notariusz i rejestr – zakup krok po kroku',status='pending',created=now,date='12.12.2026',
 why='Sobotni „Poradnik zakupu” – odcinek 3 z 10 (notariusz i rejestr), po odcinkach „NIE i konto w banku” (28.11) i „Podatki przy zakupie” (05.12). Tylko oficjalne źródła (notariado.org, registradores.org, BOE); każdy krok potwierdzony w 2 źródłach. Aplikacja ma limit plików – grafiki na GitHubie (_lln/tools/_up/'+ID+'). Zdjęcia: '+'; '.join(json.load(open('/home/claude/lln/poradnik3/photolist.json')))+'.',
 sources=sources, photo=GH+'ig-01.jpg', igImages=ig, fbImage=GH+'fb.jpg', igCaption=igCap, fbCaption=fbCap, waText=wa,
 articleTitle='Notariusz i rejestr nieruchomości w Hiszpanii – zakup krok po kroku',
 articleSlug=SLUG, articleCategory='Poradnik zakupu',
 articleTags=['notariusz w Hiszpanii','rejestr nieruchomości','escritura','zakup nieruchomości w Hiszpanii','poradnik zakupu','Costa del Sol','Andaluzja'],
 articleHtml=art)
rel=dict(brand='lln',kind='story',tag='LLN Marbella · Relacje',title=post['title']+' – relacje',status='pending',created=now,date='12.12.2026',why='Relacje na @llnmarbella',sources=[],photo='',igImages=st,fbImage='',igCaption='Relacje – 8 stories na @llnmarbella',fbCaption='')
json.dump(post,open('/home/claude/lln/poradnik3/post.json','w'),ensure_ascii=False,indent=1)
json.dump(rel,open('/home/claude/lln/poradnik3/rel.json','w'),ensure_ascii=False,indent=1)
txt=re.sub('<[^>]+>',' ',art); print('words',len(txt.split()),'wa',len(wa),'hook',len(igCap.split('\n')[0]))
for s in [igCap,fbCap,wa,art,post['title'],post['why'],sources]:
    assert '—' not in s
