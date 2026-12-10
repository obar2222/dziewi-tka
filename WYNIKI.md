# Wyniki zespołu

- **Próg spadku / rezerwa / liczba dni pokrycia:** `PROG_SPADKU = 0.4` (spadek o 40%) / `REZERWA = 150` zł / `NADWYZKA_DNI = 6`.
  - Próg 40%: przy 3-dniowych średnich ze sprzedaży (popyt losowy, odchylenie ok. 1,6 szt.) próg 25% był przekraczany przez sam szum — obniżka do 78 zł następowała we wszystkich 10 przebiegach, często bez trwałej zmiany rynku, i mediana spadała do ok. 23 800 zł. 40% oznacza, że alarm wymaga wyraźnego, a nie przypadkowego spadku (np. z 9 do 5,4 szt./dzień).
  - Rezerwa 150 zł: zakup partii (550 zł) jest dozwolony dopiero przy gotówce ≥ 700 zł, więc po zakupie zostaje bufor na koszty magazynowania (2 zł/szt./dzień, przy ok. 30 szt. to ok. 60 zł dziennie) i na dni słabej sprzedaży.
  - 6 dni pokrycia: obniżka ceny ma sens tylko wtedy, gdy towar w magazynie i w drodze wystarczy na ponad 6 dni sprzedaży. Przy prognozie 5 szt./dzień oznacza to ponad 30 szt.; mniejszy zapas sprzeda się bez obniżki, więc obniżka byłaby tylko utratą marży.

- **Wyniki AS-IS, TO-BE i bez zabezpieczeń** (zakładka Eksperyment, ziarna 1–10, plik `eksperyment.csv`):

| Wariant | Mediana wartości końcowej [zł] | Bankructwa | Śr. dni z wyczerpanym zapasem | Śr. koszt magazynowania [zł] |
|---|---|---|---|---|
| AS-IS | 26 049,0 | 0 | 24,4 | 836,2 |
| TO-BE | **26 082,5** | 0 | 29,6 | 672,8 |
| Bez zabezpieczeń (Ablacja) | 26 065,0 | 0 | 30,3 | 638,6 |

  - TO-BE ma najwyższą medianę i o ok. 20% niższe koszty magazynowania niż AS-IS. Próg zakupu zależy od obserwowanej sprzedaży (3 × prognoza + 4), więc przy słabnącym popycie sklep zamawia mniej i zostaje mu mniej towaru wycenianego na koniec po 25 zł (kupionego po 55 zł).
  - Kosztem tego jest więcej dni z pustym magazynem (29,6 wobec 24,4). Prognoza liczona tylko z dni, w których towar pozostał, zaniża popyt, więc zapas jest „chudszy” i część klientów odchodzi z niczym.
  - Wariant bez zabezpieczeń obniża cenę bez potwierdzonego alarmu (5 obniżek w 10 przebiegach wobec 2 w TO-BE). Daje to jeszcze niższe koszty magazynu, ale sprzedaż po 78 zł obniża przychód: średnia wartość końcowa wynosi 25 621 zł wobec 26 181 zł w TO-BE.
  - Kontrola odporności (poza aplikacją, ten sam silnik, ziarna 101–1100): mediana TO-BE 26 239 zł, AS-IS 26 158 zł, bez zabezpieczeń 25 954 zł; 0 bankructw w każdym wariancie. Średnio TO-BE jest jednak o ok. 160 zł niższe od AS-IS, więc przewaga jest niewielka i niepewna.
  - Kontrola poprawności (ziarno 7): zakup z dnia 1 dociera dnia 4, cena nie zmienia się przed dniem 8, po dniu 87 nie ma zamówień, a ponowny przebieg z tym samym ziarnem jest identyczny. Funkcja `analiza` pomija dni z pustym magazynem, więc nie są one traktowane jako dowód spadku popytu.

