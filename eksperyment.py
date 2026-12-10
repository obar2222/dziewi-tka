import random
import pandas as pd
from silnik import start,krok,wynik,H
from polityka import decyduj

def bazowa(s,ablacja=False):
    return dict(zamow=10 if s['z']+s['w_drodze']<25 and s['g']>=550 else 0,cena=100,uzasadnienie='Stały próg')
def porownaj():
    rows=[]
    for nazwa,fn,abl in [('AS-IS',bazowa,False),('TO-BE',decyduj,False),('Ablacja',decyduj,True)]:
        for seed in range(1,11):
            s=start(); rng=random.Random(seed)
            while s['d']<=H and not s['bankrut']: krok(s,fn,rng,ablacja=abl)
            rows.append(dict(wariant=nazwa,ziarno=seed,wartosc=wynik(s),bankrut=int(s['bankrut']),brak_zapasu=sum(r['cenzura'] for r in s['historia']),koszt_mag=sum(r['koszt_mag'] for r in s['historia'])))
    return pd.DataFrame(rows).groupby('wariant').agg(mediana=('wartosc','median'),bankructwa=('bankrut','sum'),dni_bez_zapasu=('brak_zapasu','mean'),koszt_mag=('koszt_mag','mean')).reset_index()
