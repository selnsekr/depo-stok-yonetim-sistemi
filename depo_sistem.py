import json

class Urun:
    def __init__(self, urun_id, ad, stok, fiyat):
        self.urun_id = urun_id
        self.ad = ad
        self.stok = int(stok)
        self.fiyat = str(fiyat)

class Siparis:
    def __init__(self, siparis_id, urun_id, urun_ad, adet):
        self.siparis_id = siparis_id
        self.urun_id = urun_id
        self.urun_ad = urun_ad
        self.adet = int(adet)

urunler = []
siparisler = []
URUN_DOSYA = "urunler.json"
SIPARIS_DOSYA = "siparisler.json"

def kaydet():
    with open(URUN_DOSYA, "w", encoding="utf-8") as f:
        json.dump([u.__dict__ for u in urunler], f, ensure_ascii=False, indent=4)
    with open(SIPARIS_DOSYA, "w", encoding="utf-8") as f:
        json.dump([s.__dict__ for s in siparisler], f, ensure_ascii=False, indent=4)

def yukle():
    urunler.clear()
    siparisler.clear()
    try:
        with open(URUN_DOSYA, "r", encoding="utf-8") as f:
            data = json.load(f)
            for u in data:
                urunler.append(Urun(u["urun_id"], u["ad"], u["stok"], u["fiyat"]))
    except: pass
    try:
        with open(SIPARIS_DOSYA, "r", encoding="utf-8") as f:
            data = json.load(f)
            for s in data:
                siparisler.append(Siparis(s["siparis_id"], s["urun_id"], s["urun_ad"], s["adet"]))
    except: pass