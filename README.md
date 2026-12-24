# Bilişim Terimleri Sözlüğü (Portable) — v1.2

**Geliştiren: Kenan AY**  
**Hedef:** Windows x64, Linux x64, macOS ARM64 — çevrimdışı ve USB/harici SSD üzerinden çalışma.

## ✨ En Yeni Özellikler (v1.2)

- 📐 **Formül Referansı:** AI, makine öğrenmesi ve algoritma formülleri (25 formül)
  - Loss Functions, Activation Functions, Optimization
  - Evaluation Metrics, Regularization
  - Distance Metrics, Time Complexity
  - Her formül için detaylı açıklamalar ve değişken tanımları
  - Terimlerle entegre bağlantılar

## Önceki Özellikler (v1.1)

- 🔒 **Seed Terim Koruması:** Başlangıç terimleri artık düzenlenemez ve silinemez (veri bütünlüğü)
- 🌙 **Koyu Mod:** Göz dostu karanlık tema desteği
- 🔗 **Tıklanabilir URL'ler:** Kaynak bağlantıları artık doğrudan tıklanabilir
- 🚀 **Otomatik Başlatma:** Tüm sistemler için başlangıç scripti desteği
- 📚 **Kapsamlı Dokümantasyon:** Detaylı KULLANIM.md ve KURULUM.md rehberleri
- ➕ **57 Yeni Terim:** Docker, Kubernetes, React, Git, Python ve daha fazlası

## Gerçek teslim kapsamı

- Tkinter grafik arayüzü ve SQLite veritabanı kullanan çalıştırılabilir **Python kaynak uygulaması**.
- **796 editoryal başlangıç anlam kaydı**, **38 dolu kategori** (Ağ & RFC, Siber Güvenlik, AI & ML, 3D & Grafik, HPC, Bilimsel Hesaplama, Sinyal İşleme, Derleyiciler, GIS, Sağlık Bilişimi, Biçimsel Yöntemler, Nöromorfik Hesaplama, Bilişim Hukuku vb.).
- **25 matematiksel formül** AI, makine öğrenmesi ve algoritmalarda kullanılan formüller.
- İngilizce başlık, İngilizce açıklama, Türkçe açıklama, kısaltma, kategori, etiket, kaynak bağlantısı, kontrol durumu.
- Arama, kategori filtresi, kullanıcı terimi ekleme/düzenleme/silme, kategori bazında büyük-küçük harf duyarsız mükerrer engeli, kısaltma çakışması uyarısı.
- CSV içe/dışa aktarma; SQLite yedekleme; USB dizinine kalıcı kayıt.
- **Önceden derlenmiş exe/app içermez.** Her hedef işletim sisteminde PyInstaller ile portable paket üretmek için betikler vardır. Hazır binary olmadan Python 3 + Tkinter gerekir.

## 🚀 Hızlı Başlangıç

**Windows:** `Start-Windows.cmd` veya `py -3 app.py`  
**Linux:** `./Start-Linux-macOS.sh` veya `python3 app.py` (`python3-tk` gerekebilir)  
**macOS:** `./Start-Linux-macOS.sh` veya `python3 app.py` (Python dağıtımında Tk desteği bulunmalı).

**Detaylı kurulum:** `KURULUM.md` dosyasını inceleyin  
**Kullanım kılavuzu:** `KULLANIM.md` dosyasını inceleyin  
**Formül rehberi:** `FORMULLER.md` dosyasını inceleyin  
**Proje dokümantasyonu:** `PROJE_DOKUMANTASYONU.md` dosyasını inceleyin

## 📚 Tam Dokümantasyon Listesi

- **README.md** - Genel bakış ve hızlı başlangıç
- **KULLANIM.md** - Detaylı kullanım kılavuzu
- **KURULUM.md** - Sistem bazlı kurulum talimatları
- **FORMULLER.md** - AI ve algoritma formül rehberi
- **PROJE_DOKUMANTASYONU.md** - Teknik mimari, amaç ve yol haritası
- **GUNCELLEMELER.md** - Sürüm geçmişi ve değişiklikler
- **docs/KAYNAKLAR_VE_METODOLOJI.md** - Kaynak referansları
- **docs/GELISTIRME_ONERILERI.md** - Geliştirici rehberi

