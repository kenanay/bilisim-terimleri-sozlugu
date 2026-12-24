# Bilişim Terimleri Sözlüğü - Kullanım Kılavuzu

## 📚 Genel Bakış

Bilişim Terimleri Sözlüğü, İngilizce bilişim terimlerini Türkçe karşılıkları ile birlikte sunan, çevrimdışı çalışan bir masaüstü uygulamasıdır.

### Temel Özellikler

- 🔍 **Hızlı Arama:** Terim, kısaltma ve tanımlarda ara
- 🗂️ **Kategori Filtreleme:** 30+ kategori desteği
- 🌍 **İki Dilli:** İngilizce ve Türkçe tanımlar
- ➕ **Özelleştirilebilir:** Kendi terimlerinizi ekleyin
- 🌙 **Koyu Mod:** Göz dostu arayüz seçeneği
- 💾 **Taşınabilir:** USB'den çalışır, veriler USB'de saklanır
- 🔗 **Kaynak Bağlantıları:** Akademik ve resmi kaynaklar
- 📤 **CSV Dışa/İçe Aktarma:** Veri taşıma ve yedekleme

## 🎯 Arayüz Kullanımı

### Ana Ekran Bölümleri

```
┌─────────────────────────────────────────────────┐
│ BİLİŞİM TERİMLERİ SÖZLÜĞÜ       🌙 Koyu Mod   │
│ Geliştiren: Kenan AY                            │
├─────────────────────────────────────────────────┤
│ Ara: [________] Kategori: [___] Kayıt: [___]   │
├──────────────────┬──────────────────────────────┤
│  Terim Listesi   │   Detay Görünümü             │
│                  │                              │
│  • Algorithm     │   Algorithm                  │
│  • API           │   Abbreviation: -            │
│  • Array         │   Category: Fundamentals     │
│  • ...           │   English definition: ...    │
│                  │   Türkçe açıklama: ...       │
│                  │   Source: [link]             │
├──────────────────┴──────────────────────────────┤
│ [+Terim ekle] [Düzenle] [Sil] [CSV] [Yedekle]  │
├─────────────────────────────────────────────────┤
│ 328 kayıt gösteriliyor • Veritabanı: ...        │
└─────────────────────────────────────────────────┘
```

### 🔍 Arama ve Filtreleme

#### Arama Kutusu
- **Ne arar:** Terim adı, kısaltma, İngilizce/Türkçe tanım, etiketler
- **Gerçek zamanlı:** Yazdıkça sonuçlar güncellenir
- **Büyük/küçük harf duyarsız:** "api", "API", "Api" aynı sonucu verir

**Örnek Aramalar:**
```
machine learning     → İlgili terimleri bulur
API                  → Kısaltma ve terim araması
veritabanı          → Türkçe tanımlarda arar
algorithm           → Tam eşleşme ve içeren terimler
```

#### Kategori Filtresi
30 kategori arasından seçim yapın:
- **All categories:** Tüm kategorileri göster
- **Fundamentals:** Temel kavramlar
- **Programming:** Programlama dilleri ve kavramları
- **AI & Machine Learning:** Yapay zeka ve makine öğrenmesi
- **Cybersecurity:** Siber güvenlik
- **Cloud & DevOps:** Bulut ve DevOps
- ... ve daha fazlası

#### Kayıt Filtresi
- **All:** Tüm kayıtlar
- **Built-in:** Başlangıç sözlüğü (seed) terimleri
- **My additions:** Sizin eklediğiniz terimler

### 📖 Terim Detayları

Bir terim seçtiğinizde sağ panelde görünür:

- **Term (English):** İngilizce terim adı
- **Abbreviation:** Kısaltma (varsa)
- **Category:** Kategori
- **English definition:** İngilizce tanım
- **Türkçe açıklama:** Türkçe tanım
- **Tags:** Çapraz kategori etiketleri
- **Source:** 🔗 Kaynak bağlantısı (tıklanabilir!)
- **Verification:** Doğrulama durumu
- **Source type:** Kaynak türü
- **Notes:** Ek notlar
- **Other uses:** Diğer kategorilerde kullanımlar (varsa)

### 🔗 Kaynak Bağlantıları

Kaynak URL'leri artık **tıklanabilir**:
- Mavi renkte ve altı çizili görünür
- Üzerine geldiğinizde imleç el şeklini alır
- Tıkladığınızda varsayılan tarayıcıda açılır

