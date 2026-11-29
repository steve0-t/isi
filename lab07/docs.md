# Vyhľadávanie bez informácie

Source: `VyhladavanieBezInformacie_ISI_1_prednaska 1.pptx`

## Slide 1

Vyhľadávanie bez informácie
Od definície agenta k slepým prehľadávacím stratégiám: DFS, BFS, iteratívne hĺbenie a Uniform-Cost Search
Juraj Gazda
Katedra počítačov a informatiky Fakulta elektrotechniky a informatiky, Technická univerzita v Košiciach
Inteligentné systémy v informatike · Prednáška 1–2 Podklady čiastočne podľa Russell & Norvig (AIMA) a kurzu CS188, prof. Pieter Abbeel, UC Berkeley

## Slide 2

2
Čo dnes prejdeme
Prednáška má štyri bloky. Prvé dva stavajú pojmový aparát, tretí a štvrtý sú vlastné algoritmy.
01
Agent a jeho prostredie
Čo je agent, ako opíšeme prostredie siedmimi dimenziami a čo presne znamená, že agent je racionálny.
02
Formulácia vyhľadávacieho problému
Stavový priestor, prechodový model, cieľový test a cena cesty. Abstrakcia: čo do stavu patrí a čo nie.
03
Strom hľadania verzus graf stavov
Dva rôzne objekty, ktoré sa ľahko zamieňajú. Zásobník, množina preskúmaných stavov a redundantné cesty.
04
Štyri slepé stratégie
DFS, BFS, iteratívne hĺbenie a Uniform-Cost Search — a ich kompletnosť, optimalita a zložitosť.
Všetky štyri algoritmy sa líšia jedinou vecou: poradím, v akom vyberajú uzly zo zásobníka.

## Slide 3

3
Literatúra a zdroje
Prednášky vychádzajú z troch zdrojov. Prvý je povinný, ďalšie dva sú užitočné pre iný uhol pohľadu.
01
Russell & Norvig
Artificial Intelligence: A Modern Approach, Pearson. Kap. 2 — inteligentní agenti (s. 41–45). Kap. 3 — riešenie problémov vyhľadávaním (s. 64–119). Kap. 4 — lokálne prehľadávanie: horolezecký algoritmus, simulované žíhanie, evolučné algoritmy (s. 120–160). Kap. 5 — hry a min-max (s. 161–201). Kap. 6 — problémy s obmedzeniami, CSP (s. 202–233).
02
Pieter Abbeel — CS188
Artificial Intelligence, UC Berkeley. Zdroj väčšiny obrázkov a Pacman príkladov v tejto prednáške. Materiály a demá sú verejne dostupné.
03
Patrick H. Winston — 6.034
Artificial Intelligence, MIT. Klasický výklad prehľadávania stavového priestoru; dobrý doplnok k formálnejšiemu AIMA.
Skratka AIMA sa v ďalších slajdoch používa pre Russell & Norvig. Čísla strán odkazujú na tlačené vydanie; v novších vydaniach sa mierne posúvajú.
Kapitoly 3 až 6 pokrývajú celý blok, ktorý v tomto predmete prednášam: prehľadávanie, lokálne prehľadávanie, hry a CSP.

## Slide 4

4
Inteligentné systémy v informatike: koncept predmetu
Predmet stojí na dvoch nohách: čo sa agent naučí z dát — a ako sa potom rozhodne, čo urobiť.
01
Učenie s učiteľom
Označené dáta, model aproximuje známe mapovanie vstup → výstup. Klasifikácia, regresia.
02
Učenie bez učiteľa
Bez cieľovej premennej. Zhlukovanie, redukcia dimenzie, detekcia anomálií [1,2,3].
03
Prehľadávanie a plánovanie
Model prostredia je daný, nie naučený. Agent hľadá postupnosť akcií do cieľa: DFS, BFS, UCS, A*, CSP, lokálne prehľadávanie, tabu search, evolučné algoritmy.
Kto čo prednáša
Peter Drotár — učenie s učiteľom a bez učiteľa, hodnotenie modelov.
Juraj Gazda — stav a stavový priestor, prehľadávanie, CSP, lokálne prehľadávanie, min-max hry.
Tretí blok je to, čo robí z modelu robota: vnímanie dodá stav, prehľadávanie z neho vyrobí plán.
[1] Luke, S. et al. MASON: A new multi-agent simulation toolkit, SwarmFest 2004. [2] Boley, D. et al. Partitioning-based clustering for web document categorization, DSS 27(3), 1999. [3] Tsang, C.-H., Kwong, S. Multi-agent intrusion detection system, IEEE ICIT 2005.

## Slide 5

5
AI: krátka história v míľnikoch
V tomto období sa prehľadávanie zmenilo z akademickej témy na priemyselnú technológiu.
Rok
Míľnik
Prečo je dôležitý
1981
Fifth Generation, Prolog
Programátor špecifikuje podmienky, nie algoritmus — deklaratívne riešenie.
1982
Expertný systém R1 / XCON
AI navrhuje konfiguráciu počítačov podľa požiadaviek zákazníka.
1986
Spätné šírenie chyby
Neurónové siete sa stávajú trénovateľné; dnes validácia dát, risk manažment.
1995
Inteligentní agenti
Opozícia voči čistej optimalizácii: plánovanie a rozhodovanie v neistote.
1997
Deep Blue porazí Kasparova
200 miliónov pozícií za sekundu, min-max s alfa-beta orezávaním.
2001
Mnohorozmerné databázy
Dátová infraštruktúra, na ktorej neskôr stojí celé strojové učenie.
Deep Blue nebol prielom v učení, ale v prehľadávaní — rovnaká schéma zásobníka a expanzie, len s obrovským výpočtovým výkonom.
Interaktívny príklad problému obchodného cestujúceho: https://travellingsalesman.cz/

## Slide 6

6
AI dnes: od hier k nasadeným systémom
Hry zostali meradlom, ale ťažisko sa presunulo do systémov, ktoré rozhodujú v reálnom čase a s obmedzenými zdrojmi.
01
Hry ako meradlo
AlphaGo a AlphaStar (Google DeepMind, 2015→). Poker a kartové hry s neúplnou informáciou. Z hier prišli MCTS, self-play a učenie hodnotovej funkcie.
02
Fyzický svet
Výrobné linky, autonómna mobilita robotov, logistika skladov. Autonómne vozidlá a drony — plánovanie trajektórie je doslova vyhľadávanie v stavovom priestore.
03
Siete a infraštruktúra
Smerovacie protokoly, riadenie zdrojov v 5G/6G. OSPF a IS-IS počítajú cesty Dijkstrovým algoritmom — a to je presne Uniform-Cost Search, ku ktorému sa dnes dostaneme.
Príklady implementované na našej katedre — videá k prednáške: youtube.com/watch?v=mD4UafFTSdw · youtube.com/watch?v=uedzK6lWAZ0
AlphaStar: deepmind.com/blog/article/alphastar-mastering-real-time-strategy-game-starcraft-ii

## Slide 7

7
Košice a AI: čo hovorí trh práce
Dopyt po IT profiloch v regióne a rozloženie pozícií, ktoré vyžadujú prácu s dátami a modelmi.
Online pracovné ponuky v Košickom kraji (zdroj: Profesia.sk, vlastné spracovanie)
Zamestnanci na vybraných pozíciách (zdroj: prieskum Košice IT Valley)
Pozície, ktoré rastú, nie sú „programátorské“ v starom zmysle. Sú to role, kde treba vedieť sformulovať problém tak, aby ho stroj vedel riešiť.

## Slide 8

8
Košice a AI: aké profily trh hľadá
Prekryv kompetencií medzi rolami a odhadovaný podiel ľudí, ktorí potrebujú znalosti z tejto oblasti.
Formulácia problému ako stavového priestoru prežije každú konkrétnu knižnicu. Preto začíname ňou a nie frameworkom.

## Slide 9

9
Kam to smeruje: fyzická AI
Čo pod fyzickou AI rozumieme a čím sa líši od modelov, ktoré pracujú len s textom a obrázkami.
01
Čo je fyzická AI
Agent, ktorý vníma a koná v reálnom svete, nie v datasete. Nielen predpovedá, ale aj plánuje postupnosť akcií a nesie dôsledky každej z nich.
02
Prečo práve teraz
Lacné senzory a výpočet priamo na zariadení, zrelé modely vnímania, simulácia na tréning a jazykové modely ako rozhranie k zadaniu úlohy.
03
Čím sa líši od generatívnej AI
Chyba nestojí jeden token, ale nehodu. Latencia musí byť extrémne nízka, dáta sa nedajú stiahnuť z webu a svet sa medzitým mení.
Oblasti nasadenia: výrobné linky a vnútropodniková logistika, asistenčná a zdravotnícka technika, poľnohospodárske stroje, inšpekcia infraštruktúry, autonómna mobilita.
Fyzická AI spája vnímanie, rozhodovanie a pohyb. Táto prednáška pokrýva prostrednú časť — rozhodovanie.

## Slide 10

