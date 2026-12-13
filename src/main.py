def anahtar_al():
    """Kullanıcıdan geçerli bir tam sayı şifreleme anahtarı alır."""
    while True:
        try:
            anahtar = int(input("Şifreleme anahtarını gir: "))
            return anahtar % 26

        except ValueError:
            print("Hatalı giriş! Lütfen tam sayı gir.")


def ascii_goster(metin):

    """
    Metindeki karakterlerin ASCII değerlerini ve ikilik karşılıklarını gösterir.
    """

    print("\nKarakter | ASCII | Binary")
    print("--------------------------")

    for karakter in metin:
        deger = ord(karakter)

        if deger < 128:
            ikilik = format(deger, "08b")
            print(karakter, "|", deger, "|", ikilik)

        else:
            print(karakter, "karakteri ASCII tablosunda bulunmuyor.")



def sezar_sifrele(metin, anahtar):

    """
    Verilen metindeki İngilizce harfleri belirlenen anahtar kadar kaydırarak şifreler.
    """

    sonuc = ""

    for karakter in metin:
        if "A" <= karakter <= "Z":
            konum = ord(karakter) - ord("A")
            yeni_konum = (konum + anahtar) % 26
            sonuc += chr(yeni_konum + ord("A"))

        elif "a" <= karakter <= "z":
            konum = ord(karakter) - ord("a")
            yeni_konum = (konum + anahtar) % 26
            sonuc += chr(yeni_konum + ord("a"))

        else:
            sonuc += karakter

    return sonuc


def sezar_sifre_coz(metin, anahtar):
    """Şifrelenmiş metni negatif anahtar kullanarak çözer."""
    return sezar_sifrele(metin, -anahtar)


# Ana menü

def ana_menu():
    """Programın ana menüsünü yönetir."""

    while True:
        print("\n===== ASCII VE SEZAR PROGRAMI =====")
        print("1 - ASCII değerlerini göster")
        print("2 - Metin şifrele")
        print("3 - Şifre çöz")
        print("0 - Programdan çık")

        secim = input("Seçiminiz: ")

        if secim == "1":
            metin = input("Bir metin giriniz: ")
            ascii_goster(metin)

        elif secim == "2":
            metin = input("Şifrelenecek metni gir: ")
            anahtar = anahtar_al()
            sifreli = sezar_sifrele(metin, anahtar)
            print("Şifrelenmiş metin:", sifreli)

        elif secim == "3":
            metin = input("Çözülecek metni gir: ")
            anahtar = anahtar_al()
            cozulmus = sezar_sifre_coz(metin, anahtar)
            print("Çözülmüş metin:", cozulmus)

        elif secim == "0":
            print("Program kapatılıyor...")
            break

        else:
            print("Geçersiz seçim yaptınız!")

ana_menu()