## ➕ Terim Ekleme

### Adım Adım

1. **"+ Terim ekle" butonuna tıklayın**

2. **Formu doldurun:**
   - **English term** (zorunlu): İngilizce terim adı
   - **Abbreviation** (isteğe bağlı): Kısaltma (örn: API, HTTP)
   - **Category** (zorunlu): Açılır menüden kategori seçin
   - **English definition** (zorunlu): İngilizce tanım
   - **Türkçe açıklama** (zorunlu): Türkçe tanım
   - **Tags** (isteğe bağlı): Virgülle ayrılmış etiketler
   - **Source URL** (isteğe bağlı): Kaynak bağlantısı (https://...)
   - **Notes** (isteğe bağlı): Ek notlar

3. **"Kaydet" butonuna tıklayın**

### Önemli Kurallar

⚠️ **Mükerrer Kontrol:**
- Aynı terim aynı kategoride **büyük/küçük harf farkı gözetmeksizin** sadece bir kez eklenebilir
- "API" ve "api" aynı kabul edilir
- Farklı kategorilerde aynı terim eklenebilir (farklı anlamlar için)

⚠️ **Kısaltma Çakışması:**
- Aynı kısaltma farklı terimler için kullanılabilir
- Sistem uyarı verir ancak eklemenize izin verir

**Örnek:**
```
✅ İzin Verilen:
   - "API" → Web Development
   - "API" → Networking (farklı kategori)

❌ İzin Verilmeyen:
   - "API" → Web Development
   - "api" → Web Development (aynı kategori, büyük/küçük harf)
```

## ✏️ Terim Düzenleme

1. **Listeden bir terim seçin**
2. **"✎ Kaydı düzenle" butonuna tıklayın**
3. **Değişiklikleri yapın ve kaydedin**

### 🔒 Koruma Mekanizması

- ⚠️ **Başlangıç terimleri (seed) düzenlenemez**
- ✅ Sadece kendi eklediğiniz terimler düzenlenebilir
- 💡 İpucu: Seed terimi değiştirmek isterseniz, aynı terimi farklı tanımla ekleyebilirsiniz

## 🗑️ Terim Silme

1. **Listeden bir terim seçin**
2. **"Sil" butonuna tıklayın**
3. **Onaylayın**

### 🔒 Silme Koruması

- ⚠️ **Başlangıç terimleri (seed) silinemez**
- ✅ Sadece kendi eklediğiniz terimler silinebilir
- 🛡️ Bu, sözlüğün temel içeriğini korur

## 🌙 Koyu Mod

**Etkinleştirme:**
- Sağ üstteki **"🌙 Koyu Mod"** seçeneğini işaretleyin
- Tema anında değişir

**Renkler:**
- **Aydınlık Mod:** Beyaz arka plan, koyu metin
- **Koyu Mod:** Koyu gri arka plan, açık metin
- Bağlantılar ve başlıklar her iki modda da okunabilir

## 📤 CSV Dışa Aktarma

**Kullanım:**
1. **"CSV dışa aktar" butonuna tıklayın**
2. **Konum ve dosya adı seçin**
3. **Kaydet**

**İçerik:**
- Tüm terimler alfabetik sırada
- Tüm alanlar dahil (kategori, tanımlar, kaynaklar, vb.)
- UTF-8 BOM ile kodlanmış (Excel uyumlu)
- Excel, Google Sheets, LibreOffice ile açılabilir

## 📥 CSV İçe Aktarma

**Kullanım:**
1. **"CSV içe aktar" butonuna tıklayın**
2. **CSV dosyasını seçin**
3. **Otomatik olarak içe aktarılır**

**Gereksinimler:**
- CSV formatında olmalı
- UTF-8 kodlamalı önerilir
- Şu sütunlar zorunlu:
  - `term`, `category`, `definition_en`, `definition_tr`
- Kategori geçerli kategorilerden biri olmalı
- Mükerrer kayıtlar atlanır

**Sonuç:**
- Başarılı eklenenler rapor edilir
- Atlanan kayıtlar bildirilir
- İçe aktarılan kayıtlar "imported_unreviewed" olarak işaretlenir

## 💾 Yedekleme

**Veritabanı Yedekleme:**
1. **"Yedekle" butonuna tıklayın**
2. **Konum ve dosya adı seçin**
3. **SQLite veritabanı yedeği oluşturulur**

**Yedek Dosyası:**
- Format: `terms-backup-2026-10-17.sqlite3`
- Tam veritabanı kopyası
- Herhangi bir SQLite görüntüleyici ile açılabilir

**Geri Yükleme:**
```bash
# Uygulamayı kapatın
# Mevcut veritabanını yedekleyin
cp UserData/terms.sqlite3 UserData/terms.sqlite3.old

# Yedeği geri yükleyin
cp terms-backup-2026-10-17.sqlite3 UserData/terms.sqlite3

# Uygulamayı yeniden başlatın
```

## 📂 Veri Klasörü

**"Veri klasörü" butonu:**
- Verilerin nerede saklandığını gösterir
- Varsayılan: `Bilisim_Terimleri_Portable/UserData/`
- `terms.sqlite3` veritabanı dosyası burada

**Taşıma:**
1. Uygulamayı kapatın
2. Tüm `Bilisim_Terimleri_Portable/` klasörünü kopyalayın
3. `UserData/` klasörü de otomatik olarak taşınır

## 🎨 İpuçları ve Püf Noktaları

### Hızlı Arama
```
tek kelime     → Terimde arar
"tam eşleşme"  → Tırnak kullanmayın, normal yazın
kısmi          → Kısmi eşleşmeleri bulur
```

### Verimli Kullanım
- **Kategori + Arama:** Önce kategori seçin, sonra arayın (daha hızlı)
- **Etiketler:** İlgili kategorileri etiketlerde belirtin
- **Kaynaklar:** Güvenilir kaynakların URL'lerini ekleyin
- **Notlar:** Kişisel notlarınızı ekleyin

### Kısaltma Yönetimi
- Yaygın kısaltmaları ekleyin (API, HTTP, SQL)
- Çakışma varsa notlarda belirtin
- "Other uses" bölümü otomatik olarak gösterilir

### Çoklu Anlamlar
- Aynı terim farklı kategorilerde eklenebilir
- Örnek: "Cache" → Databases, Hardware, Web Development
- Her kategori farklı tanım ve kaynak içerebilir

## 🚨 Hata Mesajları

| Mesaj | Anlamı | Çözüm |
|-------|--------|-------|
| "USB/disk yazılamıyor" | Disk yazma korumalı | USB yazma korumasını kaldırın |
| "Eksik bilgi" | Zorunlu alanlar boş | Tüm zorunlu alanları doldurun |
| "Mükerrer terim" | Aynı terim mevcut | Farklı kategori veya terim seçin |
| "Korunan içerik" | Seed terimi değiştirilemez | Sadece user terimlerini düzenleyin |

## 🔐 Veri Güvenliği

- ✅ Tüm veriler yerel olarak saklanır
- ✅ İnternet bağlantısı gerekmez
- ✅ Veritabanı SQLite formatında
- ✅ USB çıkarılmadan önce uygulamayı kapatın
- ✅ Düzenli yedek alın

## 📊 Durum Çubuğu

Alt kısımdaki durum çubuğu şunları gösterir:
```
328 kayıt gösteriliyor • Veritabanı: /path/to/terms.sqlite3 • Tekrara izin verilmez
```

- **Kayıt sayısı:** Filtrelenen sonuç sayısı
- **Veritabanı yolu:** Veri dosyasının konumu
- **Kurallar:** Önemli kısıtlamalar

## 📞 Sık Sorulan Sorular

**S: Başlangıç terimlerini değiştirebilir miyim?**
C: Hayır, ancak aynı terimi farklı tanımla ekleyebilirsiniz.

**S: Verileri başka bilgisayara taşıyabilir miyim?**
C: Evet, tüm klasörü kopyalayın (UserData dahil).

**S: İnternetsiz çalışır mı?**
C: Evet, tamamen çevrimdışı çalışır. Kaynakları açmak için internet gerekir.

**S: Kaç terim ekleyebilirim?**
C: Sınırsız! Veritabanı boyutu disk kapasitesine bağlıdır.

**S: Toplu terim ekleyebilir miyim?**
C: Evet, CSV içe aktarma özelliğini kullanın.

---

**Geliştiren:** Kenan AY  
**Destek:** docs/ klasöründeki diğer belgeler  
**Versiyon:** 1.1
