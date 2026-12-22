def alici_teklif(tur: int, ajan: dict) -> float:
      ham_teklif = ajan["ilk_teklif"] + (tur - 1) * ajan["artis"]
      return float(min(ajan["sinir"], ham_teklif))

def satici_teklif(tur: int, ajan: dict) -> float:
       ham_teklif = ajan["ilk_teklif"] - (tur - 1) * ajan["indirim"]
       return float(max(ajan["sinir"], ham_teklif))

def alici_teklif(tur: int, ajan: dict) -> float:
    ham_teklif = ajan["ilk_teklif"] + (tur - 1) * ajan["artis"]
    return float(min(ajan["sinir"], ham_teklif))


def satici_teklif(tur: int, ajan: dict) -> float:
    ham_teklif = ajan["ilk_teklif"] - (tur - 1) * ajan["indirim"]
    return float(max(ajan["sinir"], ham_teklif))


# Hızlı kontrol (30 turluk deneme)
kiraci = {"ilk_teklif": 15000, "sinir": 18000, "artis": 200}
ev_sahibi = {"ilk_teklif": 20000, "sinir": 17500, "indirim": 250}

for t in range(1, 31):
    print(f"Tur {t:2d}: Kiracı={alici_teklif(t, kiraci):.2f} | Ev Sahibi={satici_teklif(t, ev_sahibi):.2f}")

def pazarlik(alici: dict, satici: dict, maksimum_tur: int = 30) -> dict:
        gecmis = []
        for tur in range(1, maksimum_tur + 1):
         a_fiyat = alici_teklif(tur, alici)
        s_fiyat = satici_teklif(tur, satici)
        gecmis.append({"tur": tur, "alici": a_fiyat, "satici": s_fiyat})
        if a_fiyat >= s_fiyat:
            return {"durum": "anlasma", "tur": tur, "fiyat": float(s_fiyat), "gecmis": gecmis}
        return {"durum": "anlasma_yok", "tur": maksimum_tur, "fiyat": None, "gecmis": gecmis}

def alici_teklif(tur: int, ajan: dict) -> float:
    ham_teklif = ajan["ilk_teklif"] + (tur - 1) * ajan["artis"]
    return float(min(ajan["sinir"], ham_teklif))


def satici_teklif(tur: int, ajan: dict) -> float:
    ham_teklif = ajan["ilk_teklif"] - (tur - 1) * ajan["indirim"]
    return float(max(ajan["sinir"], ham_teklif))


def pazarlik(alici: dict, satici: dict, maksimum_tur: int = 30) -> dict:
    gecmis = []
    for tur in range(1, maksimum_tur + 1):
        a_fiyat = alici_teklif(tur, alici)
        s_fiyat = satici_teklif(tur, satici)
        gecmis.append({"tur": tur, "alici": a_fiyat, "satici": s_fiyat})
        if a_fiyat >= s_fiyat:
            return {"durum": "anlasma", "tur": tur, "fiyat": float(s_fiyat), "gecmis": gecmis}
    return {"durum": "anlasma_yok", "tur": maksimum_tur, "fiyat": None, "gecmis": gecmis}


def senaryoyu_ozetle(baslik: str, sonuc: dict) -> None:
    print(f"=== {baslik} ===")
    print("Durum:", sonuc["durum"])
    print("Tur:", sonuc["tur"])
    print("Anlaşılan Kira:", sonuc["fiyat"])
    print("Son 3 Tur:", sonuc["gecmis"][-3:])
    print()


# 1. Senaryo: Anlaşma Olan Kira Pazarlığı (En fazla 30 tur)
kiraci_anlasma = {"ilk_teklif": 15000, "sinir": 18000, "artis": 200}
ev_sahibi_anlasma = {"ilk_teklif": 20000, "sinir": 17500, "indirim": 250}

# 2. Senaryo: Anlaşma Olmayan Kira Pazarlığı (30 tur tamamlanır)
kiraci_anlasma_yok = {"ilk_teklif": 14000, "sinir": 16500, "artis": 200}
ev_sahibi_anlasma_yok = {"ilk_teklif": 21000, "sinir": 18000, "indirim": 200}

senaryoyu_ozetle("Senaryo 1 (Anlaşma Var)", pazarlik(kiraci_anlasma, ev_sahibi_anlasma, 30))
senaryoyu_ozetle("Senaryo 2 (Anlaşma Yok)", pazarlik(kiraci_anlasma_yok, ev_sahibi_anlasma_yok, 30))




