toplam_fiyat = float(input("Toplam fiyatı girin: "))
if toplam_fiyat > 10000:
    indirim_orani = 0.20
elif 5000 <= toplam_fiyat <= 9999:
    indirim_orani = 0.10
else:
    indirim_orani = 0
odenecek_fiyat = toplam_fiyat - (toplam_fiyat * indirim_orani)
print("Uygulanan indirim oranı: %", int(indirim_orani * 100))
print("Ödenecek fiyat:", odenecek_fiyat)