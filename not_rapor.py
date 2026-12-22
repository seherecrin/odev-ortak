# not_rapor.py
notlar = [45, 70, 85, 30, 90]
toplam = 0

for n in notlar:
    toplam = toplam + n

if len(notlar) > 0:
    ortalama = toplam / len(notlar)
    print("Ortalama:", ortalama)
    if ortalama >= 50:
        print("Genel durum: Basarili")
    else:
        print("Genel durum: Tekrar calisma gerekli")
