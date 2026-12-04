"""A kitettségi alaptábla (kitettseg_alap.csv) felépítése a cbam_import_<év>.csv fájlokból.
Használat: python3 kitettseg_epit.py <kimenet.csv> <év1> <év2> <év3>
atlag = a CBAM-áruk uniós importjának három éves átlaga (hiányzó év = 0);
reszesedes = atlag / az összes partner atlag-összege; kumulalt = csökkenő sorrendben halmozott részesedés."""
import sys, pandas as pd, pycountry
out, evek = sys.argv[1], sys.argv[2:]
cb, ossz = {}, {}
for y in evek:
    d = pd.read_csv(f'cbam_import_{y}.csv', keep_default_na=False, na_values=[''])
    cb[y] = d[d.agazat != 'OSSZES_ARU'].groupby('partner').import_eur.sum()
    ossz[y] = d[d.agazat == 'OSSZES_ARU'].set_index('partner').import_eur
k = pd.concat(cb, axis=1).fillna(0)
k = k[~k.index.str.startswith('Q')]   # Q-kezdetű kód nem ország (bizalmas, nem meghatározott)
k['atlag'] = k[evek].mean(axis=1)
k['osszes_eu_import_atlag'] = pd.concat(ossz, axis=1).reindex(k.index).fillna(0).mean(axis=1)
k = k.sort_values('atlag', ascending=False)
k['reszesedes'] = k.atlag / k.atlag.sum(); k['kumulalt'] = k.reszesedes.cumsum()
KULON = {'TW': 'Taiwan', 'XS': 'Serbia', 'XK': 'Kosovo', 'XC': 'Ceuta', 'XL': 'Melilla'}   # Comext-sajátos kódok
def nev(p):
    if p in KULON: return KULON[p]
    c = pycountry.countries.get(alpha_2=p); return c.name if c else p
k['orszag'] = [nev(p) for p in k.index]
k.index.name = 'partner'; k.to_csv(out)
print(out, len(k), 'sor')
