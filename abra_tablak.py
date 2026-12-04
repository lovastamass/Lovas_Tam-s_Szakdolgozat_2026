import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
O='Abra_tablak/'
import os; os.makedirs(O, exist_ok=True)
S=pd.read_excel('5_megallasi_pont.xlsx','erzekenyseg',index_col=0)
T=pd.read_excel('5_megallasi_pont.xlsx','osszevetes_alap')
org=pd.read_excel('4_megallasi_pont_kodolas.xlsx','orszaglista').set_index('orszag')

# ---------- 1. tábla ----------
HU={'United Kingdom':'Egyesült Királyság','India':'India','Taiwan':'Tajvan','Brazil':'Brazília','Viet Nam':'Vietnám','Indonesia':'Indonézia','Thailand':'Thaiföld','Israel':'Izrael',
    'Malaysia':'Malajzia','Bahrain':'Bahrein','Morocco':'Marokkó','Russian Federation':'Oroszország','United Arab Emirates':'Egyesült Arab Emírségek','Egypt':'Egyiptom','Mozambique':'Mozambik',
    'Belarus':'Fehéroroszország','Algeria':'Algéria','Tunisia':'Tunézia','Trinidad and Tobago':'Trinidad és Tobago','Iran, Islamic Republic of':'Irán','Saudi Arabia':'Szaúd-Arábia','Oman':'Omán','Venezuela, Bolivarian Republic of':'Venezuela'}
EL,BE,NI='Elfogadott intézkedés','Bejelentett intézkedés','Nincs intézkedés'
rows=[
('United Kingdom',EL,'Saját CBAM (Finance Act 2026 és végrehajtási rendeletek), hatály 2027. január 1.','2026. március 18.'),
('India',EL,'Szén-hitelkereskedelmi rendszer (az Energy Conservation (Amendment) Act 2022 alapján)','2023'),
('Taiwan',EL,'Szén-díj (Climate Change Response Act 2023, a díjszabályok 2024 augusztusától)','2023–2024'),
('Brazil',EL,'Nemzeti kibocsátáskereskedelmi rendszer (SBCE, 15.042/2024. sz. törvény)','2024. december 11.'),
('Viet Nam',EL,'Kibocsátáskereskedelmi rendszer felhatalmazása (72/2020/QH14. sz. környezetvédelmi törvény, 06/2022. sz. rendelet)','2020. november 17.'),
('Indonesia',EL,'Szén-adó (7/2021. sz. törvény) és kibocsátáskereskedelem (98/2021. sz. elnöki rendelet)','2021. október'),
('Thailand',EL,'Szénár a kőolajtermékeken (200 baht/tCO2e), a jövedéki adóba építve','2025. április 22.'),
('Israel',EL,'Szén-adó (jövedéki adó rendeleteken keresztül)','2021–2025'),
('Malaysia',BE,'Szén-adó (törvényjavaslat előkészítés alatt), kibocsátáskereskedelem mérlegelés alatt','–'),
('Bahrain',BE,'Szén-adó (a parlament mindkét háza elfogadta a törvényjavaslatot, a kihirdetés nem igazolt)','2025. március'),
('Morocco',BE,'Szén-adó (a 2025. évi költségvetési törvény előirányozta, a kihirdetés nem igazolt)','–'),
('Russian Federation',NI,'Nincs országos árazás (a szahalini kísérlet regionális)','–'),
('United Arab Emirates',NI,'Nincs árazás (csak kibocsátás-jelentés és kreditnyilvántartás)','–'),
('Egypt',NI,'Nincs árazás (csak tervezetek)','–'),
('Mozambique',NI,'Nincs árazás (a szén-adó csak opcióként szerepel)','–'),
('Belarus',NI,'Nincs árazás','–'),
('Algeria',NI,'Nincs árazás','–'),
('Tunisia',NI,'Nincs árazás','–'),
('Trinidad and Tobago',NI,'Nincs árazás (hatástanulmányok készültek)','–'),
('Iran, Islamic Republic of',NI,'Nincs árazás','–'),
('Saudi Arabia',NI,'Nincs árazás (csak önkéntes kreditpiac)','–'),
('Venezuela, Bolivarian Republic of',NI,'Nincs árazás (a 2025–2030-as nemzeti vállalás sem említ árazást)','–')]
t1=pd.DataFrame([{'Ország':HU[c],'Csoport':g,'Intézkedés és jogalap':j,'Elfogadás időpontja':d,
                  'Minta':'95%' if bool(org.loc[c,'minta_95']) else 'csak 98%',
                  'CBAM-áruk exportja az EU-ba (millió euró)':round(org.loc[c,'atlag_millio_eur'])} for c,g,j,d in rows])