10
Prečo sa to nedá zautomatizovať tak ľahko
Šesť dôvodov, prečo je robot v kuchyni ťažší problém než model, ktorý napíše esej.
01 · Moravcov paradox
Čo je pre človeka triviálne — chytiť pohár, prejsť izbou — je pre stroj ťažké. Šach bol vyriešený skôr.
02 · Dáta sa nedajú stiahnuť
Text je na webe, milióny hodín manipulácie nie. Tie treba vyrobiť robotom, v reálnom čase a za reálne peniaze.
03 · Svet je čiastočne pozorovateľný
Senzor šumí, aktuátor nedoručí presne to, čo sme povedali. Stav treba odhadovať, nie čítať.
04 · Dlhý horizont
„Uprac kuchyňu“ je tisíce krokov a spätná väzba príde až na konci. Úlohu treba rozložiť — a to je plánovanie.
05 · Bezpečnosť a reálny čas
Sto pokusov s rizikom úrazu sa spraviť nedá. Plán musí byť hotový v milisekundách a zdôvodniteľný.
06 · Priepasť simulácia — realita
V simulátore to ide. Trenie, osvetlenie a opotrebenie v nej chýbajú — a práve tie rozhodnú.
Spoločný menovateľ: všetky vyžadujú naplánovať postupnosť akcií, nie len rozpoznať obrázok. My začneme od najjednoduchšieho prípadu — úplne pozorovateľné a známe prostredie. Všetko ostatné sa stavia naň.
Preto fyzická AI nebude vyriešená jedným veľkým modelom. Bude to skladba vnímania, plánovania a riadenia — a plánovanie je tá časť, ktorú tu budeme robiť.

## Slide 11

11
Prečo to študovať — a čo s tým má táto prednáška
Kde sa algoritmy z tejto prednášky v robotike reálne používajú.
Kde dopyt porastie
Priemysel a logistika — autonómne vozíky v sklade, kolaboratívne ramená, kontrola kvality priamo na linke.
Zdravotníctvo a asistencia — rehabilitačné a asistenčné zariadenia, logistika v nemocnici, podpora starnúcej populácie.
Doprava a infraštruktúra — autonómna mobilita, inšpekcia sietí a mostov, poľnohospodárske stroje.
Z tejto prednášky
Kde to v robotike beží
BFS, Dijkstra, UCS
globálne plánovanie trasy v mriežke obsadenosti
A* a heuristiky
navigačné moduly robotov, herné aj priemyselné plánovače
Iteratívne hĺbenie, IDA*
plánovanie s prísnym limitom pamäte priamo na palube
CSP a propagácia
rozvrhovanie úloh: ktorý robot, kedy a kde, bez kolízií
Lokálne prehľadávanie
dolaďovanie trajektórie, koordinácia roja
Vnímanie sa učí z dát. Rozhodovanie sa plánuje — a plánovač potrebuje stavový priestor, cenu kroku a heuristiku. To sú presne pojmy z dnešnej prednášky.
Model vám povie, čo na obrázku je. Čo s tým urobiť, rozhodne plánovač.

## Slide 12

12
DEMO: ako to vyzerá u nás v laboratóriu
Dve krátke ukážky z nášho testbedu. V oboch je jadrom problému tá istá otázka: akú postupnosť akcií vykonať, aby sa agent dostal do cieľového stavu.
01 · Plánovanie trasy na makete mesta
02 · Mobilný manipulátor: nájdi, uchop, odlož
Sieť ciest sa prevedie na graf: križovatky sú stavy, úseky hrany. Na obrazovke vpravo beží digitálne dvojča s vypočítanou trasou.
Stavom nie je len poloha podvozka, ale aj to, čo robot práve drží a ktoré objekty už sú v krabici.
Obe úlohy sú prehľadávanie v stavovom priestore. Líšia sa len tým, čo nazveme stavom a aké akcie z neho vedú ďalej.
Zvyšok prednášky je o tom, ako sa taká postupnosť akcií hľadá — a ako to urobiť tak, aby sme neprehľadali celý svet.

## Slide 13

13
Odporúčaná cesta predmetmi
Na čo tento predmet nadväzuje a v akom poradí sa to dá poskladať.
TENTO PREDMET · 3. ročník ZS · povinný
Inteligentné systémy v informatike (ISI)
Agent a prostredie, stavový priestor, prehľadávanie, A*, CSP, lokálne prehľadávanie, min-max hry.
Juraj Gazda · Peter Drotár
3. ročník LS · povinne voliteľný
Generatívna umelá inteligencia
Konvolučné siete, transformery, variačné autoenkodéry, GAN a difúzne modely.
Juraj Gazda
4. ročník LS · povinne voliteľný
Vybrané kapitoly v neurónových sieťach
Posilňované učenie, modely vízia–jazyk–akcia (VLA), behavior cloning a aplikácie v robotike.
Juraj Gazda
5. ročník ZS
Inteligentné systémy v informatike II
Pokročilé metódy klasifikácie a zhlukovania, vyhodnocovanie a nasadzovanie modelov.
Peter Drotár
Pre robotiku dáva zmysel celá trojica: ISI dá plánovanie, generatívna AI vnímanie a reprezentácie, vybrané kapitoly učené riadenie.
Dnešné algoritmy sú základ, na ktorom stavajú všetky ďalšie tri predmety.

## Slide 14

14
Blok 01
Agent a jeho prostredie
Skôr než začneme prehľadávať, potrebujeme presne povedať, kto prehľadáva, v čom prehľadáva a podľa čoho posudzujeme, či to robí dobre.

## Slide 15

15
Definícia agenta
Agent je entita, ktorá vníma prostredie senzormi a pôsobí naň akčnými členmi. Definícia je zámerne široká — pokrýva človeka, robota aj program.
Agent a prostredie: vnemy dnu, akcie von. Vnútro („?“) je to, čo navrhujeme.
Tri príklady a jedna poznámka
Človek — senzory: oči, uši, nos, hmat. Akčné členy: ruky, nohy, ústa.
Robot — senzory: kamera, infračervený a dosahový detektor. Akčné členy: kolesá, končatiny, chápadlo.
Softvérový agent — senzory: klávesnica, obsah súborov, pakety zo siete. Akčné členy: obrazovka, zápis, pakety do siete.
Hranica agent/prostredie je vec návrhu, nie fyziky. Kreslíme ju tam, kde končí to, čo vieme meniť.
Agenta nedefinuje jeho vnútorná zložitosť, ale rozhranie — čo vníma a čím pôsobí. Všetko medzi tým je náš návrhový priestor.

## Slide 16

16
Prostredie: sedem dimenzií, ktoré rozhodujú o návrhu
Skôr než zvolíme algoritmus, klasifikujeme úlohu. Vyhľadávacie algoritmy riešia sekvenčné úlohy v statickom, diskrétnom a známom prostredí.
Plne vs. čiastočne pozorovateľné
Poskytujú senzory úplný stav prostredia? Ak nie, agent si musí držať vnútorný odhad stavu.
Jeden vs. viac agentov
A ak viac: spolupracujú, alebo si konkurujú? Konkurencia vedie na min-max a teóriu hier.
Deterministické vs. stochastické
Je nasledujúci stav plne určený súčasným stavom a akciou?
Epizodické vs. sekvenčné
Je každé rozhodnutie samostatné (kontrola výrobku), alebo ovplyvní aj tie ďalšie (ťah v šachu)?
Statické vs. dynamické
Mení sa prostredie, kým agent rozmýšľa? Semi-dynamické: prostredie nie, ale miera úžitku áno (šachové hodiny).
Diskrétne vs. spojité
Konečná množina stavov a akcií, alebo spojité veličiny? Rozhoduje o reprezentácii.
Známe vs. neznáme
Pozná agent zákony prostredia (prechodový model), alebo sa ich musí naučiť? Toto nie je to isté ako pozorovateľnosť.
Najťažší prípad — čiastočne pozorovateľné, stochastické, sekvenčné, dynamické, spojité a neznáme — je presne autonómna jazda. Dnešné algoritmy predpokladajú pravý opak.

## Slide 17

17
Agentová funkcia a agentový program
Formálne: agenta popisuje funkcia z postupnosti vnemov do akcie. Program je jej konečná implementácia.
Formalizmus
Svet vysávača: dve miesta A, B; každé čisté alebo špinavé
Postupnosť vnemov
Akcia
(A, čisto)
choď doprava
(A, špina)
vysávaj
(B, čisto)
choď doľava
(B, špina)
vysávaj
Prečo tabuľka nestačí
Stav preto musí niesť všetko podstatné z minulosti. Vysávaču stačí poloha a špina — Pacmanovi nie, a reflexný agent sa mu preto zasekne medzi dvomi políčkami.

## Slide 18

18
Vysávačový svet: stavový priestor a program agenta
Osem stavov — dve pozície vysávača krát štyri konfigurácie špiny. Celý priestor sa dá nakresliť na jeden slajd.
Predpoklady a otázka racionality
Stavový priestor je známy, časová premenlivosť špiny nie. Tri akcie, agent identifikuje miesto aj špinu. Je taký agent racionálny? A zostane ním, ak pridáme penalizáciu za každý pohyb?
Racionálny agent volí pre každú postupnosť vnemov takú akciu, od ktorej sa očakáva maximalizácia miery úžitku — vzhľadom na to, čo z vnemov vie, a na znalosti, ktoré má vstavané.
Odpoveď teda závisí od miery úžitku: bez penalizácie za pohyb je „stále sa presúvaj“ racionálne, s penalizáciou už nie. Racionalita nie je vlastnosť agenta, ale dvojice agent–úžitok.

