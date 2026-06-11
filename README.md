# 🏢 Turkcell Kontör Takip Sistemi

Turkcell'in eFatura, eArşiv, eİrsaliye ve eDefter uygulamalarının kontör kullanımını takip eden masaüstü uygulaması.

## 📋 Özellikler

✅ **Firma Yönetimi**
- Firma adı ve Vergi Kimlik Numarası (VKN) kayıt
- Firma ekleme, silme ve yönetimi

✅ **Kontör İzleme**
- 4 farklı uygulamanın kontörünü takip:
  - 📄 eFatura
  - 📦 eArşiv
  - 📨 eİrsaliye
  - 📖 eDefter

✅ **Otomatik Hesaplamalar**
- Aylık kullanım miktarı
- Alım miktarı
- **KALAN MİKTAR** (otomatik hesaplama)

✅ **Uyarı Sistemi**
- Kontör 100'ün altına düştüğünde otomatik uyarı
- Uyarı geçmişi kaydı

✅ **Görselleştirme**
- Kontör kullanımı grafikleri
- Kalan miktar grafiği

✅ **Veri Tabanı**
- SQLite ile verilerin kalıcı kaydı
- Uyarı loglarının tutulması

## 🚀 Kurulum

### Gereksinimler
- Python 3.7 veya üstü
- pip (Python paket yöneticisi)

### Adımlar

1. **Repository'yi klonla:**
```bash
git clone https://github.com/Omar-Kaynarca/turkcell-kontor-takip-sistemi.git
cd turkcell-kontor-takip-sistemi
```

2. **Gerekli kütüphaneleri yükle:**
```bash
pip install -r requirements.txt
```

3. **Uygulamayı çalıştır:**
```bash
python main.py
```

## 🎯 Masaüstüne Kısayol Oluşturma

### 🪟 Windows
Komut satırında (CMD) şu komutu çalıştırın:
```bash
python create_shortcut.py
```

Veya `create_desktop_shortcut_windows.bat` dosyasını çift tıklayın.

### 🐧 Linux / 🍎 macOS
Terminal'de şu komutu çalıştırın:
```bash
python3 create_shortcut.py
```

Veya bash dosyasını çalıştırın:
```bash
chmod +x create_desktop_shortcut_linux.sh
./create_desktop_shortcut_linux.sh
```

## 💻 Kullanım

### 1. Firma Ekleme
- "Firma Adı" alanına firmayı adını girin
- "Vergi Kimlik Numarası (VKN)" alanına 10 haneli VKN girin
- "Firma Ekle" butonuna tıklayın

### 2. Kontör Ekleme
- Soldaki listeden bir firma seçin
- "Uygulama Seçin" açılır menüsünden bir uygulama seçin
- "Aylık Kullanım Miktarı" girin
- "Alım Miktarı" girin
- "Kontör Ekle" butonuna tıklayın

### 3. Kontör Güncelleme
- Sağ taraftaki listeden kontörü seçin
- "Güncelle" butonuna tıklayın
- Yeni değerleri girin
- **Kalan miktar 100'ün altında ise otomatik uyarı alırsınız!**

### 4. Grafik Görüntüleme
- Bir firma seçin
- "Grafik Göster" butonuna tıklayın
- Kontör kullanımı iki farklı grafikte görüntülenir

### 5. Uyarıları Görüntüleme
- Bir kontör seçin
- "Uyarıları Gör" butonuna tıklayın
- Geçmişte kaydedilen tüm uyarıları görün

## 📊 Veri Tabanı Yapısı

Sistem 3 ana tablodan oluşur:

1. **firma_bilgileri** - Firma ve VKN bilgileri
2. **kontor_bilgileri** - Kontör kullanım verileri
3. **uyari_loglari** - Sistem uyarıları

## 🎨 Arayüz

- Kolay kullanılabilir Tkinter arayüzü
- Responsive tasarım
- Renk kodlu uyarılar (yeşil=iyi, kırmızı=düşük)

## 📁 Dosya Yapısı

```
turkcell-kontor-takip-sistemi/
├── main.py                              # Ana uygulama dosyası
├── database.py                          # Veritabanı işlemleri
├── create_shortcut.py                   # Kısayol oluşturma (Python)
├── create_desktop_shortcut_windows.bat  # Kısayol oluşturma (Windows)
├── create_desktop_shortcut_linux.sh     # Kısayol oluşturma (Linux/macOS)
├── requirements.txt                     # Gerekli kütüphaneler
├── README.md                            # Bu dosya
├── .gitignore                           # Git'e dahil edilmeyecek dosyalar
└── kontor_takip.db                      # Veritabanı (ilk çalıştırmada oluşturulur)
```

## 🔧 Teknik Detaylar

- **GUI Framework**: Tkinter
- **Veritabanı**: SQLite3
- **Grafik Kütüphanesi**: Matplotlib
- **Dil**: Python
- **Platform Desteği**: Windows, Linux, macOS

## 📝 Lisans

Bu proje açık kaynak olarak sunulmaktadır.

## 👨‍💻 Geliştirici

Omar Kaynarca

## 📞 Destek

Herhangi bir soru veya sorun için lütfen bir issue açınız.