def kontrolu_yazdir(kayit: dict) -> None:
    print(f"--- {kayit['tur']}. Tur Teklif Kontrolü ---")
    print(f"Kiracı Teklifi   : {kayit['alici']:.2f}")
    print(f"Ev Sahibi Talebi : {kayit['satici']:.2f}")
    if kayit["durum"] == "anlasma":
        print(f"Sonuç: ANLAŞMA VAR! (Uzlaşılan kira: {kayit['fiyat']:.2f})")
    else:
        print("Sonuç: ANLAŞMA YOK.")
    print() 

def kontrolu_yazdir(kayit: dict) -> None:
    print(f"--- {kayit['tur']}. Tur Teklif Kontrolü ---")
    print(f"Kiracı Teklifi   : {kayit['alici']:.2f}")
    print(f"Ev Sahibi Talebi : {kayit['satici']:.2f}")
    if kayit["durum"] == "anlasma":
        print(f"Sonuç: ANLAŞMA VAR! (Uzlaşılan kira: {kayit['fiyat']:.2f})")
    else:
        print("Sonuç: ANLAŞMA YOK.")
    print()

def tur_anlasma_kontrolu(tur_no: int, alici_teklifi: float, satici_teklifi: float) -> dict:
    anlasma_var = alici_teklifi >= satici_teklifi
    fiyat = float((alici_teklifi + satici_teklifi) / 2) if anlasma_var else None
    return {
        "tur": tur_no,
        "alici": float(alici_teklifi),
        "satici": float(satici_teklifi),
        "durum": "anlasma" if anlasma_var else "anlasma_yok",
        "fiyat": fiyat,
    }


tur_girdi = int(input("Hangi turu kontrol edelim? : "))
alici_girdi = float(input(f"{tur_girdi}. tur kiracı teklifi: "))
satici_girdi = float(input(f"{tur_girdi}. tur ev sahibi talebi: "))

manuel_kontrol = tur_anlasma_kontrolu(tur_girdi, alici_girdi, satici_girdi)
kontrolu_yazdir(manuel_kontrol)


manuel_kontrol = tur_anlasma_kontrolu(tur_girdi, alici_girdi, satici_girdi)
kontrolu_yazdir(manuel_kontrol)


def tur_anlasma_kontrolu(tur_no: int, alici_teklifi: float, satici_teklifi: float) -> dict:
    anlasma_var = alici_teklifi >= satici_teklifi
    fiyat = float((alici_teklifi + satici_teklifi) / 2) if anlasma_var else None
    return {
        "tur": tur_no,
        "alici": float(alici_teklifi),
        "satici": float(satici_teklifi),
        "durum": "anlasma" if anlasma_var else "anlasma_yok",
        "fiyat": fiyat,
    }

def proje_30_tur_pazarlik(alici: dict, satici: dict, maksimum_tur: int = 30) -> dict:
    gecmis = []
    for tur in range(1, maksimum_tur + 1):
        a_fiyat = alici_teklif(tur, alici)
        s_fiyat = satici_teklif(tur, satici)
        gecmis.append({"tur": tur, "alici": a_fiyat, "satici": s_fiyat})
        print(f"Tur {tur:2d}: Kiracı={a_fiyat:.2f} | Ev Sahibi={s_fiyat:.2f}")

        if a_fiyat >= s_fiyat:
            anlasma_fiyati = float((a_fiyat + s_fiyat) / 2)
            print(f"Anlaşma sağlandı! Uzlaşılan kira: {anlasma_fiyati:.2f}\n")
            return {
                "durum": "anlasma",
                "tur": tur,
                "fiyat": anlasma_fiyati,
                "gecmis": gecmis,
            }

    print(f"{maksimum_tur} tur bitti, anlaşma yok.\n")
    return {
        "durum": "anlasma_yok",
        "tur": maksimum_tur,
        "fiyat": None,
        "gecmis": gecmis,
    }


kiraci_30tur = {"ilk_teklif": 15000, "sinir": 18000, "artis": 200}
ev_sahibi_30tur = {"ilk_teklif": 20000, "sinir": 17500, "indirim": 250}

sonuc_30tur = proje_30_tur_pazarlik(kiraci_30tur, ev_sahibi_30tur, maksimum_tur=30)