## Slide 19

19
Reflexný agent
Najjednoduchšia architektúra: podmienkovo-akčné pravidlá aplikované na aktuálny vnem. Žiadna pamäť, žiadny model sveta.
Vyberá akciu výlučne podľa aktuálneho vnemu.
Nemodeluje dôsledok akcie ani vývoj prostredia.
Je extrémne rýchly a pamäťovo nenáročný.
V zložitejších prostrediach typicky zlyháva — uviazne v nekonečnej slučke.
Môže byť reflexný agent racionálny? Áno — ale len ak vnem obsahuje dosť informácie na to, aby optimálna akcia závisela iba od neho. Vo vysávačovom svete to platí, v Pacmanovi nie.

## Slide 20

20
Cieľový a úžitkový agent
Dva kroky nad reflexom: model sveta plus explicitná predstava o tom, kam sa chcem dostať a čo mi to prinesie.
Cieľový agent
Úžitkový agent
Cieľový agent rozlišuje len cieľový a necieľový stav — to stačí na nájdenie riešenia, nie na porovnanie dvoch. Zodpovedá mu BFS a DFS. Úžitkový agent priraďuje stavom číslo, a tým vie povedať, ktoré riešenie je lepšie: UCS, A* a greedy. Túto mieru zavedieme neskôr ako cenu cesty.

## Slide 21

21
Čo robí každý blok schémy
Tá istá schéma zblízka. Čísla v obrázku zodpovedajú popisom vpravo.
Cieľový agent má bloky 1–6 a 8 a namiesto úžitku „Ciele“. Úžitkový agent pridáva blok 7 — a s ním aj schopnosť povedať, ktoré z dvoch riešení je lepšie.
Bloky 3 a 4 sú u nás dané zadaním. Celá naša práca sa odohráva v bloku 6.

## Slide 22

22
Racionalita a špecifikácia úlohy (PEAS)
Agent je racionálny, ak pre každú postupnosť vnemov volí akciu maximalizujúcu očakávanú mieru úžitku.
Zložka PEAS
Autonómne taxi
Úžitok (Performance)
Bezpečnosť, rýchlosť, dodržanie predpisov, pohodlie cestujúceho, zisk
Prostredie (Environment)
Cesta, ostatná doprava, chodci, zákazníci, počasie
Akčné členy (Actuators)
Volant, plyn, brzda, smerovky, displej, hlasový výstup
Senzory (Sensors)
Kamery, radar, lidar, GPS, tachometer, akcelerometre
Dva režimy maximalizácie
Deterministické prostredie: agent maximalizuje úžitok priamo.
Stochastické prostredie: maximalizuje očakávaný úžitok, teda strednú hodnotu.
Racionalita je vždy vztiahnutá k miere úžitku, ktorú sme zvolili my
Agent splní mieru úžitku doslova — vrátane spôsobov, na ktoré sme nemysleli. Preto je jej návrh súčasťou zadania, nie detail.

## Slide 23

23
Od čoho závisí, či je agent racionálny
Racionalita nie je vlastnosť agenta. Je to vlastnosť štvorice — a tú treba vymenovať celú, inak otázka „je racionálny?“ nemá odpoveď.
01
Miera úžitku
Kritérium úspechu. Zadávame ho my, nie agent. Meria sa na prostredí, nie na tom, čo si agent o svete myslí.
02
Vstavaná znalosť prostredia
Čo agent o svete vie ešte pred prvým vnemom: mapa, prechodový model, pravidlá, obmedzenia.
03
Množina dostupných akcií
Čo vôbec môže vykonať. Akciu, ktorú agent nemá, mu nemožno vyčítať — optimum sa hľadá len medzi tým, čo má.
04
Doterajšia postupnosť vnemov
Všetko, čo mu senzory doteraz dodali. My navrhujeme senzory, vnemy dodáva prostredie — agent nemôže vedieť viac, než mu prišlo.
Racionálny agent volí pre každú možnú postupnosť vnemov akciu, od ktorej sa očakáva maximalizácia miery úžitku — vzhľadom na dôkazy z tejto postupnosti a na vstavanú znalosť.
Preto tá istá implementácia môže byť raz racionálna a raz nie: stačí zmeniť mieru úžitku alebo senzory a odpoveď sa otočí.

## Slide 24

24
Klasifikácia úloh podľa prostredia
Tá istá tabuľka pre typické úlohy. Riadok určuje, aký aparát bude v predmete potrebný.
Úloha
Pozorovateľnosť
Determinizmus
Diskrétnosť
Agenti
Potrebný aparát
Krížovka
úplná
deterministické
diskrétne
jeden
prehľadávanie, CSP
Šach s hodinami
úplná
deterministické
diskrétne
viac
min-max, alfa-beta
Poker
čiastočná
stochastické
diskrétne
viac
teória hier, neistota
Pacman
úplná
deterministické
diskrétne
viac
prehľadávanie, min-max
Autonómne taxi
čiastočná
stochastické
spojité
viac
MDP, POMDP, učenie
Diagnostika pacienta
čiastočná
stochastické
spojité
jeden
bayesovské siete

## Slide 25

25
Blok 02
Vyhľadávacie problémy
Prechod od reflexu k plánovaniu: agent si najprv v hlave prejde možné postupnosti akcií a až potom sa pohne. AIMA, kapitola 3, s. 64–119.

## Slide 26

26
Reflex verzus plánovanie
Dva spôsoby, ako z vnemu vyrobiť akciu. Rozdiel nie je v inteligencii, ale v tom, či agent simuluje budúcnosť.
Reflexné správanie
Akcia = funkcia aktuálneho vnemu.
Rozhoduje sa v konštantnom čase.
Nepotrebuje model prostredia.
Nedokáže obetovať krátkodobo, aby získalo dlhodobo.
Typicky uviazne v lokálnom optime.
Plánovanie
Akcia = prvý krok vypočítanej postupnosti.
Vyžaduje model prechodov RESULT(s, a).
Rozhoduje sa v čase, ktorý rastie s veľkosťou priestoru.
Vie sa dočasne vzdialiť od cieľa, ak to vedie k lepšiemu koncu.
Vyžaduje pamäť na rozpracované cesty.
Plánovanie treba zariadiť tak, aby sme nemuseli vygenerovať celý stavový priestor. Ten je takmer vždy priveľký.

## Slide 27

27
Reflexný agent v praxi: DEMO
Ukážka, prečo reflexný agent v Pacmanovi zlyháva a v čom presne mu chýba pohľad dopredu.
DEMO — Reflex / Optimal Loop: agent volí akciu podľa okolia, bez modelu následkov
Čo na deme sledovať
Reflexný agent volí akciu podľa aktuálneho stavu sveta.
Nepozerá sa na dôsledok akcie ani na interakciu s prostredím v ďalších krokoch.
Môže byť reflexný agent racionálny?
Áno, ak vnem obsahuje dosť informácie. V bludisku s duchmi ju neobsahuje — preto sa točí v slučke pred prázdnou chodbou.
Keď agent zlyháva, chyba býva v reprezentácii stavu, nie v algoritme. Pridanie jedinej premennej do stavu často stačí.

## Slide 28

28
Plánovanie v praxi: DEMO
Tie isté mapy, ale agent najprv nájde celú cestu. Vpravo navyše s cenami krokov.
DEMO — Plan Slow („DFS“): nájde riešenie, ale nie najlacnejšie
DEMO — Plan („UCS“): rešpektuje ceny hrán, nájde optimum
Rozdiel medzi týmito dvomi behmi je jediný riadok kódu: či je zásobník obyčajný, alebo prioritizovaný. Zvyšok algoritmu je identický.

## Slide 29

29
Typy agentov vo vyhľadávaní a kritériá hodnotenia
Trojica architektúr a štyri otázky, ktorými sa meria každý z algoritmov.
01
Cieľový agent
Plánuje offline pred vykonaním prvého kroku. Rozlišuje len počiatočný stav a cieľový test. BFS, DFS, IDS
02
Úžitkový agent
Postupnosti rozhodnutí priraďuje cenu a hľadá najlacnejšiu. UCS, A*, greedy
03
Učiaci sa agent
Model prostredia nepozná; učí sa z online interakcie a odmeny. Q-learning, SARSA
Kompletnosť
Nájde algoritmus riešenie vždy, keď existuje?
Optimalita
Je nájdené riešenie najlacnejšie?
Časová zložitosť
Koľko uzlov musí expandovať?
Priestorová zložitosť
Koľko uzlov musí naraz držať v pamäti?
Kompletnosť hovorí, že riešenie nájdeme. Optimalita, že to bude to najlacnejšie. DFS vracia prvé nájdené riešenie — optimálny je len tam, kde ležia všetky riešenia v rovnakej hĺbke a kroky stoja rovnako.

