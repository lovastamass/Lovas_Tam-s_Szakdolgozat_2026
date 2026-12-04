# Leíró összevetés, érzékenységi mátrix, párosítás – próba nélkül
import pandas as pd, numpy as np
D=pd.read_csv('valtozok.csv')
V={'kitettseg_millio_eur':'Kitettség (millió EUR/év)','kitettseg_export_pct':'Kitettség az áruexport %-ában',
   'cbam_arany_eu_importban_pct':'CBAM-áruk aránya az uniós importban (%)','gdp_fo_usd':'GDP/fő (USD)',
   'szab_minoseg':'Szabályozási minőség (0–100)','ipar_hozzaadott_pct':'Ipar hozzáadott értéke (GDP %)',
   'uzemanyag_export_pct':'Üzemanyag-export (áruexport %)','szen_arany_pct':'Szénarány a villamosenergia-termelésben (%)',
   'fosszilis_arany_pct':'Fosszilis arány a villamosenergia-termelésben (%)','co2_intenzitas_kg_per_dollar':'CO₂-intenzitás (kg/nemzetközi $)'}
def A(r,n):  # átfedési arány: P(reagáló > nem reagáló) + 0,5·P(egyenlő)
    r,n=r.dropna().values,n.dropna().values
    if len(r)==0 or len(n)==0: return np.nan
    return 100*np.mean([(x>y)+0.5*(x==y) for x in r for y in n])
def groups(d,tier2=None):
    # tier2: None = a 2. szint kimarad; 'R' = reagáló (tág); 'N' = nem reagáló (szigorú)
    R=d[d.statusz.isin(['1. szint','2. szint'] if tier2=='R' else ['1. szint'])]
    N=d[d.statusz.isin(['nem reagált','2. szint'] if tier2=='N' else ['nem reagált'])]
    return R,N
base=D[D.minta_95]
R,N=groups(base)
rows=[]
for v,lab in V.items():
    r,n=R[v].dropna(),N[v].dropna()
    rows.append({'változó':lab,'reagálók (n)':len(r),'reagálók medián':r.median(),'reagálók min–max':f'{r.min():.2f}–{r.max():.2f}',
                 'nem reagálók (n)':len(n),'nem reagálók medián':n.median(),'nem reagálók min–max':f'{n.min():.2f}–{n.max():.2f}','átfedési arány (%)':A(R[v],N[v])})
T=pd.DataFrame(rows)
var={'Alap (95%, 2. szint kimarad)':(D.minta_95,None,[]),
     '2. szint = reagáló (tág)':(D.minta_95,'R',[]),
     '2. szint = nem reagáló (szigorú)':(D.minta_95,'N',[]),
     '90%':(D.minta_90,None,[]),'98%':(D.minta_98,None,[]),
     '2021. júl. kezdőpont (VN kizárva)':(D.minta_95,None,['VN']),
     'OR és BY nélkül':(D.minta_95,None,['RU','BY']),
     'Egyesült Királyság nélkül':(D.minta_95,None,['GB'])}
S=pd.DataFrame(index=V.values())
for k,(m,t2,ex) in var.items():
    d=D[m & ~D.partner.isin(ex)]; R2,N2=groups(d,t2)
    S[f'{k} [{len(R2)} vs {len(N2)}]']=[A(R2[v],N2[v]) for v in V]
# egy reagáló kihagyása (alap)
loo={}
for p in R.partner:
    d=base[base.partner!=p]; R2,N2=groups(d); loo[p]=[A(R2[v],N2[v]) for v in V]
