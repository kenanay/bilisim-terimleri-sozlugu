# Bilişim Terimleri Sözlüğü - Kurulum Kılavuzu

## 📋 Sistem Gereksinimleri

### Windows
- **İşletim Sistemi:** Windows 10 veya daha yeni
- **Python:** Python 3.8 veya daha yeni (python.org/downloads)
- **Ek Bileşen:** Tkinter (genellikle Python ile birlikte gelir)

### macOS
- **İşletim Sistemi:** macOS 10.14 (Mojave) veya daha yeni
- **Python:** Python 3.8 veya daha yeni (genellikle macOS ile birlikte gelir veya Homebrew ile yüklenebilir)
- **Ek Bileşen:** Tkinter desteği (Python.org'dan indirilen Python ile birlikte gelir)

### Linux
- **İşletim Sistemi:** Ubuntu 18.04+, Debian 10+, Fedora 32+, veya benzeri
- **Python:** Python 3.8 veya daha yeni
- **Ek Bileşen:** python3-tk paketi

## 🚀 Hızlı Başlangıç

### Windows

1. **Python Kurulumu**
   ```cmd
   # Python yüklü mü kontrol edin:
   python --version
   
   # Yoksa python.org/downloads adresinden indirin
   ```

2. **Uygulamayı Başlatma**
   ```cmd
   # Klasöre gidin ve çift tıklayın:
   Start-Windows.cmd
   
   # VEYA komut satırından:
   cd Bilisim_Terimleri_Portable
   python app.py
   ```

### macOS

1. **Python Kurulumu**
   ```bash
   # Python yüklü mü kontrol edin:
   python3 --version
   
   # Homebrew ile Python yükleme (gerekirse):
   brew install python@3
   ```

2. **Uygulamayı Başlatma**
   ```bash
   # Terminal'den:
   cd Bilisim_Terimleri_Portable
   ./Start-Linux-macOS.sh
   
   # VEYA doğrudan:
   python3 app.py
   ```

### Linux (Ubuntu/Debian)

1. **Gerekli Paketleri Yükleme**
   ```bash
   sudo apt update
   sudo apt install python3 python3-tk
   ```

2. **Uygulamayı Başlatma**
   ```bash
   cd Bilisim_Terimleri_Portable
   chmod +x Start-Linux-macOS.sh
   ./Start-Linux-macOS.sh
   
   # VEYA:
   python3 app.py
   ```

### Linux (Fedora/RHEL)

```bash
sudo dnf install python3 python3-tkinter
cd Bilisim_Terimleri_Portable
python3 app.py
```

## 📁 USB/Taşınabilir Kurulum

Uygulama USB bellek veya harici SSD'den çalışacak şekilde tasarlanmıştır:

1. **Tüm klasörü USB'ye kopyalayın**
   ```
   Bilisim_Terimleri_Portable/
   ├── app.py
   ├── data/
   ├── Start-Windows.cmd
   ├── Start-Linux-macOS.sh
   └── ... diğer dosyalar
   ```

2. **Her bilgisayarda Python yüklü olmalıdır** (uygulama portable, ancak Python'a ihtiyaç duyar)

3. **Veriler otomatik olarak USB'de saklanır**
   - Veriler `UserData/` klasöründe tutulur
   - Bu klasör otomatik oluşturulur
   - Uygulama klasörü ile birlikte taşınmalıdır

## 🔄 Otomatik Başlatma Kurulumu

### Windows

1. `autostart-windows.vbs` dosyasını düzenleyin
2. İçindeki yolu uygulamanızın gerçek yolu ile değiştirin:
   ```vbs
   AppPath = "C:\Users\YourName\Desktop\Bilisim_Terimleri_Portable"
   ```
3. Dosyanın kısayolunu oluşturun
4. Windows + R tuşlarına basın, `shell:startup` yazın
5. Kısayolu açılan klasöre taşıyın

### macOS

1. `autostart-macos.plist` dosyasını düzenleyin
2. Python yolunu kontrol edin: `which python3`
3. Uygulama yolunu güncelleyin
4. Terminalde:
   ```bash
   cp autostart-macos.plist ~/Library/LaunchAgents/com.kenanay.bilisimterimleri.plist
   launchctl load ~/Library/LaunchAgents/com.kenanay.bilisimterimleri.plist
   ```

### Linux

1. `autostart-linux.desktop` dosyasını düzenleyin
2. Exec ve Icon yollarını güncelleyin
3. Autostart klasörüne kopyalayın:
   ```bash
   mkdir -p ~/.config/autostart
   cp autostart-linux.desktop ~/.config/autostart/
   ```

## 🏗️ Derlenmiş Sürüm Oluşturma (İsteğe Bağlı)

PyInstaller ile tek çalıştırılabilir dosya oluşturabilirsiniz:

### Windows
```cmd
pip install pyinstaller
cd build
powershell -ExecutionPolicy Bypass -File build_windows.ps1
```

### macOS
```bash
pip3 install pyinstaller
cd build
bash build_macos.sh
```

### Linux
```bash
pip3 install pyinstaller
cd build
bash build_linux.sh
```

Derlenmiş sürüm `dist/` klasöründe oluşturulur.

## 🔧 Sorun Giderme

### Python bulunamıyor
```bash
# Windows:
py --version
python --version

# macOS/Linux:
python3 --version
which python3
```

### Tkinter eksik (Linux)
```bash
# Ubuntu/Debian:
sudo apt install python3-tk

# Fedora:
sudo dnf install python3-tkinter

# Arch Linux:
sudo pacman -S tk
```

### Veritabanı yazılamıyor
- USB bellek yazma korumalı olabilir
- Disk dolu olabilir
- USB mount edilmemiş olabilir (Linux)
- Klasör izinlerini kontrol edin

### macOS'ta "Unidentified Developer" hatası
```bash
# Terminal'den çalıştırarak bypass edin:
python3 app.py
```

### Çift tıklama çalışmıyor (Linux)
```bash
# Çalıştırma izni verin:
chmod +x Start-Linux-macOS.sh
```

## 🌍 Özel Veri Konumu

Verileri farklı bir konumda saklamak isterseniz:

```bash
# Windows (CMD):
set BILISIM_TERIMLERI_DATA_DIR=D:\MyData
Start-Windows.cmd

# macOS/Linux:
export BILISIM_TERIMLERI_DATA_DIR=~/Documents/TermsData
python3 app.py
```

## 📞 Destek

Sorun yaşarsanız:
1. `docs/KULLANIM_KILAVUZU.md` dosyasını inceleyin
2. Python ve Tkinter versiyonlarını kontrol edin
3. Hata mesajlarını kaydedin
4. GitHub issues üzerinden destek alın

## ✅ Kurulum Doğrulama

Kurulum başarılı olduğunda:
- ✅ Uygulama penceresi açılır
- ✅ Terim listesi görünür
- ✅ Arama yapabilirsiniz
- ✅ UserData/ klasörü oluşturulur
- ✅ terms.sqlite3 veritabanı hazırlanır

---
**Geliştiren:** Kenan AY  
**Versiyon:** 1.1  
**Güncelleme:** 2026