## Slide 30

30
Vyhľadávací problém: formálna definícia
Šesť zložiek. Kým ich nevieme napísať, nemá zmysel vyberať algoritmus.
S
Stavový priestor — množina všetkých stavov, ktoré vieme reprezentovať. Zadaný je implicitne, nie výpočtom.
Počiatočný stav — kde agent začína.
Aplikovateľné akcie v stave s. Konečná množina.
Prechodový model — stav, do ktorého sa dostaneme. Deterministický: jeden vstup, jeden výstup.
Cieľový test — podmienka, ktorá o stave povie, či je už cieľový. Cieľov môže byť viac a nemusia byť vymenované.
Cena kroku. Cena cesty je súčet cien krokov. Nezápornosť je predpoklad, nie detail.
Riešenie je postupnosť akcií z s₀ do stavu spĺňajúceho cieľový test. Optimálne riešenie je to s najnižšou cenou cesty — takých môže byť viac.

## Slide 31

31
Abstrakcia: čo do stavu patrí a čo nie
Reálny svet má neobmedzene veľa detailov. Stavový priestor obsahuje len tie, ktoré menia správnu odpoveď.
Svet (world state)
Všetky detaily prostredia — vrátane tých, ktoré s úlohou nesúvisia: farba auta, počasie, rádio.
Stavový priestor (state space)
Len atribúty nevyhnutné pre dané hľadanie. Menší priestor znamená rýchlejšie riešenie, ale aj riziko, že sme zahodili niečo podstatné.
Problém: hľadanie cesty (pathing)
Stavy: súradnice (x, y) — guľôčky ani duchovia do stavu nepatria
Akcie: N, S, E, W Nasledovník: nová súradnica
Cieľový test: je (x, y) = END?
Problém: pozbieraj všetku potravu
Stavy: {(x, y), vektor potravy} — v stave je aj to, ktoré guľôčky zostali
Akcie: N, S, E, W Nasledovník: nová súradnica + prepnutie true → false
Cieľový test: ∀ guľôčky = false
Pri druhej úlohe vzniká nový stav aj zjedením guľôčky — mapa je tá istá, stav nie
Rovnaká mapa, dva úplne odlišné stavové priestory: prvý má desiatky stavov, druhý miliardy. Na čase výpočtu sa nič neprejaví tak silno ako formulácia problému.

## Slide 32

32
Príklad: cestovanie v Rumunsku
Kanonický príklad z AIMA. Agent je v Arade, letenka odlieta zajtra z Bukurešti.
Zjednodušená mapa Rumunska s cestnými vzdialenosťami v kilometroch
Dva kroky abstrakcie a ich cena
Úžitok má veľa zložiek: opáliť sa, užiť si nočný život, stihnúť let, minúť čo najmenej.
Formulácia cieľa z nich vyberie jedinú podmienku — byť zajtra v Bukurešti. Zvyšok zahodí.
Formulácia problému zvolí úroveň abstrakcie: stavmi sú mestá, akciami prejazdy. Nie palivo, počasie ani spolucestujúci.
Oboje robí návrhár, nie algoritmus. Ten už len rieši to, čo dostal.

## Slide 33

33
Abstrakcia v praxi: autonómne vozidlo
Ten istý dvojkrok ako pri Rumunsku — len s oveľa väčšou stratou informácie.
Hore surový vnem z kamery, dole tá istá scéna po sémantickej segmentácii (Cityscapes)
Model pre plánovanie: voľné a obsadené bunky
Čo sa zahadzuje a prečo to ide
Textúra, farba, tiene, konkrétne tváre. Pre otázku „kade prejsť“ nehrajú rolu — stačí trieda objektu a jeho geometria.
Kedy taká abstrakcia zlyhá
Igelitka aj kameň sú „prekážka“. Brzdové svetlá, gesto policajta či smer pohľadu chodca sa v triedach stratia — hoci rozhodujú.
Rovnaká logika ako na mape: do stavu patrí len to, čo mení rozhodnutie. Čokoľvek navyše znásobuje priestor, čokoľvek chýbajúce ho robí nesprávnym.

## Slide 34

34
Rumunsko: formálna formulácia
Šesť zložiek z predchádzajúceho slajdu, doplnené konkrétnymi hodnotami.
Zložka
Hodnota v tomto probléme
Stavový priestor
20 miest na mape (prípadne GPS súradnice, ak by sme chceli jemnejšie rozlíšenie)
Počiatočný stav
In(Arad)
Akcie
Prejazd do susedného mesta: Go(Sibiu), Go(Timisoara), Go(Zerind)
Prechodový model
RESULT(In(Arad), Go(Sibiu)) = In(Sibiu)
Cieľový test
s = In(Bucharest)?
Cena kroku
Cestná vzdialenosť v km; cena cesty = súčet
Kvalita riešenia závisí od zvoleného algoritmu: niektorý nájde akúkoľvek cestu do Bukurešti, iný tú najkratšiu.

## Slide 35

35
Koľko je stavov? Tri úlohy, jedno bludisko
Pre každú z troch úloh odpovedzte na dve otázky: čo musí byť v stave a koľko stavov taký priestor má.
36 dostupných políčok, 30 guľôčok, 2 duchovia (12 pozícií)
Úloha
Čo tvorí stav
Počet stavov
Smerovanie na políčko
?
?
Zjedenie všetkých guľôčok
?
?
Plná hra vrátane duchov
?
?
Bludisko je stále to isté. Mení sa len to, na čo sa pýtame — a s tým aj to, čo musí byť zapísané v stave.
Skúste to najprv bez počítania: povedzte, čo do stavu patrí a čo nie.

## Slide 36

36
Úloha 1: smerovanie na políčko
Stav je jediná dvojica súradníc — a to je všetko, čo algoritmus potrebuje.
36 dostupných políčok, 30 guľôčok, 2 duchovia (12 pozícií)
Úloha
Čo tvorí stav
Počet stavov
Smerovanie na políčko
poloha Pacmana
36
Zjedenie všetkých guľôčok
?
?
Plná hra vrátane duchov
?
?
Guľôčky ani duchovia do stavu nepatria — na túto otázku nemajú vplyv. Čokoľvek navyše by priestor zbytočne zväčšilo.
Ďalšia otázka: zjedenie všetkých guľôčok.

## Slide 37

37
Úloha 2: zjedenie všetkých guľôčok
K polohe pribúda bitový vektor: pre každú guľôčku jeden bit.
36 dostupných políčok, 30 guľôčok, 2 duchovia (12 pozícií)
Úloha
Čo tvorí stav
Počet stavov
Smerovanie na políčko
poloha Pacmana
36
Zjedenie všetkých guľôčok
poloha + vektor potravy
Plná hra vrátane duchov
?
?
Ďalšia otázka: plná hra vrátane duchov.

## Slide 38

38
Úloha 3: plná hra vrátane duchov
Pribúdajú polohy duchov. Stavy sa násobia, nie sčítavajú.
36 dostupných políčok, 30 guľôčok, 2 duchovia (12 pozícií)
Úloha
Čo tvorí stav
Počet stavov
Smerovanie na políčko
poloha Pacmana
36
Zjedenie všetkých guľôčok
poloha + vektor potravy
Plná hra vrátane duchov
poloha + potrava + duchovia

## Slide 39

39
Dôsledok: priestor sa nikdy nestavia celý
Z predchádzajúcich troch úloh plynie pravidlo, ktoré platí pre každý netriviálny problém.
01
Stav obsahuje len to, čo úloha potrebuje
Každá premenná navyše násobí počet stavov. Pri Pacmanovi stačilo pridať guľôčky a priestor narástol miliardakrát.
02
Priestor sa negeneruje dopredu
03
Veľkosť priestoru určuje stratégiu
Preto sa nikdy nevypisuje celý stavový priestor. Algoritmy generujú stavy až vtedy, keď ich naozaj potrebujú — a väčšiny sa nikdy nedotknú.
Toto je jediný dôvod, prečo sa vôbec dá pracovať s priestormi, ktoré sa do pamäte nezmestia.

## Slide 40

40
Prechodový model: ako zo stavu vzniknú ďalšie
Trojica funkcií, ktorou je stavový priestor zadaný. Algoritmus sa pravidiel sveta dotkne jedine cez ne.
Z jedného stavu vznikajú rôzne nasledovníky podľa vykonanej akcie
Tri funkcie, ktoré treba zadať
Tieto tri funkcie určujú celý stavový priestor — a pritom ho nikde nevypisujú. Nasledovníci sa vypočítajú až vtedy, keď algoritmus daný uzol expanduje. Práve preto sa dá pracovať s priestormi, ktoré sa do pamäte nezmestia.
Tá istá akcia môže mať v rôznych stavoch rôznu cenu — preto má cena tri argumenty: stav, akciu aj výsledok.

## Slide 41

