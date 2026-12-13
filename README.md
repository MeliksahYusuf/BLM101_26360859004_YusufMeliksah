# ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu

## Proje Bilgileri

- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
- **Proje No:** 5
- **Proje Konusu:** Karakter Temsili ve Metin Gizleme (ASCII & Sezar Şifreleme)
- **Programlama Dili:** Python
- **Python Sürümü:** 3.14.10
- **Geliştirme Ortamı:** Visual Studio Code

## Öğrenci Bilgileri

- **Ad Soyad:** Yusuf Melikşah
- **Öğrenci Numarası:** 26360859004



## Programın Amacı

Bu projenin amacı, karakterlerin bilgisayar ortamında nasıl temsil edildiğini ASCII standardı üzerinden incelemek ve Sezar şifreleme algoritmasını kullanarak temel metin şifreleme işlemlerini gerçekleştirmektir.

Program, kullanıcıdan alınan metinlerdeki karakterlerin ASCII değerlerini ondalık (decimal) ve ikilik (binary) sistemde gösterir. Ayrıca kullanıcı tarafından belirlenen sayısal anahtara göre İngilizce alfabedeki harfleri kaydırarak metin şifreleme ve şifre çözme işlemleri yapar.



## Programın Özellikleri

- Girilen metindeki ASCII karakterlerinin sayısal değerlerini gösterir.
- Karakterlerin ikilik (binary) karşılıklarını gösterir.
- Kullanıcının belirlediği anahtarla metin şifreler.
- Sezar algoritmasıyla şifrelenmiş metinleri çözer.
- Türkçe karakterleri, boşlukları ve noktalama işaretlerini korur.
- Hatalı anahtar girişlerini kontrol eder.
- Menü sistemi üzerinden kullanıcıya işlem seçme imkânı sunar.



## Nasıl Çalıştırılır?

1. Python bilgisayarınızda kurulu olmalıdır.
2. Proje klasörünü Visual Studio Code ile açın.
3. VS Code terminalini açın.
4. Terminale aşağıdaki komutu yazın:
   python src/main.py
5. Program açıldığında menüden yapmak istediğiniz işlemi seçin.



## Fonksiyonların Açıklaması

Program, farklı görevleri yerine getiren fonksiyonlara ayrılarak modüler bir yapıda hazırlanmıştır.

- **anahtar_al():** Kullanıcıdan şifreleme anahtarını alır. Girilen değerin tam sayı olup olmadığını kontrol eder ve hatalı girişlerde kullanıcıyı uyarır.
- **ascii_goster(metin):** Girilen metindeki karakterlerin ASCII değerlerini ve ikilik (binary) karşılıklarını gösterir.
- **sezar_sifrele(metin, anahtar):** Metindeki İngilizce harfleri verilen anahtar değerine göre kaydırarak şifreler. Boşlukları, noktalama işaretlerini ve Türkçe karakterleri değiştirmez.
- **sezar_sifre_coz(metin, anahtar):** Şifrelenmiş metni, negatif anahtar kullanarak eski hâline dönüştürür.
- **ana_menu():** Programın ana menüsünü yönetir. Kullanıcının seçimine göre ilgili fonksiyonu çalıştırır ve programdan çıkış işlemini gerçekleştirir.

- ## Proje ve Algoritma Açıklaması

### Programın Genel Mimarisi

Program, kullanıcıya bir menü sunarak üç temel işlem gerçekleştirmektedir: ASCII dönüşümü, Sezar şifreleme ve Sezar şifre çözme. Her işlem ayrı fonksiyonlarla yönetilmiştir.

### ASCII Dönüşümünün Çalışma Mantığı

ASCII dönüşümünde Python'un `ord()` fonksiyonu kullanılır. Bu fonksiyon karakterlerin sayısal karşılığını verir. Elde edilen değer `format()` fonksiyonu ile 8 bitlik ikili gösterime dönüştürülür. ASCII standardında bulunmayan karakterler ayrıca belirtilir.

### Sezar Şifreleme Algoritması

Sezar şifrelemede İngilizce alfabedeki harfler, kullanıcının belirlediği anahtar kadar kaydırılır. Harflerin alfabe içindeki konumları hesaplanır ve `% 26` işlemi sayesinde alfabenin sonuna gelindiğinde başa dönülür.

### Şifre Çözme Mantığı

Şifre çözme işleminde aynı algoritma negatif anahtar kullanılarak uygulanır. Böylece şifrelenmiş harfler başlangıçtaki konumlarına döndürülür.

Program, İngilizce alfabedeki büyük ve küçük harfleri işlerken Türkçe karakterleri, boşlukları ve noktalama işaretlerini korur.