# ---------- megjelenített nevek ----------
DISP={'Kitettség (millió EUR/év)':'CBAM-köteles áruk uniós exportja (millió euró/év)',
 'Kitettség az áruexport %-ában':'CBAM-köteles áruk uniós exportja az áruexport %-ában',
 'CBAM-áruk aránya az uniós importban (%)':'CBAM-köteles áruk aránya az uniós exportban (%)',
 'Szabályozási minőség (0–100)':'A szabályozás minősége (0–100)',
 'GDP/fő (USD)':'Egy főre jutó GDP (USD)',
 'Ipar hozzáadott értéke (GDP %)':'Az ipar hozzáadott értéke (a GDP %-ában)',
 'Üzemanyag-export (áruexport %)':'Fosszilis energiahordozók exportja (az áruexport %-ában)',
 'Szénarány a villamosenergia-termelésben (%)':'A szén aránya a villamosenergia-termelésben (%)',
 'Fosszilis arány a villamosenergia-termelésben (%)':'A fosszilis energiahordozók aránya a villamosenergia-termelésben (%)',
 'CO₂-intenzitás (kg/nemzetközi $)':'Szén-dioxid-intenzitás (kg/nemzetközi dollár)',
 'Fosszilis függőség és kibocsátás':'Fosszilis függés és kibocsátás'}
FIG={'Kitettség (millió EUR/év)':'CBAM-köteles uniós export\n(millió euró/év)',
 'Kitettség az áruexport %-ában':'CBAM-köteles uniós export\n(az áruexport %-ában)',
 'CBAM-áruk aránya az uniós importban (%)':'CBAM-köteles áruk aránya\naz uniós exportban',
 'Szabályozási minőség (0–100)':'A szabályozás minősége',
 'GDP/fő (USD)':'Egy főre jutó GDP',
 'Ipar hozzáadott értéke (GDP %)':'Az ipar hozzáadott értéke\n(a GDP %-ában)',
 'Üzemanyag-export (áruexport %)':'Fosszilis energiahordozók exportja\n(az áruexport %-ában)',
 'Szénarány a villamosenergia-termelésben (%)':'A szén aránya a\nvillamosenergia-termelésben',
 'Fosszilis arány a villamosenergia-termelésben (%)':'A fosszilis energiahordozók aránya\na villamosenergia-termelésben',
 'CO₂-intenzitás (kg/nemzetközi $)':'Szén-dioxid-intenzitás'}
def hu(x): return str(x).replace('.',',')
# ---------- 2. tábla ----------
GR=[('Kitettség',['Kitettség (millió EUR/év)','Kitettség az áruexport %-ában','CBAM-áruk aránya az uniós importban (%)']),
    ('Gazdaság és kormányzás',['Szabályozási minőség (0–100)','GDP/fő (USD)','Ipar hozzáadott értéke (GDP %)']),
    ('Fosszilis függőség és kibocsátás',['Üzemanyag-export (áruexport %)','Szénarány a villamosenergia-termelésben (%)','Fosszilis arány a villamosenergia-termelésben (%)','CO₂-intenzitás (kg/nemzetközi $)'])]
def f(x): return f'{x:,.0f}'.replace(',','\u00a0') if abs(x)>=100 else (f'{x:.2f}' if abs(x)<1 and x!=0 else f'{x:.1f}').replace('.',',')
t2=[]
for g,vs in GR:
    t2.append({'Mutató':DISP.get(g,g),**{k:'' for k in ['Reagálók (n)','Reagálók mediánja','Reagálók min–max','Nem reagálók (n)','Nem reagálók mediánja','Nem reagálók min–max','A-mutató (%)']}})
    for v in vs:
        r=T[T['változó']==v].iloc[0]
        a,b=r['reagálók min–max'].split('–'); c,d=r['nem reagálók min–max'].split('–')
        t2.append({'Mutató':DISP.get(v,v),'Reagálók (n)':int(r['reagálók (n)']),'Reagálók mediánja':f(r['reagálók medián']),'Reagálók min–max':f'{f(float(a))}–{f(float(b))}',
                   'Nem reagálók (n)':int(r['nem reagálók (n)']),'Nem reagálók mediánja':f(r['nem reagálók medián']),'Nem reagálók min–max':f'{f(float(c))}–{f(float(d))}','A-mutató (%)':round(r['átfedési arány (%)'])})