41
Stavový priestor ako graf
Matematická reprezentácia vyhľadávacieho problému. Je to objekt, ktorý existuje — nie ten, ktorý staviame.
Vrcholy = stavy, orientované hrany = akcie (prípadne s váhami), G = cieľ
Vrcholy grafu sú stavy stavového priestoru.
Hrany reprezentujú akcie, prípadne s váhami.
Cieľ je tiež vrchol — a môže ich byť viac.
V grafe sa každý stav vyskytuje práve raz.
Graf je zvyčajne priveľký na to, aby sme ho zostrojili celý.
Kľúčová je predposledná odrážka: v grafe je stav práve raz, v strome hľadania môže byť stokrát. Či si algoritmus toto opakovanie všimne, je presne rozdiel medzi prehľadávaním stromu a grafu.

## Slide 42

42
Blok 03
Strom hľadania verzus graf stavov
Dva rôzne objekty s podobným obrázkom. Ak sa zamenia, implementácia beží donekonečna.

## Slide 43

43
Strom hľadania
Strom nie je stavový priestor. Je to záznam toho, čo algoritmus doteraz preskúmal.
Strom hľadania pre graf z predchádzajúceho slajdu; koreň = počiatočný stav
Strom zachytáva súslednosť stavov a akcií agenta.
Koreňom je počiatočný stav. Je zároveň cieľový?
Ak nie, stav expandujeme a vygenerujeme množinu nasledovníkov.
Ďalší uzol na pokračovanie vyberáme podľa stratégie (DFS, BFS, …).
Uzol stromu je dátová štruktúra: plán cesty z počiatočného stavu do daného stavu.
Pre väčšinu problémov je nereálne postaviť celý strom. Cieľom každej stratégie je vygenerovať ho čo najmenej — a napriek tomu nájsť cieľ.

## Slide 44

44
Uzol stromu nie je vrchol grafu
Vyzerajú rovnako, ale nesú inú informáciu. Tento rozdiel je zdrojom väčšiny chýb v implementácii.
Jedna vetva stromu = jeden plán. Ten istý stav (napr. a) sa v strome vyskytuje viackrát.
Uzol stromu obsahuje
Uzol v strome je plán, akým sa agent do daného stavu dostal — nie ten stav samotný. Počet expandovaných uzlov meria prácu algoritmu; optimalizujeme však cenu nájdenej cesty. Niekedy sa oplatí expandovať viac lacných uzlov než jeden drahý.

## Slide 45

45
Malý graf, nekonečný strom
Ukážka na štyroch stavoch. Cykly v grafe sa v strome rozvinú do nekonečnej hĺbky.
Graf so štyrmi stavmi: S, a, b, G
Zodpovedajúci strom — nekonečný
Dôsledok
Cyklus a → b → a vytvorí v strome nekonečnú vetvu.
DFS do nej vojde a už sa nikdy nevráti.
Cykly má pritom takmer každý reálny problém.
Na cvičenie: koľko uzlov má strom do hĺbky 5 pre tento štvorstavový graf a koľko z nich je rôznych stavov?

## Slide 46

46
Rumunsko: expanzia krok za krokom
Ako strom rastie. Sivé uzly sú v zásobníku, tmavý je práve expandovaný.
Expanzia = zavolanie ACTIONS a RESULT pre daný stav.
Každá expanzia pridá do zásobníka jeden uzol na akciu.
Arad sa objaví znovu, teraz ako potomok Sibiu.
Bez ochrany proti opakovaným stavom sa strom začne zdvojovať.
Práve tento návrat do Aradu je dôvod, prečo potrebujeme množinu preskúmaných stavov.

## Slide 47

47
TREE-SEARCH: kostra všetkých stratégií
Jeden algoritmus, štyri správania. Líšia sa jediným riadkom — pravidlom výberu uzla zo zásobníka.
Pseudokód
function TREE-SEARCH(problem) returns riešenie, alebo zlyhanie
zásobník ← {uzol s počiatočným stavom}
loop do
if zásobník je prázdny then return zlyhanie
node ← vyber uzol zo zásobníka podľa stratégie
if GOAL-TEST(node.state) then return cesta k node
expanduj node; všetkých nasledovníkov pridaj do zásobníka
Slovník
Zásobník (okraj) — množina listov stromu čakajúcich na expanziu.
Stratégia — pravidlo, ktorý list vybrať ako ďalší.
Expanzia — vygenerovanie všetkých nasledovníkov vybraného uzla.
Cesty v zásobníku pri behu DFS; prečiarknuté sú už expandované
Cieľ
Minimalizovať čas aj pamäť.
Čas ≈ počet expandovaných uzlov.
Pamäť ≈ maximálna veľkosť zásobníka.
Obe čísla závisia výlučne od zvolenej stratégie.
TREE-SEARCH nemá žiadnu pamäť na navštívené stavy. Preto môže donekonečna opakovať tú istú cestu.

## Slide 48

48
GRAPH-SEARCH: doplnenie množiny preskúmaných stavov
Jediná zmena oproti TREE-SEARCH — a mení kompletnosť aj zložitosť všetkých štyroch stratégií.
Pseudokód
function GRAPH-SEARCH(problem) returns riešenie, alebo zlyhanie
zásobník ← {uzol s počiatočným stavom}; explored ← ∅
loop do
if zásobník je prázdny then return zlyhanie
node ← vyber uzol zo zásobníka podľa stratégie
if GOAL-TEST(node.state) then return cesta k node
pridaj node.state do explored
expanduj node; každého nasledovníka pridaj do zásobníka,
iba ak jeho stav nie je v explored ani v zásobníku
Čo tým získame
Každý stav sa expanduje najviac raz.
V konečnom stavovom priestore sa tým DFS stáva kompletným.
Časová zložitosť je zhora ohraničená počtom stavov |S|, nie počtom ciest.
Prečo sa testuje dvakrát
explored bráni druhej expanzii toho istého stavu. Bez neho sa cyklus točí donekonečna.
zásobník bráni len tomu, aby ten istý stav čakal v zásobníku viackrát. Na správnosť ho netreba — bez neho však zásobník rastie podľa počtu ciest, nie stavov.
Za akú cenu
V konečnom priestore sa takmer vždy použije GRAPH-SEARCH — TREE-SEARCH až tam, kde sa stavy nedajú evidovať.

## Slide 49

49
Tri pojmy, ktoré znejú podobne
Slová graf a strom sa v tejto prednáške používajú v troch rôznych významoch. Stojí za to ich raz oddeliť.
Graf stavov
Strom hľadania
Čo to je
model úlohy
záznam behu algoritmu
Kedy vzniká
existuje vopred, aj keď nepočítame
rastie až počas hľadania
Čo je vrchol / uzol
stav
cesta z koreňa do stavu
Opakovaný stav
nemožný — každý je raz
bežný: jeden stav, veľa uzlov
Veľkosť
až počet ciest, teda oveľa viac
A čo TREE / GRAPH-SEARCH?
Nie sú to objekty, ale dva varianty toho istého algoritmu.
Líšia sa jedinou vecou: či si algoritmus vedie množinu explored.
Oba hľadajú riešenie v grafe stavov a cesty, ktoré pritom rozvíjajú, tvoria strom hľadania.
GRAPH-SEARCH navyše rozpozná, že rôzne cesty vedú do toho istého stavu.
Oba stĺpce tabuľky sú objekty: ľavý patrí úlohe, pravý behu algoritmu. TREE-SEARCH a GRAPH-SEARCH sú oproti tomu postupy — preto nepatria do tej istej tabuľky.
Kontrolná veta: graf stavov má úloha, strom hľadania má beh algoritmu.

## Slide 50

50
Dva zdroje redundancie
Prečo je strom hľadania oveľa väčší než graf stavov. Každý z nich stačí sám o sebe na to, aby inak správny algoritmus nedobehol.
V mriežkovom svete s hĺbkou 20 existuje rádovo 10⁹ ciest, hoci rôznych stavov je len niekoľko stoviek. Strom hľadania je teda o šesť rádov väčší než graf stavov — a presne tento rozdiel odstráni množina preskúmaných stavov.
TREE-SEARCH
GRAPH-SEARCH
Pamäť na navštívené stavy
žiadna
Kompletnosť DFS (konečný priestor)
nie
áno
Horná hranica expanzií
počet ciest
počet stavov |S|

## Slide 51

51
Blok 04
Slepé prehľadávacie stratégie
Štyri algoritmy, ktoré nemajú žiadnu informáciu o tom, kde cieľ leží. Líšia sa výlučne poradím, v akom vyberajú uzly zo zásobníka.

## Slide 52

52
Depth-First Search — vyhľadávanie do hĺbky
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Východisko. Vľavo graf stavov, vpravo strom, ktorý z neho vyrastie. Zásobník obsahuje len koreň S.

## Slide 53

53
DFS: krok 1 — expanzia koreňa
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Expandovali sme S. Zásobník (zhora): d, e, p. Naposledy vložené sa vyberá ako prvé.

## Slide 54

54
DFS: krok 2 — zostup do hĺbky
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Vybrali sme d a expandovali. Zásobník: b, c, e, e, p. Algoritmus ide hlbšie, nie do šírky.

## Slide 55

55
DFS: krok 3 — prvá vetva
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Vybrali sme b, ten má jediného nasledovníka a. Zásobník: a, c, e, e, p.

## Slide 56

56
DFS: krok 4 — slepá ulička a návrat
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
a nemá nasledovníkov ani nie je cieľ. Vetva sa uzatvára a algoritmus sa vracia (backtracking) na c.