- **Kotarbiński: kiedy warto odroczyć decyzję?** Wtedy, gdy rozeznanie jest za małe, a pomyłka kosztuje więcej niż czekanie. Obniżka ceny jest trwała co najmniej 7 dni i od razu odbiera 22 zł marży na każdej sztuce. Dlatego polityka czeka, aż będzie co najmniej 6 użytecznych obserwacji przy tej samej cenie, spadek przekroczy 40% i pojawi się nadwyżka towaru. Eksperyment to potwierdza: wariant bez tego warunku obniżał cenę pochopnie i miał niższy średni wynik. Czekanie też ma koszt: przy prawdziwym spadku popytu towar dłużej leży w magazynie (2 zł/szt./dzień), a zbyt późna reakcja zostawia nadwyżkę wycenianą po 25 zł. Ekonomiczność polega na porównaniu tych dwóch kosztów, a nie na jak najszybszej reakcji.

- **Mazur: jak gotówka ogranicza zakup?** Prognoza to tor informacyjny: mówi, że towaru potrzeba. Gotówka jest „zasilaniem”, bez którego decyzji nie da się wykonać. Zamówienie jest płatne od razu (550 zł), a pieniądze wracają dopiero po dostawie (d+3) i sprzedaży. Ujemna gotówka kończy przebieg, nawet gdy prognoza była trafna. Filtr płynności (gotówka ≥ 550 + 150 zł) oddziela rekomendację od możliwości jej wykonania. W tym scenariuszu filtr nie musiał zadziałać, bo po pierwszych dniach sprzedaży gotówka szybko przekracza 700 zł (wynik z rezerwą 0 i 150 zł był identyczny). Zbyt wysoka rezerwa szkodzi: przy 500 zł mediana spadła do ok. 25 700 zł, bo blokowała potrzebne zakupy i powodowała braki towaru.

- **Greniewski: dlaczego sprzedaż nie zawsze mierzy popyt?** Sklep jest układem względnie odosobnionym i widzi otoczenie tylko przez transakcje. Sprzedaż = min(zapas, popyt). Gdy towar się kończy, nie wiadomo, ilu klientów odeszło (cenzurowanie obserwacji). W dniu z pustym magazynem zerowa sprzedaż nic nie mówi o zainteresowaniu. Dlatego `analiza` bierze tylko dni, w których towar pozostał na koniec dnia, i tylko przy aktualnej cenie (inna cena to inny popyt). Dodatkowo dostawa przychodzi z opóźnieniem 3 dni, więc decyzja uwzględnia towar w drodze. Alarm wymaga porównania dwóch grup po 3 obserwacje i dużego progu (histereza), aby jedna słaba obserwacja nie wywołała korekty ceny.

- **Ograniczenia analizy i wnioski:**
  - 10 ziaren to mała próba. Różnice median są rzędu dziesiątek złotych, mniejsze niż rozrzut między przebiegami, więc nie można mówić o istotnej przewadze żadnej strategii.
  - Parametry zostały dobrane na tych samych 10 ziarnach, na których je oceniamy, więc istnieje ryzyko dopasowania do próby. Sprawdzenie na 1000 innych ziarnach daje podobną medianę, ale niższą średnią.
  - Prognoza z dni bez wyczerpania zapasu zaniża popyt, co widać we wzroście dni bez towaru. Lepszym rozwiązaniem byłoby rejestrowanie utraconego popytu (zapytania klientów, porzucone koszyki, wejścia do sklepu).
  - W prawdziwej firmie należałoby zbierać także dane o konkurencji, pogodzie i ruchu w sklepie, aby odróżnić spadek popytu od braku towaru czy zmiany ceny. Dane są syntetyczne i nie mówią nic o rzeczywistym rynku kurtek.
  - Wniosek: analiza danych głównie ograniczyła zbędne zakupy i koszty magazynu oraz powstrzymała pochopne obniżki. Wynik końcowy jest zbliżony do AS-IS, a zabezpieczenia (próg alarmu, nadwyżka) chronią przed stratami wywołanymi szumem.
