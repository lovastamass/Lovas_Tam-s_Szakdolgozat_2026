# szakdolgozat-cbam

A „A klímapolitikai szabályozás új határai: az ETS és a CBAM” című szakdolgozat (Lovas Tamás, Budapesti Corvinus Egyetem, 2026) empirikus összevetésének szkriptjei és származtatott adatai.

## Tartalom

A tárhely a szkripteket, a 2017–2019-es Comext-kivonatokat (`cbam_import_*.csv`, `total_*.csv`), a származtatott táblákat, az ábrát és a felhasznált nyilvános forrásadatokat (Világbank WDI és WGI, Our World in Data) tartalmazza. A nyers Eurostat Comext-fájlok (`full_YYYY52.dat`) méretük miatt nem szerepelnek.

## Futtatás

```
pip install -r requirements.txt
python3 kitettseg_epit.py kitettseg_alap.csv 2017 2018 2019
python3 osztalyozas.py
python3 valtozok.py
python3 elemzes.py > elemzes_kimenet.txt
python3 abra_tablak.py
```

Az `abra_tablak.py` az ábrát és a táblákat az `Abra_tablak/` almappába írja.

A `szures_comext.py` és a `szures_total.py` a nyers Comext-fájlokból állítja elő a kivonatokat (`python3 szures_comext.py <nyers fájl> <kimenet>`).

## Források

| Adat | Forrás |
|---|---|
| CBAM-köteles áruk és a teljes uniós import partnerenként | Eurostat Comext |
| Áruexport, egy főre jutó GDP, ipar hozzáadott értéke, fosszilis energiahordozók exportja | Világbank, WDI |
| A szabályozás minősége | Világbank, WGI (Tajvan: WGI 2026 teljes adatállomány) |
| A szén és a fosszilis energiahordozók aránya a villamosenergia-termelésben | Ember, Our World in Data feldolgozásában |
| Szén-dioxid-intenzitás | Global Carbon Budget, Our World in Data feldolgozásában |
| EUR/USD éves átlagárfolyam | Európai Központi Bank (a `valtozok.py`-ban rögzítve) |

Tajvan egyes mutatói közelítő értékek, ezeket a `valtozok.py` rögzíti, hatásukat az `5_megallasi_pont.xlsx` `tajvan_robusztussag` lapja mutatja. A forrásadatok saját felhasználási feltételeik szerint használhatók.