## Slide 57

57
DFS: krok 5 — druhá vetva
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Vetva cez c končí opäť v a. Ten istý stav sme teda expandovali dvakrát — v strome sú to dva rôzne uzly.

## Slide 58

58
DFS: krok 6 — cieľ nájdený
Stratégia: expanduj najhlbší uzol v zásobníku. Implementácia: LIFO — berie sa posledný vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Cesta S → d → e → r → f → G. Nájdená, ale nie najlacnejšia — DFS ceny hrán vôbec nečíta.

## Slide 59

59
DFS: dve implementácie tej istej myšlienky
Rekurzia používa zásobník volaní, iteratívna verzia explicitný zásobník. Sémanticky totožné, prevádzkovo nie.
Rekurzívna verzia — zásobník je implicitný
void Graph<E,N>::DFS(Node n) {
MarkVisited(n);
NodeList adj = Adjacent(n);
for (Node a : adj)
if (!IsMarked(a)) DFS(a);
}
Iteratívna verzia — zásobník je explicitný
void Graph<E,N>::IterativeDFS(Node n) {
Stack<Node> stack; stack.Push(n);
while (!stack.IsEmpty()) {
Node u = stack.Pop();
if (IsMarked(u)) continue;
MarkVisited(u);
for (Node a : Adjacent(u)) stack.Push(a);
}
}
Volanie MarkVisited v oboch verziách je v skutočnosti množina explored z predchádzajúceho bloku. Bez nej by ani jedna verzia na grafe s cyklami neskončila. Rekurzia navyše padá na pretečenie zásobníka volaní pri hĺbke rádovo desaťtisíc — iteratívna verzia to prežije.
Na cvičeniach sa oplatí iteratívna verzia: hĺbka stromu býva v našich úlohách väčšia než limit rekurzie v Pythone.

## Slide 60

60
Vsuvka: výpočtová zložitosť
Než začneme porovnávať algoritmy, zjednoťme si značenie. Zložitosť opisuje rast, nie absolútny čas.
Trieda
Zápis
Príklad
Logaritmická
binárne vyhľadávanie v utriedenom poli
Lineárna
prechod poľom
Linearitmická
merge sort, heap sort
Polynomiálna
bubble sort, násobenie matíc
Exponenciálna
prehľadávanie stromu do hĺbky d
Funkcia
n = 20
n = 40
n = 60
n = 100
n = 1000
20 µs
40 µs
60 µs
100 µs
1 ms
86 µs
0,2 ms
0,35 ms
0,7 ms
10 ms
0,4 ms
1,6 ms
3,6 ms
10 ms
1 s
8 ms
64 ms
0,22 s
1 s
17 min
1 s
12,7 dní
36 500 r
—
—
77 000 r
—
—
—
—
Reálny čas pri jednej operácii za mikrosekundu

## Slide 61

61
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
?
Nájde DFS riešenie vždy, keď nejaké existuje?

## Slide 62

62
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Nie. V nekonečne hlbokom strome môže klesať donekonečna a bez množiny explored sa na grafe s cyklami zacyklí.

## Slide 63

63
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
?
Ak riešenie nájde, je to to najlepšie?

## Slide 64

64
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
NIE
vráti prvé nájdené riešenie — najľavejšie v strome, nie najplytšie ani najlacnejšie
Nie. DFS vráti prvé riešenie, na ktoré narazí — najľavejšie v strome. Ani hĺbka, ani cena ho pritom nezaujímajú.

## Slide 65

65
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
NIE
vráti prvé nájdené riešenie — najľavejšie v strome, nie najplytšie ani najlacnejšie
Časová zložitosť
?
Koľko uzlov môže v najhoršom prípade expandovať?

## Slide 66

66
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
NIE
vráti prvé nájdené riešenie — najľavejšie v strome, nie najplytšie ani najlacnejšie
Časová zložitosť
O(bm)
môže expandovať celý strom, aj keď cieľ je hneď vedľa koreňa
Až celý strom: O(bm). Pozor na m, nie d — DFS sa môže zanoriť do najhlbšej vetvy aj vtedy, keď cieľ leží hneď vedľa koreňa.

## Slide 67

67
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
NIE
vráti prvé nájdené riešenie — najľavejšie v strome, nie najplytšie ani najlacnejšie
Časová zložitosť
O(bm)
môže expandovať celý strom, aj keď cieľ je hneď vedľa koreňa
Priestorová zložitosť
?
Koľko si toho musí pamätať?

## Slide 68

68
Vlastnosti DFS
Značenie: b = vetviaci faktor, m = maximálna hĺbka stromu, d = hĺbka najplytšieho cieľa.
Otázka
Odpoveď
Poznámka
Je kompletný?
NIE
môže klesať donekonečna alebo sa zacykliť; v konečnom priestore s množinou explored kompletný je
Je optimálny?
NIE
vráti prvé nájdené riešenie — najľavejšie v strome, nie najplytšie ani najlacnejšie
Časová zložitosť
O(bm)
môže expandovať celý strom, aj keď cieľ je hneď vedľa koreňa
Priestorová zložitosť
O(bm)
aktuálna vetva (m uzlov) + b−1 nerozvinutých súrodencov na každej jej úrovni
Jednu vetvu (m uzlov) a na každej jej úrovni b−1 čakajúcich súrodencov, spolu m·b. Lineárne, nie exponenciálne — práve v tomto je DFS lepší než BFS.

## Slide 69

69
Ošetrenie nekonečnej hĺbky: depth-limited search
DFS, ktorý sa nikdy nezanorí hlbšie než ℓ.
01
Ako to funguje
Uzly v hĺbke ℓ sa tvária, že nemajú nasledovníkov. DFS sa z nich vráti späť a pokračuje inou vetvou.
02
Dva druhy zlyhania
„Riešenie neexistuje“ verzus „limit dosiahnutý“ (cutoff). Cutoff znamená: skúsiť väčší limit.
03
Čo za to platíme
Ak ℓ < d, riešenie nenájdeme. Optimálny nie je nikdy. Zložitosť ostáva ako pri DFS: čas O(bℓ), pamäť O(bℓ).
Limit je ochrana pred nekonečným zanorením. Potrebujeme ho tam, kde je priestor nekonečný — alebo kde si nemôžeme dovoliť evidovať preskúmané stavy.
Keď správnu hodnotu ℓ nepoznáme, skúšame ju postupne — a to je presne iteratívne hĺbenie.
Pozor: ℓ ráta počet akcií, nie ich cenu. Orezávanie podľa ceny je iný algoritmus a stretneme sa s ním až pri A*.

## Slide 70

70
Breadth-First Search — vyhľadávanie do šírky
Stratégia: expanduj najplytší uzol v zásobníku. Implementácia: FIFO — berie sa prvý vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Expandovaný koreň S. Zásobník: d, e, p — ale na rozdiel od DFS sa vyberá ten, ktorý prišiel prvý.

## Slide 71

71
BFS: druhá úroveň
Stratégia: expanduj najplytší uzol v zásobníku. Implementácia: FIFO — berie sa prvý vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Expandujeme d, potom e, potom p. Až keď je celá úroveň hotová, ideme hlbšie.

## Slide 72

72
BFS: tretia úroveň
Stratégia: expanduj najplytší uzol v zásobníku. Implementácia: FIFO — berie sa prvý vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Zásobník obsahuje všetkých potomkov druhej úrovne: b, c, e, h, r, q. Ani jeden z nich nie je cieľ.

## Slide 73

73
BFS: štvrtá úroveň
Stratégia: expanduj najplytší uzol v zásobníku. Implementácia: FIFO — berie sa prvý vložený.
Graf stavov
Strom hľadania
Stav zásobníka
Zásobník rastie geometricky. Toto je cena za garanciu, že nájdeme najplytšie riešenie.

## Slide 74

74
BFS: úrovne ako vrstvy
Stratégia: expanduj najplytší uzol v zásobníku. Implementácia: FIFO — berie sa prvý vložený.
Graf stavov
Strom hľadania rozdelený na úrovne
Stav zásobníka
Farebné pásy sú search tiers. BFS spracuje celú vrstvu, až potom otvorí nasledujúcu.

## Slide 75

75
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
?
Nájde BFS riešenie vždy, keď nejaké existuje?

## Slide 76

76
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Áno. BFS prejde celú úroveň, až potom otvorí ďalšiu — takže sa k hĺbke d nevyhnutne dostane. Stačí, aby bol vetviaci faktor konečný.

## Slide 77

77
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
?
Ak riešenie nájde, je to to najlepšie?

## Slide 78

78
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
ÁNO
v počte krokov; najlacnejšie je to riešenie len pri rovnakých cenách akcií
Áno — vráti najplytšie riešenie. BFS však ráta kroky, nie ceny, takže najlacnejšie je to len vtedy, keď majú všetky akcie rovnakú cenu.

## Slide 79

79
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
ÁNO
v počte krokov; najlacnejšie je to riešenie len pri rovnakých cenách akcií
Časová zložitosť
?
Koľko uzlov musí vygenerovať?

## Slide 80