L=pd.DataFrame(loo,index=V.values())
S['Egy reagáló kihagyása: min']=L.min(axis=1); S['Egy reagáló kihagyása: max']=L.max(axis=1)
S['Kihagyáskor legnagyobb eltérést okozó ország']=(L.sub(S.iloc[:,0],axis=0)).abs().idxmax(axis=1).map(dict(zip(D.partner,D.orszag)))
# párosítás: legközelebbi nem reagáló a log GDP/fő és log kitettség szerint (95%-os kör)
Z=base.copy(); Z['lg']=np.log(Z.gdp_fo_usd); Z['lk']=np.log(Z.kitettseg_millio_eur)
for c in ['lg','lk']: Z[c]=(Z[c]-Z[c].mean())/Z[c].std()
P=[]
for _,r in Z[Z.statusz=='1. szint'].iterrows():
    if np.isnan(r.lg): P.append({'reagáló':r.orszag,'pár':'– (nincs GDP/fő adat)','távolság':np.nan}); continue
    c=Z[Z.statusz=='nem reagált'].copy(); c['t']=np.hypot(c.lg-r.lg,c.lk-r.lk); b=c.nsmallest(1,'t').iloc[0]
    P.append({'reagáló':r.orszag,'pár':b.orszag,'távolság':b.t})
P=pd.DataFrame(P)
pd.set_option('display.width',260); pd.set_option('display.max_columns',20)
print(T.round(2).to_string(index=False)); print(); print(S.round(0).to_string()); print(); print(P.round(2).to_string(index=False))
rb=[]
for v,lab,vals in [('ipar_hozzaadott_pct','Ipar (GDP %)',[33,34,35,35.4,36,37]),('uzemanyag_export_pct','Üzemanyag-export (%)',[1.5,2,4,6,8,10]),('kitettseg_export_pct','Kitettség az exportban (%)',[0.7,0.8,0.87,0.95,1.05])]:
    for x in vals:
        d=base.copy(); d.loc[d.partner=='TW',v]=x; R3,N3=groups(d); rb.append({'változó':lab,'Tajvan értéke':x,'átfedési arány (%)':A(R3[v],N3[v])})
RB=pd.DataFrame(rb); print(); print(RB.round(1).to_string(index=False))
with pd.ExcelWriter('5_megallasi_pont.xlsx') as w:
    pd.DataFrame({'Megjegyzés':[
      'Kiindulás: 95%-os küszöb, a kizárt országok nélkül; reagáló = 1. szint; a 2. szintű országok az alapváltozatban egyik csoportban sincsenek.',
      'Átfedési arány: a reagáló–nem reagáló párok hány %-ában nagyobb a reagáló értéke (egyezés fél pont). 50% = nincs különbség; 100% / 0% = teljes szétválás. Statisztikai próba nincs.',
      'Időszak: minden mutató 2017–2019 átlag, vagyis a CBAM 2019. decemberi bejelentése előtti három év (kitettség: Eurostat Comext, EU27 import, CBAM I. melléklet CN-kódjai).',
      'Kitettség az export %-ában: Comext EUR érték USD-re váltva (EKB éves átlag 2017: 1,1297; 2018: 1,1810; 2019: 1,1195 – EKB-referenciaárfolyamok éves átlaga), osztva a WDI áruexporttal (TX.VAL.MRCH.CD.WT).',
      'Források: WDI (GDP/fő, ipar, üzemanyag-export, áruexport), WGI Regulatory Quality (0–100 skála), OWID/Ember (szén- és fosszilis arány), OWID/Global Carbon Budget + Maddison (CO₂-intenzitás).',
      'Tajvan-adatok: ipari hozzáadott érték és üzemanyag-export közelítő érték, másodlagos forrásból; áruexport 2017–2019: MOF (2017: revideált MOF-adat sajtóközlésből). Robusztussági vizsgálat: tajvan_robusztussag lap.',
      'Párosítás: a legközelebbi nem reagáló a standardizált log GDP/fő és log kitettség (millió EUR) szerinti euklideszi távolsággal; csak leíró célra.']}).to_excel(w,'olvass_el',index=False)
    D.to_excel(w,'adattabla',index=False); T.to_excel(w,'osszevetes_alap',index=False)
    S.to_excel(w,'erzekenyseg'); L.rename(columns=dict(zip(D.partner,D.orszag))).to_excel(w,'egy_kihagyasa'); P.to_excel(w,'parok',index=False); RB.to_excel(w,'tajvan_robusztussag',index=False)