t2=pd.DataFrame(t2)
# ---------- 3. tábla ----------
t3=S.copy(); t3.insert(0,'Mutató',t3.index)
t3=t3.reset_index(drop=True)
for c in t3.columns[1:]:
    if t3[c].dtype!=object: t3[c]=t3[c].round(0)
order=[v for g,vs in GR for v in vs]
t3=t3.set_index('Mutató').loc[order].reset_index()
ren={'Alap (95%, 2. szint kimarad) [6 vs 6]':'Alap: 95%-os minta [6 és 6]','2. szint = reagáló (tág) [9 vs 6]':'Bejelentett intézkedés = reagáló [9 és 6]','2. szint = nem reagáló (szigorú) [6 vs 9]':'Bejelentett intézkedés = nem reagáló [6 és 9]',
     '90% [4 vs 4]':'90%-os minta [4 és 4]','98% [8 vs 11]':'98%-os minta [8 és 11]','2021. júl. kezdőpont (VN kizárva) [5 vs 6]':'2021. júliusi kezdőpont, Vietnám nélkül [5 és 6]',
     'OR és BY nélkül [6 vs 4]':'Oroszország és Fehéroroszország nélkül [6 és 4]','Egyesült Királyság nélkül [5 vs 6]':'Egyesült Királyság nélkül [5 és 6]',
     'Egy reagáló kihagyása: min':'Egy reagáló kihagyása: legkisebb','Egy reagáló kihagyása: max':'Egy reagáló kihagyása: legnagyobb','Kihagyáskor legnagyobb eltérést okozó ország':'A legnagyobb eltérést okozó ország'}
import re
def rn(c):
    m=re.match(r'^(.*?)\s*\[(\d+) vs (\d+)\]$',c)
    pre={'Alap (95%, 2. szint kimarad)':'Alapváltozat: 95%-os minta','2. szint = reagáló (tág)':'Bejelentett intézkedés = reagáló','2. szint = nem reagáló (szigorú)':'Bejelentett intézkedés = nem reagáló','90%':'90%-os minta','98%':'98%-os minta','2021. júl. kezdőpont (VN kizárva)':'2021. júliusi kezdőpont, Vietnám nélkül','OR és BY nélkül':'Oroszország és Fehéroroszország nélkül','Egyesült Királyság nélkül':'Egyesült Királyság nélkül'}
    if m: return f"{pre.get(m.group(1),m.group(1))} [{m.group(2)} és {m.group(3)}]"
    return ren.get(c,c)
t3=t3.rename(columns=rn); t3['Mutató']=t3['Mutató'].map(lambda v:DISP.get(v,v)); t3['A legnagyobb eltérést okozó ország']=t3['A legnagyobb eltérést okozó ország'].map(HU).fillna(t3['A legnagyobb eltérést okozó ország'])
# ---------- ábra ----------
num=S.select_dtypes('number')
base=num.iloc[:,0]; lo=num.min(axis=1); hi=num.max(axis=1)
lab=[]; y=0; pos={}; ypos=[]
fig,ax=plt.subplots(figsize=(6.7,5.6),dpi=300)
ink='#222222'; mut='#6b6b6b'; band='#c9d3df'; dot='#1f3b5c'
yy=0; gy=[]
for g,vs in GR:
    gy.append((g,yy)); yy+=1
    for v in vs:
        ax.plot([lo[v],hi[v]],[yy,yy],color=band,lw=7,zorder=2,solid_capstyle='round',clip_on=False)
        ax.plot(base[v],yy,'o',ms=6.5,color=dot,mec='white',mew=1.2,zorder=3,clip_on=False)
        ax.text(108,yy,f'{base[v]:.0f}% ({lo[v]:.0f}–{hi[v]:.0f}%)',va='center',ha='left',fontsize=7.5,color=ink)
        pos[v]=yy; yy+=1
    yy+=0.6