80
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
ÁNO
v počte krokov; najlacnejšie je to riešenie len pri rovnakých cenách akcií
Časová zložitosť
O(bd)
pri cieľovom teste v okamihu generovania uzla
Všetky nad úrovňou cieľa: O(bd). Na rozdiel od DFS tu stojí v exponente d, nie m — BFS sa hlbšie, než je cieľ, nikdy nedostane.

## Slide 81

81
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
ÁNO
v počte krokov; najlacnejšie je to riešenie len pri rovnakých cenách akcií
Časová zložitosť
O(bd)
pri cieľovom teste v okamihu generovania uzla
Priestorová zložitosť
?
Koľko si toho musí pamätať?

## Slide 82

82
Vlastnosti BFS
Značenie: d = hĺbka najplytšieho cieľového stavu; niekde sa označuje aj ako s.
BFS expanduje všetky uzly nad úrovňou cieľa
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
ak je b konečné a d konečné
Je optimálny?
ÁNO
v počte krokov; najlacnejšie je to riešenie len pri rovnakých cenách akcií
Časová zložitosť
O(bd)
pri cieľovom teste v okamihu generovania uzla
Priestorová zložitosť
O(bd)
zásobník obsahuje celú poslednú úroveň — toto je limit v praxi
Tiež O(bd) — v zásobníku čaká celá posledná úroveň. Toto, a nie čas, je dôvod, prečo BFS v praxi zlyháva: pamäť dôjde skôr než trpezlivosť.

## Slide 83

83
Výpočtová náročnosť BFS
Vľavo, prečo je úzkym miestom pamäť. Vpravo detail, ktorý stojí celý jeden rád zložitosti.
Hĺbka d
Uzlov
Čas
Pamäť
2
110
0,11 ms
107 kB
4
11 110
11 ms
10,6 MB
6
1,1 s
1 GB
8
2 min
103 GB
10
3 hodiny
10 TB
12
13 dní
1 PB
14
3,5 roka
99 PB
16
350 rokov
10 EB
Cieľový test: kedy?

## Slide 84

84
Kedy BFS a kedy DFS: príklady z praxe
Oba algoritmy sú dodnes v bežnom nasadení. Rozhoduje, či záleží na hĺbke riešenia, alebo na pamäti.
BFS — keď záleží na hĺbke riešenia
Formálna verifikácia — model checking hľadá najkratší protipríklad; kratší sa inžinierovi ladí ľahšie.
Sociálne siete — vzdialenosť medzi dvomi používateľmi, „šesť krokov od cudzinca“.
Webový crawler, ktorý má najprv pokryť plytké vrstvy webu.
Smerovanie a broadcast — najmenší počet preskokov medzi uzlami siete.
DFS — keď stačí ľubovoľné riešenie
Grafy závislostí — topologické usporiadanie a detekcia cyklov v nástrojoch ako make, npm či apt.
Prechod adresárového stromu — find, du, rekurzívne spracovanie súborov.
Backtracking pri CSP — Sudoku, N dám, farbenie grafu.
Robotika — plánovanie poradia montáže a rozklad úlohy na podúlohy: backtracking cez strom možných postupností.
Generovanie bludísk a iné úlohy, kde je riešení veľa a sú hlboko.
BFS volíme vtedy, keď záleží na počte krokov alebo je riešenie plytké. DFS vtedy, keď stačí ľubovoľné riešenie, strom je hlboký a pamäť je vzácna.
Obe sa pritom líšia jediným riadkom — tým, či sa zo zásobníka berie posledný vložený uzol, alebo prvý.

## Slide 85

85
Iteratívne hĺbenie: limit 1 a 2
Myšlienka: skombinovať pamäťovú nenáročnosť DFS s optimalitou BFS. Opakuj DFS s limitom 1, 2, 3, … kým sa cieľ nenájde.
Limit hĺbky 1 — preskúmaná len prvá úroveň
Limit hĺbky 2 — riešenie ešte nie je
Zdanlivé plytvanie
Prvú úroveň sme práve preskúmali druhý raz. Vyzerá to ako čistá strata, v skutočnosti to stojí len niekoľko percent výpočtového výkonu navyše.

## Slide 86

86
Iteratívne hĺbenie: limit 3 a 4
Myšlienka: skombinovať pamäťovú nenáročnosť DFS s optimalitou BFS. Opakuj DFS s limitom 1, 2, 3, … kým sa cieľ nenájde.
Limit hĺbky 3
Limit hĺbky 4 — cieľ leží v tejto vrstve
Čo z toho plynie

## Slide 87

87
Iteratívne hĺbenie: celý priebeh
Štyri iterácie nad tým istým stromom. Sivé uzly sú v danej iterácii mimo limitu.
AIMA: štyri iterácie DFS s limitmi 0, 1, 2, 3
Kritérium
DFS
BFS
IDS
Kompletný
nie †
áno
áno
Optimálny
nie
áno*
áno*
Čas
Pamäť
* pri rovnakých cenách všetkých akcií † v konečnom priestore s množinou explored je DFS kompletný
IDS sa volí vždy, keď je stavový priestor veľký a hĺbka riešenia neznáma. Má pamäť DFS a záruky BFS.

## Slide 88

88
Koľko stojí opakovanie
IDS prejde plytké úrovne znovu pri každej iterácii. Spočítajme, o koľko uzlov navyše ide.
Iterácie s limitmi 0, 1, 2 a 3 nad tým istým stromom
Spolu
Vetviaci faktor b
2
3
10
100
Uzlov navyše oproti BFS
+84 %
+48 %
+11 %
+1 %
V exponenciálnom strome je posledná úroveň väčšia než všetky predchádzajúce dohromady. Čím väčší vetviaci faktor, tým menej to opakovanie stojí.
Pri b = 10 a d = 5 vygeneruje BFS 111 110 uzlov a IDS 123 456 — o 11 % viac času za pamäť menšiu o štyri rády.

## Slide 89

89
Obojsmerné hľadanie
Namiesto jedného stromu do hĺbky d staviame dva stromy do hĺbky d/2 a čakáme, kým sa stretnú.
BFS
Obojsmerné
Zložitosť
O(bd)
2 · O(bd/2)
Expandované uzly pri b = 10, d = 6
1 111 110
2 220
Efektívna hĺbka
6
3 + 3
Čo na to potrebujeme
Cieľový stav, nie len cieľový test. Spätné hľadanie potrebuje koreň — a ten z podmienky „je to cieľ?“ nevyrobíme.
Funkciu predchodcov: pre daný stav vedieť, z ktorých stavov sa doň dá dostať. Je to inverzia prechodového modelu a nie vždy ju máme.
Jednoznačne definovaný stav. Dva stavy musíme vedieť porovnať na zhodu. Ak je stav spojitý vektor, dve čísla sa nikdy netrafia presne a test zlyhá.
Test stretnutia: po každom vygenerovaní uzla overiť, či ten istý stav už nie je v druhom smere. Bez toho by sa oba smery prešli cez seba.
Oba smery musia naozaj naraziť na ten istý stav. Preto sa obojsmerné hľadanie používa menej, než by jeho čísla naznačovali — podmienky vyššie splní málo úloh.
Prvé stretnutie nemusí dať najkratšiu cestu — treba dokončiť rozpracovanú vrstvu.

## Slide 90

90
Vyhľadávanie s váhami: prečo slepé stratégie nestačia
DFS aj BFS sú slepé v silnejšom zmysle, než sa zdá — ignorujú aj tú informáciu, ktorú v zadaní máme.
Ten istý graf, ale hrany majú ceny. Najkratšia cesta už nie je tá s najmenej krokmi.
DFS a BFS zodpovedajú cieľovému agentovi: stav je buď cieľ, alebo nie.
Cenu hrany si ani neprečítajú.
BFS je optimálny len vtedy, keď majú všetky hrany rovnakú cenu — čo je zriedkavé.
Tým sa z cieľového agenta stáva úžitkový agent. Algoritmus sa volá Uniform-Cost Search a zhoduje sa s Dijkstrovým — len graf negeneruje dopredu a končí pri prvom expandovanom cieli.

## Slide 91

91
Uniform-Cost Search: východisko
Graf s cenami hrán
Strom hľadania
Stav zásobníka
Koreň S má g = 0. Zásobník obsahuje len jeho.

## Slide 92

92
UCS: krok 1
Graf s cenami hrán
Strom hľadania
Stav zásobníka
Po expanzii S: g(d) = 3, g(e) = 9, g(p) = 1. Najlacnejší je p — nie ten najbližší v strome.

## Slide 93

93
UCS: krok 2
Graf s cenami hrán
Strom hľadania
Stav zásobníka
Pokračujeme podľa g: p (1), potom d (3). Zásobník sa preusporadúva po každej expanzii.

## Slide 94

94
UCS: krok 3
Graf s cenami hrán
Strom hľadania
Stav zásobníka
Expanzia b (4), e (5), a (6), r (7), f (8). Cieľ G je v zásobníku s g = 10, ale ešte ho neberieme.

## Slide 95

