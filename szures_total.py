"""Az EU27 teljes importja (TOTAL sorok) partnerenként – a CBAM-arány nevezőjéhez.
Használat: python3 szures_total.py <bemeneti .dat> <kimeneti .csv>
Konvenció: EU27 bejelentő, FLOW=1, EU27-en kívüli partner (GB minden TRADE_TYPE-pal), minden STAT_PROCEDURE összeadva; Q-kezdetű partnerkód (nem ország) kizárva."""
import csv, sys, collections
EU27=set("AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split())
tot=collections.defaultdict(float)
with open(sys.argv[1]) as fh:
    r=csv.reader(fh); h=next(r)
    iR,iP,iN,iF,iV=(h.index(x) for x in ("REPORTER","PARTNER","PRODUCT_NC","FLOW","VALUE_EUR"))
    for row in r:
        if row[iN]!="TOTAL" or row[iF]!="1" or row[iR] not in EU27: continue
        p=row[iP]
        if p in EU27 or p.startswith("Q") or p=="GB_INTRA": continue
        tot[p]+=float(row[iV] or 0)
with open(sys.argv[2],"w",newline="") as o:
    w=csv.writer(o); w.writerow(["partner","total_eur"])
    for p,v in sorted(tot.items()): w.writerow([p,round(v)])
print("kész",sys.argv[1])