ax.axvline(50,color=mut,lw=0.8,ls=(0,(3,3)),zorder=1)
for v,p in pos.items(): ax.text(-6,p,FIG.get(v,v),linespacing=1.15,va='center',ha='right',fontsize=7.5,color=ink)
for g,p in gy: ax.text(-6,p,DISP.get(g,g),va='center',ha='right',fontsize=8,color=ink,fontweight='bold')
ax.set_xlim(-4,104); ax.set_ylim(yy-0.4,-0.9); ax.spines['bottom'].set_bounds(0,100)
ax.set_yticks([]); ax.set_xticks([0,25,50,75,100]); ax.set_xticklabels(['0','25','50','75','100'],fontsize=7.5,color=mut)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(mut); ax.tick_params(axis='x',colors=mut,length=3)
ax.set_xlabel('Vargha–Delaney-féle A-mutató (%)',fontsize=7.5,color=ink,labelpad=4)
ax.text(48,-0.9,'← a reagálóknál alacsonyabb',fontsize=6.5,color=mut,ha='right',va='center')
ax.text(52,-0.9,'a reagálóknál magasabb →',fontsize=6.5,color=mut,ha='left',va='center')
ax.text(108,-0.9,'Alap (tartomány)',fontsize=7.5,color=mut,ha='left',va='center')
plt.subplots_adjust(left=0.36,right=0.80,top=0.96,bottom=0.08)
fig.savefig(O+'abra_A_mutato.png'); fig.savefig(O+'abra_A_mutato.svg')
# ---------- jegyzetek és mentés ----------
kizart={'Tagjelöltek':['Törökország','Ukrajna','Szerbia','Bosznia-Hercegovina','Észak-Macedónia','Moldova'],
        'III. melléklet (CBAM alól mentes)':['Norvégia','Svájc','Izland'],
        '2020 előtti árazás':['Kína','Dél-Korea','Egyesült Államok (tagállami szinten)','Kanada','Dél-Afrika','Japán','Kazahsztán','Chile','Mexikó']}
n95=int(org.minta_95.sum()); n98=int(org.minta_98.sum()); v95=int((org.minta_95&(org.statusz!='kizárva')).sum()); v98=int((org.minta_98&(org.statusz!='kizárva')).sum())
jegy=pd.DataFrame({'Jegyzet':[
 '1. melléklet. Kizárt országok: '+'; '.join(f'{k}: '+', '.join(v) for k,v in kizart.items())+f'. A 95%-os minta {n95} partnerből áll, ebből {v95} országot vizsgálunk ({n95-v95} kizárt); a 98%-os minta további {v98-v95} vizsgált és {(n98-n95)-(v98-v95)} kizárt országot tartalmaz.',
 '1. melléklet. Kitettség: a CBAM I. mellékletében szereplő áruk uniós (EU27) importja az adott országból, 2017–2019 átlag (Eurostat Comext).',
 '2. melléklet. Alapváltozat: 95%-os minta, az elfogadott intézkedést bevezető országok (reagálók) összevetése az intézkedés nélküliekkel; a bejelentett intézkedésű országok kimaradnak.',
 '2. melléklet. Időszak: minden mutató 2017–2019 átlaga. Források: Világbank (WDI, WGI), Ember, Global Carbon Budget.',
 '2. melléklet. Tajvan ipari hozzáadott értéke és fosszilisenergia-exportja a DGBAS és nemzetközi kereskedelmi adatbázisok (OEC, tajvani Pénzügyminisztérium) adataiból számított közelítő érték; az áruexport a tajvani Pénzügyminisztérium adata. A két közelítő értéket változtatva az A-mutató legfeljebb 7 százalékponttal változik.',
 '3. melléklet. A fejlécben az első szám a reagálók, a második a nem reagálók száma. Az utolsó három oszlop a reagálók egyenkénti kihagyásának eredményét mutatja.']})
with pd.ExcelWriter(O+'tablak.xlsx') as w:
    t1.to_excel(w,sheet_name='1_tabla_minta_kodolas',index=False); t2.to_excel(w,sheet_name='2_tabla_leiro',index=False)
    t3.to_excel(w,sheet_name='3_tabla_erzekenyseg',index=False); jegy.to_excel(w,sheet_name='jegyzetek',index=False)
pd.set_option('display.width',250,'display.max_columns',30,'display.max_colwidth',50)
print(t2.to_string(index=False)); print(); print(t3.columns.tolist())
