# Országszintű változók összeállítása – 2. megállási pont
import pandas as pd, pycountry, numpy as np
K=''; L=''
EURUSD={2017:1.1297,2018:1.1810,2019:1.1195}   # EKB éves átlag (2018–2019: Bundesbank hosszú idősor; 2017: EKB-referencia éves átlag, Máltai Központi Bank közlése)
PRE=['2017','2018','2019']
o=pd.read_excel('4_megallasi_pont_kodolas.xlsx',sheet_name='orszaglista',keep_default_na=False,na_values=[''])
o=o[(o.minta_98==True)&(o.statusz!='kizárva')].copy()
def iso3(a2):
    return 'TWN' if a2=='TW' else pycountry.countries.get(alpha_2=a2).alpha_3
o['iso3']=o.partner.map(iso3)
def wdi(f,name):
    d=pd.read_excel(f,skiprows=3); d=d.set_index('Country Code')
    return d[PRE].mean(axis=1).rename(name), d[PRE].notna().sum(axis=1).rename(name+'_n')
src=[(L+'GDP per capita.xls','gdp_fo_usd'),(K+'API_GOV_WGI_RQ_SC_DS2_en_excel_v2_79001.xls','szab_minoseg'),
     (K+'API_NV.IND.TOTL.ZS_DS2_en_excel_v2_73419.xls','ipar_hozzaadott_pct'),(K+'API_TX.VAL.FUEL.ZS.UN_DS2_en_excel_v2_73799.xls','uzemanyag_export_pct')]
cols=[]; EVEK={}
for f,n in src:
    v,c=wdi(f,n); cols+= [v]; EVEK[n]=c
def owid(f,col,name):
    d=pd.read_csv(K+f); d=d[d.Year.isin([2017,2018,2019])&d.Code.notna()]
    return d.groupby('Code')[col].mean().rename(name)
cols+=[owid('share-of-electricity-generation-from-coal.csv','Coal','szen_arany_pct'),
       owid('share-of-electricity-generation-from-fossil-fuels.csv','Fossil fuels','fosszilis_arany_pct'),
       owid('co2-intensity.csv','Annual CO₂ emissions per GDP (kg per international-$)','co2_intenzitas_kg_per_dollar')]
X=pd.concat(cols,axis=1)
# Tajvan: WGI teljes adatállomány (2026-os kiadás) – a Világbank API-fájl nem tartalmazza
w=pd.read_excel(K+'wgidataset_with_sourcedata-2026.xlsx',sheet_name='rq')
w=w[(w['Economy (code)']=='TWN')&w.Year.isin([2017,2018,2019])]
X.loc['TWN','szab_minoseg']=w['Governance score (0-100)'].mean()
# Tajvan GDP/fő (USD): GMD nGDP (millió TWD), pop (millió fő), USDfx (TWD/USD)
tw={2017:(18012388,23.6,30.4),2018:(18420040,23.6,30.2),2019:(18974096,23.6,30.9)}
X.loc['TWN','gdp_fo_usd']=sum(g/f/p for g,p,f in tw.values())/3
X.loc['TWN','ipar_hozzaadott_pct']=(36.0+35.0+35.2)/3      # közelítő érték, másodlagos forrás (2019: becslés)
X.loc['TWN','uzemanyag_export_pct']=(3.5+4.4+4.1)/3        # közelítő érték: 'ásványi termékek' (HS 25-27) ≠ WDI 'fuel' (SITC 3)
print('TWN GDP/fő évente:',{y:round(g/f/p) for y,(g,p,f) in tw.items()},'átlag',round(X.loc['TWN','gdp_fo_usd']))
# kitettség az áruexport arányában, 2017–2019
m=pd.read_excel(K+'API_TX.VAL.MRCH.CD.WT_DS2_en_excel_v2_187.xls',skiprows=3).set_index('Country Code')
m.loc['TWN',['2017','2018','2019']]=[317.2e9,335.91e9,330.62e9]   # Tajvan áruexport, USD: MOF; 2017: MOF revideált adat (Taiwan News 2019; első közlés 317,39)
k=pd.read_csv('kitettseg_alap.csv',keep_default_na=False,na_values=['']).set_index('partner')
k.columns=[str(c) for c in k.columns]
def expshare(r):
    i=o.set_index('partner').loc[r,'iso3']
    if i not in m.index: return np.nan
    v=[k.loc[r,str(y)]*EURUSD[y]/m.loc[i,str(y)] for y in EURUSD if pd.notna(m.loc[i,str(y)])]
    return 100*np.mean(v) if len(v)==3 else np.nan
o['kitettseg_millio_eur']=o.partner.map(lambda p:k.loc[p,'atlag']/1e6)
o['kitettseg_export_pct']=o.partner.map(expshare)
o['cbam_arany_eu_importban_pct']=o.partner.map(lambda p:100*k.loc[p,'atlag']/o.set_index('partner').loc[p,'osszes_eu_import_atlag'])
D=o.join(X,on='iso3')
keep=['partner','iso3','orszag','statusz','indoklas','minta_90','minta_95','minta_98','elfogadas','szamit_2019_12','szamit_2021_07','kitettseg_millio_eur','kitettseg_export_pct','cbam_arany_eu_importban_pct',
      'gdp_fo_usd','szab_minoseg','ipar_hozzaadott_pct','uzemanyag_export_pct','szen_arany_pct','fosszilis_arany_pct','co2_intenzitas_kg_per_dollar']
D=D[[c for c in keep if c in D.columns]]
rov=[]
for n,c in EVEK.items():
    for i,cnt in c.items():
        if 0<cnt<3: rov.append((i,n,int(cnt)))
D['adatmegjegyzes']=D.iso3.map(lambda i:'; '.join(f'{n}: csak {c} év (2017–2019)' for j,n,c in rov if j==i))
D.loc[D.iso3=='TWN','adatmegjegyzes']='Szab. minőség: WGI 2026 teljes adatállomány; GDP/fő: GMD (nGDP, pop, USDfx) alapján számolva; áruexport 2017–2019: MOF (2017: revideált MOF-adat sajtóközlésből); ipari hozzáadott érték és üzemanyag-export közelítő érték (másodlagos, közelítő források; az üzemanyag a HS 25–27 ásványi termékeket jelenti, nem a WDI SITC 3 fogalmát)'
D.to_csv('valtozok.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(D.drop(columns=['indoklas','iso3']).round(2).to_string(index=False))
print('\nHIÁNYZÓ:'); print(D.set_index('orszag').iloc[:,7:].isna().stack().loc[lambda s:s].index.tolist())
