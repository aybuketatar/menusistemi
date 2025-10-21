import rommenu

kutuphane_listesi = []

def eser_ekle():
    print("\n--- Eser Ekle ---")
    ad = input("Eserin adını giriniz: ")
    yazar = input("Eserin yazarını giriniz: ")
    
    eser = {'ad': ad, 'yazar': yazar}
    kutuphane_listesi.append(eser)
    print(f"'{ad}' adlı eser eklendi!")

def eserleri_listele():
    print("\n--- Kütüphanedeki Eserler ---")
    if not kutuphane_listesi:
        print("Kütüphane boş.")
        return

    for eser in kutuphane_listesi:
        print(f"- Ad: {eser['ad']}, Yazar: {eser['yazar']}")

def eser_ara():
    print("\n--- Eser Ara ---")
    arama = input("Aramak istediğiniz adı veya yazarı girin: ").lower()
    
    bulunanlar = []
    for eser in kutuphane_listesi:
        if arama in eser['ad'].lower() or arama in eser['yazar'].lower():
            bulunanlar.append(eser)
    
    if bulunanlar:
        print("\nSonuçlar:")
        for eser_bulunan in bulunanlar:
            print(f"- Ad: {eser_bulunan['ad']}, Yazar: {eser_bulunan['yazar']}")
    else:
        print("Eser bulunamadı.")

uygmenu = rommenu.MenuSistemi()
uygmenu.karsilama("KÜTÜPHANE PROGRAMI")
uygmenu.opsiyon_ekle("Eser Ekle", eser_ekle)
uygmenu.opsiyon_ekle("Eserleri Listele", eserleri_listele)
uygmenu.opsiyon_ekle("Eser Ara", eser_ara)
uygmenu.menuOlustur()