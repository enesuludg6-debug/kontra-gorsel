"""SEC XBRL (data.sec.gov companyfacts) -> kalite.py girdisi (Enes 16.12: Unusual Whales kapanıyor; birincil kaynak, ücretsiz).
Kullanım: python3 kod/sec_tablo.py <TICKER> [fiyat] > /home/claude/scratch/kalite_<T>.json
Gerekli: data.sec.gov ve www.sec.gov izinli alan adı (Ayarlar > Capabilities). Erişilemezse çıkış kodu 2 ve 'ERISIM YOK'
yazar -> 90 §3-b yedek sırasına geçilir (Alpha Vantage tabloları, sonra şirket bülteni/stockanalysis WebFetch).
Akış kalemleri (gelir, nakit akışı) 10-Q'da yılbaşından birikimli olabilir: çeyrek = birikimli farkı; 4. çeyrek = yıl − 9 ay.
Bulunamayan kalem null yazılır ve ekrana 'EKSIK' diye basılır (kalite.py zorunlu alanlarda durur; elle tamamla)."""
import json, os, sys, urllib.request
from datetime import date

UA = {"User-Agent": os.environ.get("SEC_UA", "EnesPortfoy personal research"), "Accept-Encoding": "identity"}  # SEC iletişimli UA ister; SEC_UA ile verilebilir
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r: return json.load(r)
    except Exception as e:
        print(f"ERISIM YOK: {u} ({e})", file=sys.stderr); sys.exit(2)
T = sys.argv[1].upper(); FIYAT = float(sys.argv[2]) if len(sys.argv) > 2 else None
CJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veri", "cik.json")  # www.sec.gov e-postalı UA ister; önce yerel harita
cm = json.load(open(CJ)) if os.path.exists(CJ) else {}
cik = cm.get(T) or next((v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values() if v["ticker"] == T), None)
if cik and T not in cm: cm[T] = cik; json.dump(cm, open(CJ, "w"), indent=0, sort_keys=True)
if not cik: print("CIK bulunamadi: WebSearch '<şirket> CIK' ile bul, veri/cik.json'a ekle (www.sec.gov e-postalı UA ister; SEC_UA ortam değişkeni)", file=sys.stderr); sys.exit(2)
CF = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"); F = CF["facts"]; print("SIRKET:", CF.get("entityName"), "CIK", cik, file=sys.stderr)
G = {**F.get("us-gaap", {}), **F.get("dei", {})}
def seri(adlar, birim="USD"):
    for a in adlar:
        if a in G and birim in G[a]["units"]: return a, G[a]["units"][birim]
    return None, []
d_ = lambda s: date.fromisoformat(s)
def akis1(adlar):
    """çeyrek sonu -> çeyreklik değer (mn)."""
    ad, v = seri(adlar)
    if not v: return ad, {}
    v = [x for x in v if x.get("form") in ("10-Q", "10-K", "10-Q/A", "10-K/A") and "start" in x]
    son = {}
    for x in v: son[(x["start"], x["end"])] = x["val"]  # son dosyalanan kazanır
    q = {}
    for (s, e), val in son.items():
        g = (d_(e) - d_(s)).days
        if 80 <= g <= 100: q[e] = val
    for (s, e), val in sorted(son.items(), key=lambda k: k[0][1]):
        g = (d_(e) - d_(s)).days
        if g > 100 and e not in q:  # birikimli: aynı başlangıçlı bir önceki birikimli ya da çeyrekler toplamı
            onc = [(e2, v2) for (s2, e2), v2 in son.items() if s2 == s and d_(e2) < d_(e) and (d_(e) - d_(e2)).days in range(80, 101)]
            if onc: q[e] = val - onc[0][1]
            else:
                ic = [q[k] for k in q if d_(s) < d_(k) < d_(e)]
                if len(ic) == round(g / 91) - 1: q[e] = val - sum(ic)
    return ad, {k: v / 1e6 for k, v in q.items()}
def stok1(adlar, birim="USD", bol=1e6):
    ad, v = seri(adlar, birim)
    o = {}
    for x in v:
        if x.get("form") in ("10-Q", "10-K", "10-Q/A", "10-K/A") and "start" not in x: o[x["end"]] = x["val"] / bol
    return ad, o
