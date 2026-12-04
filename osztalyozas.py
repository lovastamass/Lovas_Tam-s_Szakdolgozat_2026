import pandas as pd
c=pd.read_csv('kitettseg_alap.csv',keep_default_na=False,index_col=0)
c.columns=[str(x) for x in c.columns]
prev=c.kumulalt-c.reszesedes
for t in (90,95,98): c[f'minta_{t}']=prev<t/100
ANNEX3={'NO','CH','IS','LI'}
CAND={'TR','UA','XS','BA','MK','MD','AL','ME','GE'}
PRE={'CN':'Kína: regionális kísérleti ETS-ek 2013-tól (A szabály: kizárásnál bármely szint számít)','KR':'Korea: ETS 2015','CA':'Kanada: szövetségi rendszer 2019','ZA':'Dél-Afrika: szén-adó 2019. jún.','JP':'Japán: szén-adó 2012','KZ':'Kazahsztán: ETS 2013','CL':'Chile: szén-adó 2017','MX':'Mexikó: szén-adó 2014','CO':'Kolumbia: szén-adó 2017','AR':'Argentína: szén-adó 2018','NZ':'Új-Zéland: ETS 2008','SG':'Szingapúr: szén-adó 2019. jan.',
     'US':'USA: tagállami árazás 2020 előtt (RGGI 2009, Kalifornia 2012); A szabály: kizárásnál bármely szint számít; szövetségi árazás nincs'}
T1,T2,NR='1. szint','2. szint','nem reagált'
# kód: (státusz, indoklás, elfogadás/dátum, számít a 2019. dec.-i kezdőpontnál, számít a 2021. júl.-i kezdőpontnál)
E={
 'GB':(T1,'saját CBAM: Finance Act 2026 (Royal Assent 2026. márc. 18., másodlagos forrás) + rendeletek (SI 2026/802, /995), hatály 2027. jan. 1.; a karbonár 2020 előtti (EU ETS, CPS 2013), ezért csak a határkiigazítás számít','2026. márc. (hatály: 2027. jan. 1.)',True,True),
 'IN':(T1,'Carbon Credit Trading Scheme: Energy Conservation (Amendment) Act 2022, notifikáció 2023 (saját tudás, ~80%, nem forrásból); intenzitási célok 2025. okt. és 2026. jan. (PIB; ICAP 2026. márc.)','2023',True,True),
 'TW':(T1,'Climate Change Response Act (2023); szén-díj rendeletek 2024. aug., 300 TWD/tCO2e, első befizetés 2026. máj. (ICAP; Eco-Business 2026. jún.); ETS: mérlegelés alatt','2023–2024',True,True),
 'BR':(T1,'Lei 15.042/2024. dec. 11. (SBCE), hatály a kihirdetéssel; a rendszer még nem működik – jogilag elfogadott, de nem működő árazás (B-kockázat)','2024. dec. 11.',True,True),
 'VN':(T1,'LEP 72/2020/QH14 (2020. nov. 17.) ETS-mandátum; Decree 06/2022; kísérleti ETS Decree 119/2025; a törvény előkészítése a bejelentés előtt indult (~70%) – időzítésalapú besorolás','2020. nov. 17. (2021. júl.-i kezdőpontnál: 2022, Decree 06/2022)',True,True),
 'ID':(T1,'Perpres 98/2021 és Law 7/2021 (szén-adó), 2021. okt.; ETS (áramszektor) 2023-tól; a szén-adó csúszik','2021. okt.',True,True),
 'IL':(T1,'szén-adó: kormányhatározat (2021. aug. vagy 2024. jan. – ELLENŐRIZENDŐ), jövedéki rendeletek, hatály 2025-től (WB: Implemented)','2021–2025',True,True),
 'TH':(T1,'Government Gazette 2025. ápr. 22.: 200 THB/tCO2e szénár a kőolajtermékekre, jövedéki adóba ágyazva, a kihirdetés másnapján hatályos (Enviliance); kabinet 2025. jan. 21. (IEA, EY); klímatörvény még tervezet','2025. ápr. 22.',True,True),
 'MY':(T2,'szén-adó: törvény még nincs (2026. jún.: törvényjavaslat végső szövegezés alatt), ETS mérlegelés alatt','2024–2026 (bejelentés)',True,True),
 'BH':(T2,'mindkét kamara jóváhagyott egy szén-adót tartalmazó törvényjavaslatot (2025. márc., Carbon Pulse – fizetős), a király megerősítése hátra; kihirdetés nem igazolt (ha megtörtént: 1. szint); Shura-elnök: a kormány halad a jogszabályokkal (GDN 2025. ápr.)','2025. márc.',True,True),
 'MA':(T2,'Finance Law 2025: szén-adó előirányozva, 2026-os hatállyal (IEA); a 2026-os költségvetési javaslat új szén-adót javasol (Regfollower 2025. okt.); a Világbankra hivatkozó hír szerint 2026-ban hatályba lépett (le360, egyetlen forrás) – kihirdetés ELLENŐRIZENDŐ','2024. dec.–2026',True,True),
 'RU':(NR,'nincs országos árazás; a szahalini ETS-kísérlet regionális (2022-es szövetségi törvény alapján) – az A szabály szerint nem reakció; önkéntes kreditpiac (296-FZ); sajtóhír szerint saját CBAM-analóg szén-adó kidolgozása indult (megerősítés nélkül); WTO-vita 2025–26; 2022 után az uniós kereskedelem szankciók miatt torz','–',False,False),
 'AE':(NR,'szövetségi klímatörvény 2024/2025, MRV és nemzeti kreditnyilvántartás – árazás nincs','–',False,False),
 'MZ':(NR,'csak szén-piaci szabályozási konzultáció, a szén-adó csak opció (IGC 2025)','–',False,False),
 'BY':(NR,'nem találtam elfogadott árazást; 2021-ben a kormány tervet készített a CBAM hatásainak enyhítésére (BelTA, 2021. máj.); akadémiai értékelés (2024): az intézményi-jogi feltételek nem alakultak ki; kereskedelme 2022 után torz','–',False,False),
 'DZ':(NR,'csak szakértői javaslatok, UNDP-műhely (2025. szept.) és CCS-tervek; szén-adó/ETS nincs','–',False,False),
 'EG':(NR,'csak névtelen kormányzati forrásra hivatkozó sajtóhírek (EnterpriseAM 2025–26) egy tervezett szén-adóról; kormányzati törvényjavaslat nincs, csak képviselői tervezet (2026. szept.); OECD 2024: nincs szén-adó','–',False,False),
 'TN':(NR,'csak vita és uniós támogatási programok; szén-piac kihasználatlan (allAfrica 2026. márc.)','–',False,False),
 'TT':(NR,'csak mérlegelés: az IMF (2025) és a jegybank munkaanyaga (2026. márc.) a szén-adó bevezetésének hatásait modellezi; döntés nincs','–',False,False),
 'IR':(NR,'nincs árazás; 2025-ös források szerint nem lépett a szén-piacokra (Shana 2025. dec.)','–',False,False),
 'SA':(NR,'önkéntes szén-piaci platform (RVCMC), kötelező szabályozás még nincs (Columbia CGEP)','–',False,False),
 'OM':(NR,'kabinet 2026. máj.: szén-piaci szabályozási keret (hitelesített kreditek), belföldi kibocsátás árazása nincs – határeset','–',False,False),
}
def stat(p):
    if p in ANNEX3: return ('kizárva','CBAM alól mentes (III. melléklet), EU ETS-hez kapcsolt','–',False,False)
    if p in CAND: return ('kizárva','EU-tagjelölt – ETS-csatlakozás kötelező lesz','–',False,False)
    if p in PRE: return ('kizárva',PRE[p]+' (2020 előtti karbonár)','–',False,False)
    if p in E: return E[p]
    return (NR,'Dashboard, IISD és célzott keresés alapján nincs új nemzeti intézkedés (hiányt nem bizonyít)','–',False,False)
