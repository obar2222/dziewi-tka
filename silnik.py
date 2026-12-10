import random
from copy import deepcopy
H=90
JAWNY=(43,5.6,.11,1.6)
def start():
    return dict(d=1,g=1000.,z=12,dost={},cena=100,zmiana=1,historia=[],bankrut=False,dryf=0.)
def wynik(s):
    return s['g']+25*(s['z']+sum(s['dost'].values()))
def krok(s,polityka,rng,scen=JAWNY,tryb='auto',akceptuj=True,ablacja=False):
    if s['d']>H or s['bankrut']: return
    d=s['d']; dost=s['dost'].pop(d,0); s['z']+=dost
    stan=deepcopy(s); stan['w_drodze']=sum(s['dost'].values())
    r=polityka(stan,ablacja); zam=r['zamow']; cena=r['cena']
    if zam not in (0,10) or cena not in (78,100,112): raise ValueError('Nieprawidłowa decyzja')
    if tryb=='rekomendacja' and not akceptuj: zam=0; cena=s['cena']
    if d-s['zmiana']<7: cena=s['cena']
    if d>H-3: zam=0
    if cena!=s['cena']: s['zmiana']=d
    s['cena']=cena; s['g']-=55*zam
    if zam: s['dost'][d+3]=s['dost'].get(d+3,0)+zam
    z0=s['z']; spr=0; mag=0
    if s['g']>=0:
        zm,b,e,sz=scen; b,e=(9.5,.06) if d<zm else (b,e)
        q=max(0,round(rng.gauss(max(.5,b-e*(cena-100)),sz)))
        spr=min(z0,q); s['z']-=spr; mag=2*s['z']; s['g']+=spr*cena-mag
        if s['z']>0: s['dryf']=.7*s['dryf']+.3*abs(spr-max(.5,9.5-.06*(cena-100)))/10
    s['bankrut']=s['g']<0
    s['historia'].append(dict(dzien=d,cena=cena,dostawa=dost,zapas_przed=z0,sprzedane=spr,zapas=s['z'],w_drodze=sum(s['dost'].values()),gotowka=s['g'],zamowione=zam,przychod=spr*cena,koszt_zakupu=55*zam,koszt_mag=mag,cenzura=s['z']==0,dryf=s['dryf'],uzasadnienie=r.get('uzasadnienie',''),bankrut=s['bankrut']))
    s['d']+=1
