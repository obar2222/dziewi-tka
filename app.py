import random
import pandas as pd
import streamlit as st
from copy import deepcopy
from silnik import start,krok,wynik,H
from polityka import decyduj,analiza
from eksperyment import porownaj
st.set_page_config(page_title='Panel kierownika',layout='wide')
st.title('System wspomagania decyzji handlowych')
seed=int(st.sidebar.number_input('Numer scenariusza losowego',1,9999,7))
abl=st.sidebar.checkbox('Wyłącz zabezpieczenia (eksperyment)')
tryb=st.sidebar.radio('Tryb',['Rekomendacja','Automatyczny'])
reset=st.sidebar.button('Reset')
if st.session_state.get('key')!=(seed,abl) or reset:
    st.session_state.update(key=(seed,abl),s=start(),rng=random.Random(seed))
s=st.session_state.s
koniec=s['d']>H or s['bankrut']
if not koniec:
    p=deepcopy(s); p['z']+=p['dost'].pop(p['d'],0); p['w_drodze']=sum(p['dost'].values())
    r=decyduj(p,abl)
    st.subheader(f"Rekomendacja na dzień {s['d']}")
    st.write(f"Zakup: {r['zamow']} szt. | Cena proponowana: {r['cena']} zł | Gotówka po zakupie: {p['g']-55*r['zamow']:.0f} zł")
    st.caption(r['uzasadnienie'])
    st.caption(f"Najwcześniejsza zmiana ceny: dzień {s['zmiana']+7}. Dostawa dziś: {p['z']-s['z']} szt.")
    c1,c2,c3=st.columns(3)
    accept=c1.button('Następny dzień / zatwierdź')
    reject=c2.button('Odrzuć i przejdź dalej',disabled=tryb!='Rekomendacja')
    run=c3.button('Uruchom do końca sezonu',disabled=tryb!='Automatyczny')
    if accept or reject:
        krok(s,decyduj,st.session_state.rng,tryb='rekomendacja',akceptuj=not reject,ablacja=abl); st.rerun()
    if run:
        while s['d']<=H and not s['bankrut']: krok(s,decyduj,st.session_state.rng,ablacja=abl)
        st.rerun()
else: st.info('Koniec przebiegu' if not s['bankrut'] else 'Utrata płynności')
st.subheader(f"Stan po dniu {s['d']-1}/90")
for col,(label,val) in zip(st.columns(5), [('Gotówka',f"{s['g']:.0f} zł"),('Zapas',s['z']),('W drodze',sum(s['dost'].values())),('Cena',s['cena']),('Wartość',f'{wynik(s):.0f} zł')]): col.metric(label,val)
a,b,c=st.tabs(['Historia','Analiza danych','Eksperyment'])
df=pd.DataFrame(s['historia'])
with a:
    if not df.empty:
        x,y=st.columns(2); x.line_chart(df.set_index('dzien')['gotowka']); y.line_chart(df.set_index('dzien')[['zapas','w_drodze']]); st.dataframe(df); st.download_button('Eksport CSV',df.to_csv(index=False),'historia.csv')
with b:
    st.metric('Dryf silnika',round(s['dryf'],3)); a=analiza(s['historia'],s['cena']); st.write(f"Szacowana sprzedaż dzienna: {a['popyt']:.1f}; liczba użytecznych obserwacji: {a['n']}; alarm spadku: {'tak' if a['alarm'] else 'nie'}"); st.write('Spadek względem wcześniejszych dni:', 'za mało danych' if a['spadek'] is None else f"{a['spadek']:.1%}")
    if not df.empty: st.line_chart(df.set_index('dzien')[['sprzedane','zapas']])
with c:
    if st.button('Porównaj 3 strategie (10 ziaren)'): st.session_state['raport']=porownaj()
    if 'raport' in st.session_state:
        st.dataframe(st.session_state.raport); st.download_button('Eksport eksperymentu',st.session_state.raport.to_csv(index=False),'eksperyment.csv')