t=pd.concat([pd.read_csv(f'total_{y}.csv',keep_default_na=False,na_values=['']).set_index('partner').total_eur for y in (2017,2018,2019)],axis=1).mean(axis=1)
c['osszes_termekszint_atlag']=c.osszes_eu_import_atlag
c['osszes_eu_import_atlag']=t.reindex(c.index)   # nevező: TOTAL sorok (javítva)
st=[stat(p) for p in c.index]
c['statusz']=[a[0] for a in st]; c['indoklas']=[a[1] for a in st]; c['elfogadas']=[a[2] for a in st]
c['szamit_2019_12']=[a[3] for a in st]; c['szamit_2021_07']=[a[4] for a in st]
out=c[['orszag','reszesedes','kumulalt','minta_90','minta_95','minta_98','statusz','indoklas','elfogadas','szamit_2019_12','szamit_2021_07','2017','2018','2019','osszes_eu_import_atlag']].copy()
out.insert(1,'atlag_millio_eur',(c.atlag/1e6).round(1)); out['reszesedes']=(out.reszesedes*100).round(2); out['kumulalt']=(out.kumulalt*100).round(1)
inc=["25231000","25232100","25232900","25233000","25239000","27160000","28080000","2814","28342100","3102","3105","72","26011200","7301","7302","730300","7304","7305","7306","7307","7308","730900","7310","731100","7318","7326","7601","7603","7604","7605","7606","7607","7608","76090000","7610","76110000","7612","76130000","7614","7616","28041000"]
exc=["72022","72023000","72025000","72027000","72028000","720291","720292","720293","720299","7204","31056000"]
rules=pd.DataFrame({'szabaly':['bele']*len(inc)+['ki']*len(exc),'cn_elotag':inc+exc})
with pd.ExcelWriter('4_megallasi_pont_kodolas.xlsx') as w:
    out.to_excel(w,sheet_name='orszaglista'); rules.to_excel(w,sheet_name='CN_szuro',index=False)
for t in (90,95,98): print(t, out[out[f'minta_{t}']].statusz.value_counts().to_dict())
print(out[out.minta_98][['orszag','atlag_millio_eur','reszesedes','kumulalt','minta_95','statusz']].to_string())
