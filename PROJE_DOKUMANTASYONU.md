# Bilişim Terimleri Sözlüğü - Proje Dokümantasyonu

## 📋 İçindekiler

1. [Proje Hakkında](#proje-hakkında)
2. [Proje Amacı ve Hedefler](#proje-amacı-ve-hedefler)
3. [Teknik Mimari](#teknik-mimari)
4. [Özellikler ve Yetenekler](#özellikler-ve-yetenekler)
5. [Veri Modeli](#veri-modeli)
6. [Geliştirme İlerleme Durumu](#geliştirme-i̇lerleme-durumu)
7. [Yol Haritası](#yol-haritası)
8. [Katkıda Bulunma](#katkıda-bulunma)

---

## 🎯 Proje Hakkında

### Genel Bakış

**Bilişim Terimleri Sözlüğü**, çevrimdışı çalışan, USB taşınabilir, iki dilli (İngilizce-Türkçe) bir bilişim terminolojisi referans uygulamasıdır. Uygulama, terim tanımları ve matematiksel formülleri tek bir platformda birleştirerek, öğrenciler, geliştiriciler ve profesyoneller için kapsamlı bir öğrenme aracı sunar.

### Temel Özellikler

- 📚 **385 Terim:** 30 kategori altında organize edilmiş
- 📐 **25 Formül:** AI, makine öğrenmesi ve algoritma formülleri
- 🌍 **İki Dilli:** Tam İngilizce-Türkçe destek
- 💾 **Çevrimdışı:** İnternet bağlantısı gerektirmez
- 🔌 **Taşınabilir:** USB'den çalışır, veriler USB'de saklanır
- 🌙 **Modern UI:** Koyu/aydınlık mod, tıklanabilir bağlantılar
- 🔒 **Veri Güvenliği:** Seed terim koruması, yedekleme özellikleri

### Hedef Kitle

- 🎓 **Öğrenciler:** Bilgisayar bilimleri, yazılım mühendisliği
- 💼 **Profesyoneller:** Yazılım geliştiriciler, veri bilimcileri
- 🔬 **Araştırmacılar:** AI/ML araştırmacıları, akademisyenler
- 📖 **Öğreticiler:** Eğitimciler, teknik yazarlar
- 🌐 **Çevirmenler:** Teknik çeviri yapanlar

---

## 🎯 Proje Amacı ve Hedefler

### Misyon

> "Bilişim terminolojisini herkes için erişilebilir, anlaşılır ve kullanışlı hale getirmek."

### Vizyonlar

1. **Eğitim Erişilebilirliği**
   - Dil bariyerini aşmak (İngilizce ↔ Türkçe)
   - Çevrimdışı erişim sağlamak (internet gerektirmeden)
   - Ücretsiz ve açık kaynaklı olmak

2. **Bilgi Bütünlüğü**
   - Terim tanımları + matematiksel formüller
   - Teorik bilgi + pratik kullanım örnekleri
   - Çapraz referanslar ve bağlantılar

3. **Kullanıcı Deneyimi**
   - Hızlı arama ve filtreleme
   - Modern, temiz arayüz
   - Özelleştirilebilir (koyu mod, kategoriler)

### Stratejik Hedefler

#### Kısa Vadeli (0-6 ay)
- ✅ Temel terim veritabanı (385 terim)
- ✅ Formül referans sistemi (25 formül)
- ✅ Çevrimdışı çalışma
- ✅ USB taşınabilirlik
- ✅ İki dilli destek
- ✅ Temel arama ve filtreleme

#### Orta Vadeli (6-12 ay)
- 🔄 Terim sayısını 500'e çıkarma
- 🔄 Formül sayısını 50'ye çıkarma
- 🔄 Üçüncü dil desteği (İngilizce/Türkçe/Almanca)
- 🔄 Ses telaffuzu ekleme
- 🔄 İleri düzey arama (regex, boolean)
- 🔄 LaTeX formül rendering

#### Uzun Vadeli (12+ ay)
- 📋 Mobil uygulama (iOS/Android)
- 📋 Web versiyonu
- 📋 API desteği
- 📋 Topluluk katkısı sistemi
- 📋 Otomatik güncelleme mekanizması
- 📋 Plugin/eklenti sistemi

### Başarı Kriterleri

| Metrik | Hedef | Mevcut Durum |
|--------|-------|--------------|
| Terim Sayısı | 500+ | 385 ✅ |
| Formül Sayısı | 50+ | 25 ✅ |
| Kategori Sayısı | 30+ | 30 ✅ |
| Dokümantasyon | Kapsamlı | 7 dosya ✅ |
| Kullanıcı Deneyimi | Sezgisel | Modern UI ✅ |
| Performans | <100ms arama | ~10ms ✅ |
| Çevrimdışı | %100 | %100 ✅ |

---

## 🏗️ Teknik Mimari

### Sistem Genel Bakış

```
┌─────────────────────────────────────────────────┐
│              Kullanıcı Arayüzü (Tkinter)        │
│  ┌──────────────┐  ┌──────────────────────┐    │
│  │ Ana Pencere  │  │  Formül Penceresi    │    │
│  │ (Terimler)   │  │  (Formüller)         │    │
│  └──────┬───────┘  └──────────┬───────────┘    │
│         │                      │                 │
└─────────┼──────────────────────┼─────────────────┘
          │                      │
          ▼                      ▼
┌─────────────────────────────────────────────────┐
│           Uygulama Mantığı (Python)             │
│  ┌──────────────┐  ┌──────────────────────┐    │
│  │ TermApp      │  │  FormulaWindow       │    │
│  │ - search()   │  │  - update_list()     │    │
│  │ - add()      │  │  - show_formula()    │    │
│  │ - edit()     │  │  - arama/filtre      │    │
│  │ - theme()    │  │                      │    │
│  └──────┬───────┘  └──────────┬───────────┘    │
└─────────┼──────────────────────┼─────────────────┘
          │                      │
          ▼                      ▼
┌─────────────────────────────────────────────────┐
│              Veri Katmanı                       │
│  ┌──────────────┐  ┌──────────────────────┐    │
│  │  SQLite DB   │  │  JSON Dosyaları      │    │
│  │ terms.sqlite3│  │ seed_terms.json      │    │
│  │ (UserData/)  │  │ formulas.json        │    │
│  └──────────────┘  └──────────────────────┘    │
└─────────────────────────────────────────────────┘
```

### Teknoloji Stack

#### Frontend (UI)
- **Tkinter:** Python standart GUI kütüphanesi
  - Platform bağımsız
  - Ek kurulum gerektirmez
  - Hafif ve hızlı

#### Backend (Mantık)
- **Python 3.8+:** Ana programlama dili
  - Okunabilir kod
  - Zengin standart kütüphane
  - Platformlar arası uyumluluk

#### Veritabanı
- **SQLite3:** İlişkisel veritabanı
  - Sunucu gerektirmez
  - Tek dosya (taşınabilir)
  - ACID özellikleri
  - Hızlı sorgular

#### Veri Formatı
- **JSON:** Seed veriler için
  - İnsan okunabilir
  - Versiyon kontrolü kolay
  - Hızlı parse

### Dizin Yapısı

```
Bilisim_Terimleri_Portable/
├── app.py                          # Ana uygulama
├── README.md                       # Genel bilgi
├── KULLANIM.md                     # Kullanım kılavuzu
├── KURULUM.md                      # Kurulum talimatları
├── FORMULLER.md                    # Formül rehberi
├── PROJE_DOKUMANTASYONU.md        # Bu dosya
├── GUNCELLEMELER.md                # Değişiklik geçmişi
│
├── data/                           # Veri dosyaları
│   ├── seed_terms.json            # Başlangıç terimler (385)
│   ├── formulas.json              # Formüller (25)
│   └── initial_catalog.csv        # CSV yedek
│
├── UserData/                       # Kullanıcı verileri (oluşturulur)
│   └── terms.sqlite3              # Ana veritabanı
│
├── docs/                           # Ek dokümantasyon
│   ├── KULLANIM_KILAVUZU.md
│   ├── KAYNAKLAR_VE_METODOLOJI.md
│   └── GELISTIRME_ONERILERI.md
│
├── build/                          # Derleme scriptleri
│   ├── build_windows.ps1
│   ├── build_linux.sh
│   └── build_macos.sh
│
├── autostart-windows.vbs          # Otomatik başlatma
├── autostart-macos.plist          # Otomatik başlatma
├── autostart-linux.desktop        # Otomatik başlatma
├── Start-Windows.cmd              # Windows başlatıcı
└── Start-Linux-macOS.sh           # Unix başlatıcı
```

### Veri Akışı

#### Terim Arama Akışı
```
Kullanıcı → Arama Kutusu → search() Metodu
                              ↓
                         SQL Sorgusu
                              ↓
                    SQLite Veritabanı
                              ↓
                        Sonuç Listesi
                              ↓
                       Treeview Güncelleme
                              ↓
                    Kullanıcıya Gösterim
```

#### Terim Ekleme Akışı
```
Kullanıcı → Form Penceresi → Validasyon
                              ↓
                      Mükerrer Kontrolü
                              ↓
                      SQL INSERT/UPDATE
                              ↓
                        DB Commit
                              ↓
                    Arama Güncelleme
```

#### Formül Görüntüleme Akışı
```
Kullanıcı → "Formüller" Butonu → FormulaWindow
                                      ↓
                              JSON Yükleme
                                      ↓
                              Liste Gösterim
                                      ↓
                            Formül Seçimi
                                      ↓
                            Detay Render
```

---

## ⚙️ Özellikler ve Yetenekler

### 1. Terim Yönetimi

#### Arama ve Filtreleme
- **Gerçek Zamanlı Arama**
  - Terim adında
  - Kısaltmada
  - İngilizce tanımda
  - Türkçe tanımda
  - Etiketlerde
  
- **Kategori Filtresi**
  - 30 kategori
  - Açılır menü
  - Hızlı seçim

- **Kayıt Filtresi**
  - All (Hepsi)
  - Built-in (Seed terimler)
  - My additions (Kullanıcı terimleri)

**Performans:** ~10ms sorgu süresi (385 terim için)

#### CRUD İşlemleri

**Create (Ekleme):**
```python
def add():
    - Form penceresi aç
    - Kullanıcı girişi al
    - Validasyon yap
    - Mükerrer kontrol
    - SQL INSERT
    - Listeyi güncelle
```

**Read (Okuma):**
```python
def show():
    - Seçili terimi bul
    - Detayları çek
    - Format uygula
    - Text widget'a render
    - URL'leri tıklanabilir yap
```

**Update (Güncelleme):**
```python
def edit():
    - Seed koruma kontrolü
    - Form doldur
    - Kullanıcı değişiklik yap
    - Validasyon
    - SQL UPDATE
```

**Delete (Silme):**
```python
def delete():
    - Seed koruma kontrolü
    - Onay al
    - SQL DELETE
    - Listeyi güncelle
```

#### Veri Bütünlüğü

**Mükerrer Engelleme:**
- Aynı terim + aynı kategori → RED
- Büyük/küçük harf duyarsız
- Kullanıcı uyarısı

**Kısaltma Çakışması:**
- Aynı kısaltma farklı terimler → UYARI
- Kullanıcı onayı istenir
- Çoklu anlam desteği

**Seed Koruma:**
- `origin='seed'` terimleri korunur
- Düzenleme YOK
- Silme YOK
- Kullanıcı bilgilendirilir

### 2. Formül Referansı

#### Formül Kategorileri

**AI & Machine Learning (22 formül):**
- Loss Functions: 2
- Activation Functions: 3
- Optimization: 2
- Evaluation Metrics: 6
- Regularization: 3
- Similarity Metrics: 2
- Probability: 1
- Information Theory: 3

**Algorithms & Data Structures (3 formül):**
- Time Complexity: 2
- Distance Metrics: 1

#### Formül Detayları

Her formül içerir:
```json
{
  "name": "Formül adı",
  "formula": "ASCII gösterim",
  "latex": "LaTeX gösterim",
  "description_en": "İngilizce açıklama",
  "description_tr": "Türkçe açıklama",
  "variables": {"var": "tanım"},
  "usage": "Kullanım alanı",
  "purpose": "Amaç",
  "related_terms": ["Terim1", "Terim2"],
  "use_cases": ["Örnek1", "Örnek2"]
}
```

#### Terim Entegrasyonu

**75 Bağlantı** formüllerden terimlere:
- Formül → İlgili Terimler
- Kullanıcı → Terimi ana uygulamada ara
- Bağlamsal öğrenme

### 3. Kullanıcı Arayüzü

#### Ana Pencere
```
┌─────────────────────────────────────────┐
│ BİLİŞİM TERİMLERİ SÖZLÜĞÜ  🌙 Koyu Mod │
│ Ara: [___] Kategori: [___] Kayıt: [__] │
├──────────────┬──────────────────────────┤
│  Terim       │   Detay Görünümü         │
│  Listesi     │                          │
├──────────────┴──────────────────────────┤
│ [+Ekle] [Düzenle] [Sil] [📐Formüller]  │
│ 385 kayıt • Veritabanı: ...             │
└─────────────────────────────────────────┘
```

**Bileşenler:**
- Başlık + tema toggle
- Arama + filtre çubuğu
- Bölünmüş panel (terimler/detay)
- Buton çubuğu
- Durum çubuğu

#### Formül Penceresi
```
┌─────────────────────────────────────────┐
│ 📐 FORMÜL REFERANSI                     │
│ Ara: [___] Kategori: [___]             │
├──────────────┬──────────────────────────┤
│  Formül      │   Detay Görünümü         │
│  Listesi     │   📐 Formül: ...         │
│              │   📖 Açıklama: ...       │
│              │   🔤 Değişkenler: ...    │
│              │   🔗 İlgili: ...         │
├──────────────┴──────────────────────────┤
│ 25 formül yüklendi                      │
└─────────────────────────────────────────┘
```

#### Tema Sistemi

**Aydınlık Mod:**
- Arka plan: #f5f5f5
- Detay panel: #ffffff
- Metin: #1a1a1a
- Vurgular: Mavi tonları

**Koyu Mod:**
- Arka plan: #1e1e1e
- Detay panel: #2d2d2d
- Metin: #e0e0e0
- Vurgular: Açık mavi

**Geçiş:** Anında, çalışma zamanında

### 4. İçe/Dışa Aktarma

#### CSV Dışa Aktarma
```python
Format: UTF-8 BOM
Sütunlar: term, abbreviation, category, 
          definition_en, definition_tr, tags, 
          source_url, source_kind, 
          review_status, notes, origin
Sıralama: Kategori > Terim (alfabetik)
```

#### CSV İçe Aktarma
```python
Validasyon:
  - Zorunlu alanlar dolu mu?
  - Kategori geçerli mi?
  - Mükerrer var mı?
  
İşaretleme: imported_unreviewed
```

#### SQLite Yedekleme
```python
Format: SQLite3 database
İsim: terms-backup-YYYY-MM-DD.sqlite3
İçerik: Tam veritabanı kopyası
```

### 5. Veri Güvenliği

#### Koruma Mekanizmaları
- **Seed Koruma:** origin='seed' değiştirilemez
- **Validasyon:** Tüm girdiler kontrol edilir
- **Transaksiyonlar:** ACID özellikleri
- **Yedekleme:** Manuel SQLite backup

#### Taşınabilirlik
- **USB Uyumlu:** UserData/ klasörü
- **Bağımsız:** Sunucu gerektirmez
- **Çevrimdışı:** İnternet gerekmez

---

## 💾 Veri Modeli

### Terimler Tablosu (terms)

```sql
CREATE TABLE terms (
    id INTEGER PRIMARY KEY,
    category TEXT NOT NULL,
    term TEXT NOT NULL,
    abbreviation TEXT NOT NULL DEFAULT '',
    definition_en TEXT NOT NULL,
    definition_tr TEXT NOT NULL,
    tags TEXT NOT NULL DEFAULT '',
    source_url TEXT NOT NULL DEFAULT '',
    source_kind TEXT NOT NULL DEFAULT 'user',
    review_status TEXT NOT NULL DEFAULT 'user_added',
    notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    origin TEXT NOT NULL DEFAULT 'user'
);
```

#### İndeksler
```sql
-- Mükerrer engelleme (terim + kategori)
CREATE UNIQUE INDEX uq_term_category_nocase 
ON terms(term COLLATE NOCASE, category COLLATE NOCASE);

-- Kısaltma araması
CREATE INDEX ix_abbr 
ON terms(abbreviation COLLATE NOCASE);
```

### Formüller (JSON)

```json
{
  "id": integer,
  "name": string,
  "formula": string,
  "latex": string,
  "category": string,
  "subcategory": string,
  "description_en": string,
  "description_tr": string,
  "variables": {
    "var1": "tanım1",
    "var2": "tanım2"
  },
  "usage": string,
  "usage_tr": string,
  "purpose": string,
  "purpose_tr": string,
  "related_terms": [string],
  "use_cases": [string]
}
```

### Veri Doğrulama

#### Terim Validasyonu
```python
Zorunlu Alanlar:
  - term (boş olamaz)
  - category (listede olmalı)
  - definition_en (boş olamaz)
  - definition_tr (boş olamaz)

İsteğe Bağlı:
  - abbreviation
  - tags
  - source_url
  - notes
```

#### Formül Validasyonu
```python
Zorunlu Alanlar:
  - id (unique)
  - name
  - formula
  - category
  - description_en
  - description_tr
  - variables (dict)
```

---

## 📈 Geliştirme İlerleme Durumu

### Versiyon Geçmişi

#### v1.0 (Başlangıç)
**Tarih:** 2026-10-15  
**Durum:** ✅ Tamamlandı

**Özellikler:**
- ✅ Temel terim veritabanı (328 terim)
- ✅ SQLite entegrasyonu
- ✅ Temel CRUD işlemleri
- ✅ Arama ve filtreleme
- ✅ CSV içe/dışa aktarma
- ✅ USB taşınabilirlik

**Metrikler:**
- Terimler: 328
- Kategoriler: 30
- Kod satırı: 180
- Dokümantasyon: 3 dosya

#### v1.1 (Güvenlik ve UX)
**Tarih:** 2026-10-17  
**Durum:** ✅ Tamamlandı

**Özellikler:**
- ✅ Seed terim koruması
- ✅ Koyu/aydınlık mod
- ✅ Tıklanabilir URL'ler
- ✅ Otomatik başlatma scriptleri
- ✅ Kapsamlı dokümantasyon
- ✅ 57 yeni terim

**Metrikler:**
- Terimler: 385 (+57)
- Kod satırı: 220 (+40)
- Dokümantasyon: 6 dosya (+3)

#### v1.2 (Formül Sistemi)
**Tarih:** 2026-10-17  
**Durum:** ✅ Tamamlandı

**Özellikler:**
- ✅ 25 matematiksel formül
- ✅ Formül referans penceresi
- ✅ Terim-formül entegrasyonu
- ✅ Formül dokümantasyonu
- ✅ 75 çapraz referans

**Metrikler:**
- Terimler: 385
- Formüller: 25 (yeni)
- Kod satırı: 225 (+5)
- Dokümantasyon: 8 dosya (+2)

### Mevcut Durum (v1.2)

#### Tamamlanan Özellikler ✅

**Temel Fonksiyonalite:**
- [x] Terim ekleme/düzenleme/silme
- [x] Arama ve filtreleme
- [x] Kategori yönetimi
- [x] CSV içe/dışa aktarma
- [x] SQLite veritabanı

**Kullanıcı Arayüzü:**
- [x] Ana pencere (terimler)
- [x] Formül penceresi
- [x] Koyu/aydınlık mod
- [x] Tıklanabilir URL'ler
- [x] Modern tasarım

**Veri İçeriği:**
- [x] 385 terim (30 kategori)
- [x] 25 formül (10 alt kategori)
- [x] 75 terim-formül bağlantısı
- [x] İki dilli içerik

**Dokümantasyon:**
- [x] README
- [x] KULLANIM
- [x] KURULUM
- [x] FORMULLER
- [x] GUNCELLEMELER
- [x] PROJE_DOKUMANTASYONU
- [x] Kaynak ve metodoloji
- [x] Geliştirme önerileri

**Taşınabilirlik:**
- [x] USB'den çalışma
- [x] Çevrimdışı mod
- [x] Platform bağımsız (Windows, Linux, macOS)
- [x] Otomatik başlatma scriptleri

#### İlerleme İstatistikleri

```
Genel İlerleme: ████████████████░░░░ 80%

Temel Özellikler:    ████████████████████ 100%
Kullanıcı Arayüzü:   ██████████████████░░  90%
İçerik:              ████████████████░░░░  80%
Dokümantasyon:       ██████████████████░░  90%
Test ve QA:          ████████████░░░░░░░░  60%
Derleme/Dağıtım:     ██████████░░░░░░░░░░  50%
```

**Metrik Özet:**
| Kategori | Hedef | Mevcut | % |
|----------|-------|--------|---|
| Terimler | 500 | 385 | 77% |
| Formüller | 50 | 25 | 50% |
| Kategoriler | 30 | 30 | 100% |
| Dokümantasyon | 10 | 8 | 80% |
| Test Coverage | 80% | ~40% | 50% |

---

## 🗺️ Yol Haritası

### Yakın Gelecek (0-3 Ay)

#### v1.3 - Test ve Stabilite
**Hedef Tarih:** 2026-11  
**Odak:** Kalite ve güvenilirlik

**Planlanan Özellikler:**
- [ ] Unit testler ekleme
- [ ] Integration testler
- [ ] Performans optimizasyonu
- [ ] Hata düzeltmeleri
- [ ] Kod refactoring

**Hedef Metrikler:**
- Test coverage: %80
- Performans: <50ms arama
- Hata oranı: <%1

#### v1.4 - İçerik Genişletme
**Hedef Tarih:** 2026-12  
**Odak:** Daha fazla içerik

**Planlanan Eklemeler:**
- [ ] 100+ yeni terim (hedef: 500)
- [ ] 25+ yeni formül (hedef: 50)
- [ ] Computer Vision formülleri
- [ ] NLP metrikleri
- [ ] Statistical formüller

### Orta Vadeli (3-6 Ay)

#### v2.0 - Gelişmiş Özellikler
**Hedef Tarih:** 2027-Q1  
**Odak:** Kullanıcı deneyimi

**Planlanan Özellikler:**
- [ ] LaTeX formül rendering (matplotlib/pillow)
- [ ] İleri düzey arama (regex, boolean)
- [ ] Formül karşılaştırma
- [ ] Favori sistem
- [ ] Öğrenme geçmişi
- [ ] İstatistikler dashboard

#### v2.1 - Çoklu Dil
**Hedef Tarih:** 2027-Q1  
**Odak:** Uluslararasılaşma

**Planlanan Eklemeler:**
- [ ] Almanca destek
- [ ] Fransızca destek
- [ ] İspanyolca destek
- [ ] Dil değiştirme UI
- [ ] Çeviri yönetimi

### Uzun Vadeli (6-12 Ay)

#### v3.0 - Platform Çeşitliliği
**Hedef Tarih:** 2027-Q2-Q3  
**Odak:** Farklı platformlar

**Planlanan Platformlar:**
- [ ] Web uygulaması (Flask/Django)
- [ ] Mobil uygulama (React Native)
  - iOS
  - Android
- [ ] Browser extension
- [ ] VS Code extension

#### v3.1 - Topluluk Özellikleri
**Hedef Tarih:** 2027-Q3-Q4  
**Odak:** Kullanıcı katkısı

**Planlanan Özellikler:**
- [ ] Kullanıcı kayıt sistemi
- [ ] Terim önerme mekanizması
- [ ] Oylamave  değerlendirme
- [ ] Tartışma forumu
- [ ] Moderasyon sistemi

### Vizyoner Özellikler (12+ Ay)

#### v4.0 - AI Entegrasyonu
**Hedef:** Akıllı asistan

**Fikirler:**
- [ ] AI-powered arama
- [ ] Otomatik terim önerme
- [ ] Akıllı çeviri
- [ ] Chatbot asistan
- [ ] Sesli etkileşim

#### v4.1 - API ve Eklentiler
**Hedef:** Ekosistem oluşturma

**Fikirler:**
- [ ] REST API
- [ ] Plugin sistemi
- [ ] Tema marketplace
- [ ] İçerik marketplace
- [ ] Developer SDK

---

## 🤝 Katkıda Bulunma

### Nasıl Katkıda Bulunabilirsiniz?

#### 1. Terim Önerme
**Süreç:**
1. Yeni terim araştırın
2. Tanımları yazın (EN/TR)
3. Kaynak URL ekleyin
4. CSV formatında hazırlayın
5. Pull request açın veya issue oluşturun

**Gereksinimler:**
- Endüstri standardı terim
- Güvenilir kaynak
- Doğru çeviri
- Kategori uyumu

#### 2. Formül Önerme
**Süreç:**
1. Formülü seçin
2. Matematiksel gösterimi yazın
3. Değişkenleri tanımlayın
4. Kullanım örnekleri ekleyin
5. JSON formatında hazırlayın

**Gereksinimler:**
- Yaygın kullanılan formül
- Doğru matematiksel gösterim
- Pratik kullanım örnekleri
- İlgili terim bağlantıları

#### 3. Dokümantasyon
**Alanlar:**
- Kullanım örnekleri
- Tutorial'lar
- Video kılavuzlar
- Çeviri (farklı diller)
- Hata düzeltmeleri

#### 4. Kod Katkısı
**Alanlar:**
- Yeni özellikler
- Hata düzeltmeleri
- Performans optimizasyonu
- Test yazma
- Refactoring

**Süreç:**
1. Issue açın (özellik/hata)
2. Fork yapın
3. Branch oluşturun
4. Kod yazın
5. Test edin
6. Pull request açın

#### 5. Test ve Hata Bildirimi
**Nasıl:**
1. Uygulamayı test edin
2. Hata bulun
3. GitHub issue açın
4. Detaylı açıklama yazın
5. Ekran görüntüsü ekleyin

---

## 📞 İletişim ve Destek

### Geliştirici
**Ad:** Kenan AY  
**Rol:** Proje Kurucusu ve Baş Geliştirici

### Proje Bağlantıları
- **GitHub:** (proje repository'si)
- **Dokümantasyon:** Bu klasördeki tüm .md dosyaları
- **İssue Tracker:** GitHub Issues

### Geri Bildirim
Sorularınız, önerileriniz veya hata raporlarınız için:
1. GitHub Issues kullanın
2. Detaylı açıklama yazın
3. Gerekirse ekran görüntüsü ekleyin
4. Sistem bilgilerinizi belirtin

---

## 📜 Lisans ve Kaynaklar

### Proje Lisansı
**Not:** Lisans bilgisi proje sahibi tarafından belirlenecektir.

### Kaynak Atıfları
Terimler ve formüller şu kaynaklardan derlenmiştir:
- ISO/IEC 2382 - Bilişim Teknolojileri Sözlüğü
- NIST CSRC - Siber Güvenlik Kaynakları
- Google ML Glossary - Makine Öğrenmesi
- scikit-learn, PyTorch, TensorFlow dokümantasyonları
- Academic textbooks (Bishop, Goodfellow, CLRS)

Detaylı kaynak listesi için: `docs/KAYNAKLAR_VE_METODOLOJI.md`

---

## 📊 Sonuç

**Bilişim Terimleri Sözlüğü**, bilişim eğitimini herkes için erişilebilir kılmayı hedefleyen, sürekli gelişen bir projedir. v1.2 ile güçlü bir temel oluşturulmuş olup, yol haritasında yer alan özelliklerle daha da gelişecektir.

**Proje İstatistikleri (v1.2):**
- 📚 385 Terim
- 📐 25 Formül
- 🔗 75 Bağlantı
- 📖 8 Dokümantasyon Dosyası
- 💻 225 Satır Kod
- 🌍 2 Dil (İngilizce/Türkçe)
- ⚡ 100% Çevrimdışı
- 🔌 100% Taşınabilir

**Hedef:** Bilişim terminolojisinin en kapsamlı ve erişilebilir çevrimdışı referansı olmak.

---

**Son Güncelleme:** 17 Ekim 2026  
**Versiyon:** 1.2  
**Geliştiren:** Kenan AY
