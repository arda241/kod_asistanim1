print("=== KOD İSİSTAN SİSTEMİNE HOŞ GELDİNİZ===")
kullanici_adi = input("Lütfen adınızı girin: ")
print(f"Merhaba {kullanici_adi}. Giriş başarılı. Lütfen yapmak istediğiniz işlemi seçiniz:\n")
print("1 - Siber güvenlik ve kimlik doğrulama testi")
print("2 - kararlı vücut kitle endeksi hesaplayıcı")
print("3 - sistem sürüm bilgisi ve çıkış")
secim = input("\nSeçiminiz (1/2/3): ")
if secim == "1":
    print("\n[SİBER GÜVENLİK MODÜLÜ AKTİF]")
    kullanici_turu = input("kullanıcı türünüzü giriniz (yönetici/misafir): ")
    if kullanici_turu == "yönetici":
        print("tam yetki sağlandı. Tüm kaynak kodlar erişime açık.")
    elif kullanici_turu == "misafir":
        print("kısıtlı yetki sağlandı. Sadece okuma modundasınız.")
    else:
        print("tanımsız rol Güvenlik protokolü devreye girdi")

elif secim == "2":
    print("\n[VÜCUT KİTLE ENDEKSİ HESAPLAYICI AKTİF]")
    kilo = float(input("Kilonuzu giriniz (kg): "))
    boy = float(input("boyunuzu giriniz (örn:1.75): "))
    vki = kilo / (boy ** 2)
    print (f"\nhesaplanan indeks değeriniz:{vki:.2f}")
    if vki < 18.5:
        print("durum: Standart değerlerin altındasınız")
    elif 18.5 <= vki <25:
        print("durum: Tebrikler, standart değerdesiniz")
    else:
        print("durum: Standart değerlerin üzerindesiniz")
elif secim == "3":
    print(f"\nSistemden çıkılıyor... Güvenli günler dileriz {kullanici_adi}")
    print("mevcut proje deposu: Github v0.3 - kararlı sürüm.")
else:
    print("\n hatalı seçim Lütfen menüde belirtilen rakamlardan (1,2 veya 3)birini giriniz")