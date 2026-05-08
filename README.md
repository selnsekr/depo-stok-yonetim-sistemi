## 📦 STOK & SİPARİŞ YÖNETİM SİSTEMİ

Bu proje, kullanıcıların ürünleri yönetmesini ve sipariş oluşturmasını sağlayan masaüstü bir uygulamadır.
----
## 🛠️ Kurulum ve Çalıştırma

1️⃣ Gerekli ortamı hazırlayın
Python sisteminizde kurulu olmalıdır.

2️⃣ Gerekli kütüphaneyi yükleyin
pip install PyQt5

3️⃣ Projeyi çalıştırın
python depo_gui.py
----

 ## 🚀 Özellikler
- Ürün ekleme
- Ürün silme
- Stok güncelleme
- Sipariş oluşturma
- Sipariş listesi görüntüleme
- Stok durumuna göre uyarı sistemi
- Stok durumuna göre uyarı sistemi
- Stok durumuna göre otomatik ikon gösterimi (✔️ / ⚠️)
- 30 üzeri stok: normal durum
- 30 ve altı stok: düşük stok uyarısı
- Sayısal alanlara (stok, fiyat) sadece sayı girilebilir

----
## 🧱 Sistem Yapısı (Sınıflar)

## 🛒 Urun Sınıfı
- Ürün bilgilerini tutar
Özellikler:
- urun_id
- ad
- stok
- fiyat

Metotlar:
- stok_arttir()
- stok_azalt()

----

## 📦 Siparis Sınıfı
- Sipariş işlemlerini yönetir

Özellikler:
- siparis_id
- urun
- adet

Metotlar:
- siparis_olustur

----

## 🖥️ StokApp (Ana Panel)
-Tüm işlemlerin yapıldığı ana ekrandır

Metotlar:
- veri_yukle
- tablo_guncelle
- urun_ekle
- urun_sil
- stok_guncelle
- siparis_ver
- siparis_panel_ac

## 📋 SiparisPanel
- Sipariş listesini gösterir

Metotlar:
- guncelle

----

## ⚙️ Sistem Özellikleri
JSON tabanlı veri saklama
Dinamik tablo güncelleme
Stok kontrol mekanizması
Kullanıcı hatalarına karşı uyarı sistemi
🖥️ Uygulama Arayüzleri

-----

## 📸 EKRAN GÖRÜNTÜLERİ

## 📊 Stok Paneli
![Stok Paneli](./ekran_goruntuleri/giriş1.png)
-  Ürün listesi, stok uyarıları ve işlem butonları burada yer alır.

![Ürün Ekle hata](./ekran_goruntuleri/giriş2.png)
- Aynı ürün ID'si ile kayıt yapılmasını engelleyen güvenlik sistemidir; mükerrer girişte hata mesajı verir.

![Ürün Ekle ](./ekran_goruntuleri/giriş3.png)
- Aynı isimde ürün eklenmesini önleyen denetim mekanizmasıdır; veri karışıklığını engellemek için kullanıcıyı uyarır.

![Ürün Sil](./ekran_goruntuleri/ürünsilme1.png)
- Silme onay mekanizmasıdır; ürünlerin yanlışlıkla silinmesini önlemek için kullanıcıdan onay ister.


![Stok Güncelle](./ekran_goruntuleri/urunguncelle1.png)
- Güncelleme kontrolüdür; geçerli stok veya fiyat girilmediğinde sistemi korur ve hata verir.



## 📊 Sipariş Listesi

![Sipariş Oluşturma](./ekran_goruntuleri/sipariş1.png)
- Sipariş miktarı kısmına "0" yazıldığında sistem işlemi reddeder ve uyarı verir.

![Sipariş Oluşturma](./ekran_goruntuleri/sipariş2.png)
- Mevcut stoktan daha fazla ürün sipariş edilmek istendiğinde "Yetersiz stok!" uyarısı çıkar.


![Sipariş Oluşturma](./ekran_goruntuleri/sipariş3.png)
- Başarılı bir siparişte miktar otomatik olarak stoktan düşülür ve onay mesajı görünür.


![Sipariş silme](./ekran_goruntuleri/siparişsilme1.png)
- Ayrı bir panelde geçmiş siparişler ID, ürün adı ve adet bazında listelenir.


![Sipariş silme](./ekran_goruntuleri/siparişsilme2.png)
- Sipariş silindiğinmek istendiğinde onay mesajı gelir.

![Sipariş silme](./ekran_goruntuleri/siparişsilme3.png)
- Sipariş silindiğinde, satılan adet otomatik olarak ürünün stoğuna geri eklenir ve sistem güncellenir.
----
## 🔍 Test Senaryosu
- Yeni ürün ekleyin
- Ürün seçmeden silmeye çalışın (uyarı verir)
- Stok güncelleyin
- Sipariş verin
- Yetersiz stok ile sipariş vermeyi deneyin (engellenir)
- Sipariş listesini kontrol edin
----

## 🧩 Teknik Detaylar
- Arayüz PyQt5 ile geliştirilmiştir
- Veri saklama JSON dosyaları ile yapılır
- OOP (Nesne Yönelimli Programlama) kullanılmıştır
- Arayüz ve sistem mantığı ayrı dosyalardadır
-----

## 📌 Genel Değerlendirme
Bu proje ile:
- GUI geliştirme öğrenilmiştir
- OOP mantığı uygulanmıştır
- Veri yönetimi gerçekleştirilmiştir
- Gerçek hayata yakın bir stok sistemi modellenmiştir