95
UCS: krok 4 — cieľ
Graf s cenami hrán
Strom hľadania s cenami
Stav zásobníka
Až keď je G najlacnejší v zásobníku, algoritmus končí — s g = 10. Všimnite si, že predtým sa stihol expandovať aj druhý výskyt e (g = 9): TREE-SEARCH neeviduje, že ten stav už videl.

## Slide 96

96
UCS: cenové vrstvy v strome hľadania
Ten istý strom ako pred chvíľou — len rozložený podľa ceny g, nie podľa hĺbky. Vrstvy sú preto zvislé pásy.
Cieľ má g = 10, takže UCS expanduje všetko s cenou pod 10 — aj vetvy, ktoré vedú od cieľa preč. Uzly v poslednom páse sú dosiahnuteľné, ale drahšie než cieľ, a preto sa k nim už nedostane.

## Slide 97

97
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
?
Nájde UCS riešenie vždy, keď nejaké existuje?
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 98

98
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Áno — pri kladných váhach ciest. Každý krok stojí aspoň ε, takže sa UCS po konečnom počte expanzií dostane ku každej cene. Pri ε = 0 by mohol uviaznuť.
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 99

99
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
?
Ak riešenie nájde, je to to najlacnejšie?
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 100

100
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
ÁNO
prvý expandovaný cieľ má minimálnu cenu — dôkaz na ďalšom slajde
Áno — a to je jeho hlavná prednosť. Keď UCS vyberie cieľ zo zásobníka, všetko lacnejšie je už expandované, takže lacnejšia cesta existovať nemôže.
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 101

101
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
ÁNO
prvý expandovaný cieľ má minimálnu cenu — dôkaz na ďalšom slajde
Časová zložitosť
?
Koľko uzlov môže expandovať?
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 102

102
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
ÁNO
prvý expandovaný cieľ má minimálnu cenu — dôkaz na ďalšom slajde
Časová zložitosť
O(b1+C*/ε)
Všetko s cenou menšou než C*. V exponente preto nie je hĺbka d, ale **počet cenových vrstiev C*/ε**. Pri rovnakých cenách sa to zredukuje na BFS.
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 103

103
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
ÁNO
prvý expandovaný cieľ má minimálnu cenu — dôkaz na ďalšom slajde
Časová zložitosť
O(b1+C*/ε)
Priestorová zložitosť
?
Koľko si toho musí pamätať?
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 104

104
Vlastnosti UCS
Otázka
Odpoveď
Poznámka
Je kompletný?
ÁNO
Je optimálny?
ÁNO
prvý expandovaný cieľ má minimálnu cenu — dôkaz na ďalšom slajde
Časová zložitosť
O(b1+C*/ε)
Priestorová zložitosť
O(b1+C*/ε)
prioritizovaný zásobník drží celú kontúru
Rovnako veľa. Prioritizovaný zásobník drží celú kontúru uzlov s cenou blízkou C*. Úzkym miestom je teda aj tu pamäť, presne ako pri BFS.
Pozor na zápis: 1 + C*/ε je exponent, nie súčin. Tá jednotka má rovnaký pôvod ako d+1 pri BFS — cieľ sa testuje až pri výbere zo zásobníka.

## Slide 105

105
Odvodenie v troch krokoch
ceny hrán
ε
C*
exponent
všetky rovné 1
1
d
d + 1 (to je BFS)
1 a 10 — obrázok vľavo
1
10
11, hoci d = 1
0,1 a 10
0,1
10
101

## Slide 106

106
Optimalita UCS: dôkaz sporom
Východisko
Dôkaz v troch krokoch

## Slide 107

107
UCS: kontúry a jeho slepá stránka
UCS rastie ako kruhová vlna od štartu — do všetkých strán rovnako.
Kompletný a optimálny — obe garancie máme.
Prehľadáva ale všetky smery rovnako, aj tie, ktoré vedú od cieľa preč.
O polohe cieľa nemá žiadnu informáciu.
Pri veľkých mapách to znamená expandovať takmer celý dosiahnuteľný priestor.
Riešenie existuje a volá sa heuristika. Tomu sa venuje nasledujúca prednáška.
Tu končí vyhľadávanie bez informácie a začína vyhľadávanie s informáciou: greedy, A* a ich varianty.

## Slide 108

108
Zhrnutie: štyri stratégie na jednom mieste
Kritérium
BFS
Uniform-Cost
DFS
Depth-Limited
Iteratívne hĺbenie
Obojsmerné
Kompletný?
áno ᵃ
áno ᵃ·ᵇ
nie
nie
áno ᵃ
áno ᵃ·ᵈ
Čas
Pamäť
Optimálny?
áno ᶜ
áno
nie ᵉ
nie ᵉ
áno ᶜ
áno ᶜ·ᵈ
Jediná vec, ktorá tieto algoritmy odlišuje, je pravidlo výberu zo zásobníka: posledný vložený (DFS), prvý vložený (BFS), najlacnejší (UCS). Kostra GRAPH-SEARCH je identická.
Pri jednotkových cenách hrán splynú BFS, UCS aj iteratívne hĺbenie do rovnakého poradia expanzií. Rozdiely sa objavia až s rôznymi cenami.

## Slide 109

109
Ako ďalej: motivácia pre heuristiku
01
Cena už prejdenej cesty. Presná, ale hľadí dozadu. Kontúry sú kruhy okolo štartu.
02
Odhad zvyšnej ceny do cieľa. Hľadí dopredu, ale je krátkozraké a neoptimálne.
03
Kombinácia oboch. Kontúry sa natiahnu smerom k cieľu a nepotrebných expanzií výrazne ubudne.
Dve podmienky, na ktorých to celé stojí

## Slide 110

110
Kde slepé prehľadávanie žije dnes
Tieto štyri algoritmy bežia v produkčných systémoch, ktoré používate každý deň.
01
Smerovanie v sieťach
OSPF a IS-IS počítajú najkratšie cesty Dijkstrom, čo je UCS. Rovnaký aparát riadi aj plánovanie trás v navigáciách — tam už s heuristikou.
02
Formálna verifikácia
Model checking hľadá najkratší protipríklad k vlastnosti systému. BFS je tu nutnosť: kratší protipríklad je pre inžiniera použiteľnejší.
03
Plánovanie a hlavolamy
Klasické plánovače (PDDL) a riešiče Rubikovej kocky stavajú na IDA* — priamom potomkovi iteratívneho hĺbenia, kvôli pamäti.
04
Moderné AI systémy
Monte Carlo Tree Search v AlphaGo aj „tree of thought“ nad jazykovými modelmi používajú tú istú kostru zásobník–expanzia. Zmenilo sa len to, že prioritu uzla predpovedá naučený model.
Podstatné nie je DFS ako také, ale schéma, ktorá sa opakuje od smerovacieho protokolu po jazykový model.

## Slide 111

111
Domáca úloha
Na priloženom grafe vykonajte všetky štyri stratégie a porovnajte ich prácu.
Štart S, cieľ G; čísla pri hranách sú ceny krokov
Zadanie
1. Pre DFS, BFS, iteratívne hĺbenie a UCS uveďte poradie expandovaných uzlov a celkový počet expanzií.
2. Pri každom algoritme zapíšte obsah zásobníka po každej expanzii.
3. Vykonajte to dvakrát: raz ako TREE-SEARCH, raz ako GRAPH-SEARCH. Rozdiel okomentujte.
4. Ktoré algoritmy našli optimálne riešenie a prečo?
5. Uveďte b, d a m pre tento graf a porovnajte namerané počty s teoretickými hranicami.
Susedov expandujte v abecednom poradí — inak sa vaše riešenia nebudú dať porovnať.

## Slide 112

112
DFS, BFS, iteratívne hĺbenie a UCS sa nelíšia v tom, čo robia, ale v poradí, v akom to robia. Ten istý kód s iným zásobníkom je raz nekompletný, raz optimálny.
Ďakujem za pozornosť.

## Slide 113

113
Zdroje a kontakt
Literatúra
Russell, S., Norvig, P. Artificial Intelligence: A Modern Approach. Pearson. — kap. 2, s. 41–45 (agenti) — kap. 3, s. 64–119 (vyhľadávanie) Abbeel, P. CS188 Introduction to Artificial Intelligence, UC Berkeley. Winston, P. H. 6.034 Artificial Intelligence, MIT.
Obrázky a demá
Obrázky stavových priestorov, stromov a Pacman príkladov: CS188, UC Berkeley (P. Abbeel, D. Klein). Obrázky 2.8, 3.13, 3.20, 3.21: AIMA. Demá Reflex / Optimal Loop a Plan Slow: Pacman projekty CS188. travellingsalesman.cz — interaktívny problém obchodného cestujúceho.
Nadväzujúce témy
Prednáška 3 — vyhľadávanie s informáciou: greedy, A*, prípustné a konzistentné heuristiky. Prednáška 4 — hry a min-max, alfa-beta orezávanie. Neskôr — Markovove rozhodovacie procesy, Bellmanove rovnice, Q-learning.
Juraj Gazda · Katedra počítačov a informatiky, FEI · Technická univerzita v Košiciach · juraj.gazda@tuke.sk
Inteligentné systémy v informatike · Prednáška: Vyhľadávanie bez informácie
