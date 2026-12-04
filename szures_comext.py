"""CBAM-áruk uniós (EU27) importja partnerországonként a Comext éves fájljaiból.
Használat: python3 szures_comext.py <bemeneti .dat> <kimeneti .csv>
Szabályok: az (EU) 2023/956 rendelet I. melléklete (konszolidált, 2025.10.20.).
Az 'ex 2507 00 80' (kaolinos agyagok egy része) nem választható le CN8 szinten, ezért kimarad.
"""
import csv, sys, collections
EU27 = set("AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split())
INCL = ["25231000","25232100","25232900","25233000","25239000",   # cement
        "27160000",                                                # villamos energia
        "28080000","2814","28342100","3102","3105",                # műtrágyák
        "72","26011200","7301","7302","730300","7304","7305","7306","7307","7308","730900","7310","731100","7318","7326",  # vas, acél
        "7601","7603","7604","7605","7606","7607","7608","76090000","7610","76110000","7612","76130000","7614","7616",       # alumínium
        "28041000"]                                                # hidrogén
EXCL = ["72022","72023000","72025000","72027000","72028000","720291","720292","720293","720299","7204","31056000"]
SECTOR = {"2523":"cement","2716":"villamos energia","2808":"műtrágya","2814":"műtrágya","2834":"műtrágya","3102":"műtrágya","3105":"műtrágya",
          "72":"vas és acél","2601":"vas és acél","73":"vas és acél","76":"alumínium","2804":"hidrogén"}
def is_cbam(cn):
    if not (len(cn)==8 and cn.isdigit()): return False
    if any(cn.startswith(x) for x in EXCL): return False
    return any(cn.startswith(x) for x in INCL)
def sector(cn):
    for k in sorted(SECTOR, key=len, reverse=True):
        if cn.startswith(k): return SECTOR[k]
cbam = collections.defaultdict(float); osszes = collections.defaultdict(float)
with open(sys.argv[1]) as fh:
    r = csv.reader(fh); h = next(r)
    iR,iP,iN,iF,iV = (h.index(x) for x in ("REPORTER","PARTNER","PRODUCT_NC","FLOW","VALUE_EUR"))
    for row in r:
        if row[iF] != "1" or row[iR] not in EU27: continue
        p = row[iP]
        if p in EU27 or p == "GB_INTRA": continue
        cn = row[iN]
        if cn == "TOTAL": continue
        v = float(row[iV] or 0)
        osszes[p] += v
        if is_cbam(cn): cbam[(p, sector(cn))] += v
with open(sys.argv[2], "w", newline="") as out:
    w = csv.writer(out); w.writerow(["partner","agazat","import_eur"])
    for (p,s),v in sorted(cbam.items()): w.writerow([p,s,round(v)])
    for p,v in sorted(osszes.items()): w.writerow([p,"OSSZES_ARU",round(v)])
print("kész", sys.argv[1])