## USB üzerinde veriler

`UserData/terms.sqlite3` uygulama dosyalarının yanında oluşturulur (macOS `.app` için `dist/` klasörünün yanında). USB'yi taşırken `UserData` klasörünü birlikte taşıyın. Disk yazılamıyorsa uygulama verileri başka bir dahili diske otomatik yönlendirmez. Depolama konumu isteğe bağlı olarak `BILISIM_TERIMLERI_DATA_DIR` ortam değişkeniyle belirlenebilir.

## Derleme

- **Windows:** PowerShell → `./build/build_windows.ps1`
- **Linux:** `bash build/build_linux.sh`
- **macOS ARM64:** `bash build/build_macos.sh` (ARM64 Python ile derleyin)

Bu betikler derleme yapılan platform için çıktı üretir. **Platformlar arası çapraz derleme yapmaz.** PyInstaller kurulumu/derleme çevrimiçi paket erişimi gerektirebilir; derlenen uygulama çevrimdışı kullanılabilir. Windows SmartScreen, macOS Gatekeeper ve Linux çalışma kütüphaneleriyle ilgili ek izinler gerekebilir. ExFAT disk üzerinde Linux çalıştırma izinleri ve `noexec` bağlama seçenekleri sorun yaratabilir; uygulamayı yerel diskte çalıştırıp `BILISIM_TERIMLERI_DATA_DIR` ile USB'ye veri yazmak alternatifidir.

## Kaynak ve doğrulama ilkesi

Başlangıç metinleri **bu proje için yazılmış kısa editoryal tanımlardır**; resmî ve akademik kaynakların birebir alıntısı değildir. Her kayıt kaynak kategorisi için güvenilir bir başvuru adresi sunar ancak bütün terimlerin tek tek kaynakla karşılaştırıldığı iddia edilmez. `review_status=editorial_seed`; kullanıcı kaydı `user_added`; CSV içeriği `imported_unreviewed` olarak işaretlenir.

Kategori referansları: ISO/IEC 2382, IETF/RFC Editor, NIST CSRC, Google ML Glossary, Microsoft .NET Glossary, MDN, Python Glossary, PostgreSQL Glossary, NIST DADS. ISO metinlerinin lisanslı içeriği uygulamaya kopyalanmamıştır.

**Detaylar:** `KULLANIM.md`, `KURULUM.md`, `docs/KULLANIM_KILAVUZU.md`, `docs/KAYNAKLAR_VE_METODOLOJI.md`, `docs/GELISTIRME_ONERILERI.md`.

## 🔐 Veri Güvenliği ve Koruma

- **Seed Terimler:** Başlangıç sözlüğü (796 terim) düzenlenemez ve silinemez
- **Kullanıcı Terimleri:** Kendi eklediğiniz terimler serbestçe düzenlenebilir ve çöp kutusu destekli emniyetli silme ile geri alınabilir
- **Veri Bütünlüğü:** Mükerrer terim koruması (kategori başına, büyük/küçük harf duyarsız)
- **Otomatik Yedekleme:** SQLite yedekleme özelliği ile veri güvenliği

## 🎨 Arayüz Özellikleri

- 🔍 **Hızlı Arama:** Terim, kısaltma, tanım ve etiketlerde gerçek zamanlı arama
- 🗂️ **Kategori Filtresi:** 30+ kategori arasında filtreleme
- 📐 **Formül Referansı:** AI ve programlama formülleri ayrı pencerede
- 🌙 **Koyu/Aydınlık Mod:** Göz sağlığı için tema seçeneği
- 🔗 **Kaynak Bağlantıları:** Tıklanabilir URL'lerle akademik kaynaklara erişim
- 📊 **Çoklu Anlam Desteği:** Aynı terim farklı kategorilerde kullanılabilir
- 💾 **CSV İçe/Dışa Aktarma:** Toplu veri yönetimi

## 🔄 Otomatik Başlatma

Sisteminiz için otomatik başlatma dosyaları dahil:
- **Windows:** `autostart-windows.vbs`
- **macOS:** `autostart-macos.plist`
- **Linux:** `autostart-linux.desktop`

Kurulum talimatları dosyaların içinde mevcuttur.