def birlestir(f, adlar, *a):
    """Etiketleri öncelik sırasıyla birleştirir: her çeyrek için ilk dolu etiket."""
    o, kul = {}, []
    for ad in adlar:
        _, m = f([ad], *a)
        yeni = {k: v for k, v in m.items() if k not in o}
        if yeni: o.update(yeni); kul.append(ad)
    return "+".join(kul) or None, o
def akis(adlar): return birlestir(akis1, adlar)
def stok(adlar, birim="USD", bol=1e6): return birlestir(stok1, adlar, birim, bol)
A = {
 "rev": (akis, ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"]),
 "cogs": (akis, ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold"]),
 "gp": (akis, ["GrossProfit"]),
 "oi": (akis, ["OperatingIncomeLoss"]),
 "ni": (akis, ["NetIncomeLoss", "ProfitLoss"]),
 "cfo": (akis, ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"]),
 "capex": (akis, ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]),
 "sbc": (akis, ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"]),
 "sga": (akis, ["SellingGeneralAndAdministrativeExpense", "GeneralAndAdministrativeExpense"]),
 "dep": (akis, ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "Depreciation"]),
 "buy": (akis, ["PaymentsForRepurchaseOfCommonStock"]),
 "div": (akis, ["PaymentsOfDividends", "PaymentsOfDividendsCommonStock"]),
 "inv": (stok, ["InventoryNet"]),
 "rec": (stok, ["AccountsReceivableNetCurrent", "ReceivablesNetCurrent", "AccountsAndOtherReceivablesNetCurrent", "AccountsNotesAndLoansReceivableNetCurrent", "AccountsReceivableNet"]),
 "ap": (stok, ["AccountsPayableCurrent", "AccountsPayableAndAccruedLiabilitiesCurrent"]),
 "cash": (stok, ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "Cash"]),
 "eq": (stok, ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"]),
 "ta": (stok, ["Assets"]), "tl": (stok, ["Liabilities"]),
 "ca": (stok, ["AssetsCurrent"]), "cl": (stok, ["LiabilitiesCurrent"]),
 "re": (stok, ["RetainedEarningsAccumulatedDeficit"]),
 "ppe": (stok, ["PropertyPlantAndEquipmentNet"]),
 "ertelenmis": (stok, ["ContractWithCustomerLiabilityCurrent", "ContractWithCustomerLiability", "DeferredRevenueCurrent"]),
}
R, kaynak = {}, {}
for k, (f, adlar) in A.items(): kaynak[k], R[k] = f(adlar)
_, borc1 = stok(["LongTermDebtNoncurrent", "LongTermDebt"]); _, borc2 = stok(["LongTermDebtCurrent", "DebtCurrent", "ShortTermBorrowings"])
_, hisse = stok(["CommonStockSharesOutstanding", "EntityCommonStockSharesOutstanding"], "shares", 1e6)
Q = sorted(R["rev"])[-8:]
def al(m, q):
    if q in m: return m[q]
    yakin = [k for k in m if abs((d_(k) - d_(q)).days) <= 10]
    return m[yakin[0]] if yakin else None
out = {"hisse": T, "ceyrek": Q, "fiyat": FIYAT, "kaynak": "SEC XBRL companyfacts", "etiketler": kaynak}
for k in A: out[k] = [al(R[k], q) for q in Q]
if all(v is None for v in out["gp"]) or any(v is None for v in out["gp"]):
    out["gp"] = [(r - c) if (r is not None and c is not None) else g for r, c, g in zip(out["rev"], out["cogs"], out["gp"])]
out["debt"] = [(al(borc1, q) or 0) + (al(borc2, q) or 0) for q in Q]
out["sh"] = [al(hisse, q) for q in Q]
ZOR = "rev gp cogs oi ni cfo capex sbc inv rec ap debt cash eq ta tl ca cl re sh".split()
for k in list(out):
    if isinstance(out[k], list) and k != "ceyrek" and any(v is None for v in out[k]):
        print(f"EKSIK {k}: {out[k]} ({kaynak.get(k)})", file=sys.stderr)
        if k not in ZOR and all(v is None for v in out[k]): del out[k]
print(json.dumps(out, ensure_ascii=False))
