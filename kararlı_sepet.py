sepet_tutari = float(input("Lütfen mevcut sepet tutarını giriniz (tl):"))
kullanici_yasi = int(input("Lütfen yaşınızı giriniz: "))
kupon_kod_aktif_mi = True
indirim_onaylandi_mi = kupon_kod_aktif_mi and (kullanici_yasi >= 18 or sepet_tutari > 500)
print("/n--- Mantıksal Analiz Sonucu")
print(f"Kupon Durmu : {kupon_kod_aktif_mi}")
print(f"Birleşik Şart Sağlandımı : {indirim_onaylandi_mi}")
print("------------------")
if indirim_onaylandi_mi :
    indirim_miktari = sepet_tutari *0.10
    odenecek_tutar = sepet_tutari - indirim_miktari
    print(f"Tebrikler Kampanya Şartlarını Sağladınız")
    print(f"uygulanan İndirim  {indirim_miktari:.2f}TL")
    print(f"Net ödenecek Tutar {odenecek_tutar:.2}")
else:
    print(f"Maalesef kampanya şartları sağlanamadı")
    print(f"net ödenecek tutar {sepet_tutari:.2}")