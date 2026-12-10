# Uzupełnij tylko trzy oznaczone ustawienia. Reszta kodu jest gotowa.
PROG_SPADKU = 0.4  # TODO 1: np. 0.25 oznacza spadek o 25%
REZERWA = 150      # TODO 2: wybierz rezerwę gotówki w zł
NADWYZKA_DNI = 6   # TODO 3: wybierz liczbę dni pokrycia zapasem, np. 5

def analiza(historia, cena):
    # Sprzedaż mierzy popyt tylko gdy towar pozostał na koniec dnia.
    dane = [r['sprzedane'] for r in historia if r['cena']==cena and r['zapas']>0]
    n=len(dane)
    popyt=sum(dane[-3:])/min(n,3) if n else 9.5
    poprzednia=sum(dane[-6:-3])/3 if n>=6 else 0
    spadek=(poprzednia-popyt)/poprzednia if poprzednia>0 else None
    return dict(popyt=popyt,spadek=spadek,n=n,alarm=spadek is not None and spadek>=PROG_SPADKU)

def decyduj(stan, ablacja=False):
    a=analiza(stan['historia'],stan['cena'])
    pozycja=stan['z']+stan['w_drodze']
    prog=3*a['popyt']+4 if a['n']>=3 else 25
    rezerwa=0 if ablacja else REZERWA
    zam=10 if pozycja<prog and stan['g']>=550+rezerwa and stan['d']<=87 else 0
    cena=stan['cena']
    if stan['d']-stan['zmiana']>=7 and a['n']>=6 and (a['alarm'] or ablacja) and pozycja>NADWYZKA_DNI*max(a['popyt'],1):
        cena=78
    return dict(zamow=zam,cena=cena,uzasadnienie=f'Zapas z dostawami: {pozycja}; próg: {prog:.1f}; rezerwa: {rezerwa} zł; sygnał spadku: {a["alarm"]}.')
