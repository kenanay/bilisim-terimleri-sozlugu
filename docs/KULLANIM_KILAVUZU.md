# Bilişim Terimleri Sözlüğü — Ayrıntılı Kullanım Kılavuzu

**Geliştiren:** Kenan AY  
**Sürüm:** 1.0 — 17 Ekim 2026  
**Platformlar:** Windows x64, Linux x64, macOS ARM64  
**Çalışma modeli:** Çevrimdışı, tek kullanıcı, USB/harici disk odaklı.

## 1. Amaç

Uluslararası bilişim terimlerini **İngilizce özgün yazımıyla** öğrenmek ve teknik bağlamlarında doğru kullanmak; tanımları hem İngilizce hem Türkçe okumak. Örneğin `IP` ağlarda *Internet Protocol* olabilirken güvenlikle ilgili özel bir bağlamda farklı açılımları bulunabilir. Aynı kısaltma farklı anlamlarla ayrı kayıt alabilir. Tanımın hangi kategoriye ait olduğu her zaman belirtilir.

## 2. Paket içeriği

- `app.py`: Masaüstü arayüzü ve veritabanı mantığı.
- `data/seed_terms.json`: İlk kullanımda SQLite içine aktarılan başlangıç sözlüğü.
- `data/initial_catalog.csv`: Başlangıç verilerinin CSV kopyası.
- `Start-Windows.cmd` / `Start-Linux-macOS.sh`: Başlatma yardımcıları.
- `build/`: Platform bazında PyInstaller derleme betikleri.
- `UserData/terms.sqlite3`: **İlk açılışta oluşturulur** ve sizin terimlerinizi kalıcı tutar.
- `docs/`: Bu kılavuz, kaynak politikası ve ileri geliştirme önerileri.

## 3. İlk açılış

1. ZIP dosyasını USB diskte örneğin `IT-Dictionary/` klasörüne çıkarın.
2. USB'nin yazılabilir olduğunu kontrol edin.
3. İlk kez Python kaynak sürümü çalıştırıyorsanız Python 3 ve Tkinter kurun.
4. Windows üzerinde `Start-Windows.cmd`; Linux/macOS üzerinde `./Start-Linux-macOS.sh` çalıştırın.
5. Uygulama açılınca veritabanı otomatik oluşturulur ve 328 kayıt yüklenir.
6. Ekranın en altındaki `Veritabanı` yolunun beklediğiniz USB konumu olduğunu doğrulayın.

**Not:** Arşivde hazır `setup.exe`, `.exe` veya `.app` bulunmaz. `build` betikleriyle hedef işletim sisteminde bağımsız portable uygulama derlenebilir. Derleme esnasında geliştirme araçları, derlenmiş paketten farklı olarak yerel bilgisayarda yer kaplayabilir.

## 4. Arayüzün bölümleri

Üst bölümde arama kutusu, **Kategori** seçimi, **Kayıt** filtresi vardır. Solda İngilizce terim, kısaltma, kategori sütunlarıyla liste görülür. Sağda ayrıntılı iki dilli tanımlar, kaynak, etiketler, doğrulama statüsü ve aynı terimin diğer kategorilerdeki anlamları yer alır. Alt kısımda Ekle, Düzenle, Sil, Kaynağı aç, CSV işlemleri, Yedekle ve Veri klasörü seçenekleri bulunur.

## 5. Terim arama ve filtreleme

Arama kutusuna `GPT`, `Graph`, `Internet Protocol`, `WAL`, `GNN` veya Türkçe açıklamadaki bir kelime girin. Arama hem başlık, kısaltma, iki tanım ve etiketler üzerinden yapılır. Kategori listesinden `AI & Machine Learning`, `Databases`, `Networking`, `Cybersecurity` gibi alanı seçebilirsiniz. Kayıt filtresi `All`, `Built-in` ve `My additions` seçeneklerini sunar.

**Çakışma örneği:** `ANN`, yapay zekâda hem *Artificial Neural Network* hem de vektör aramada *Approximate Nearest Neighbor* anlamında kullanılır. Ayrı kayıtlarla görüntülenir. `MAC`, *Media Access Control* veya *Message Authentication Code* olarak farklı kategorilerde geçebilir.

## 6. Yeni terim ekleme

1. **＋ Terim ekle** düğmesini kullanın.
2. Terimin başlığını yayınlarda kullanıldığı **özgün İngilizce biçimde** yazın (ör. `Gradient Boosting`).
3. Kısaltma varsa girin (`GB` gibi); yoksa boş bırakın.
4. Listeden kategoriyi seçin; veri kümesinde henüz kayıt olmasa bile listedeki yeni kategoriye terim ekleyebilirsiniz.
5. İngilizce ve Türkçe tanımları doldurun (**zorunlu**).
6. Başka alanlarda da geçiyorsa etiket ekleyin (`Statistics,Machine Learning`).
7. Mümkünse doğrudan standart, makale, DOI veya resmî tanım URL'sini girin.
8. **Kaydet** ile kaydı USB'deki `UserData/terms.sqlite3` içine yazın.

## 7. Mükerrerlik ve aynı kısaltmanın farklı anlamları

- Aynı kategoride `HTML`, `html`, `Html` gibi başlıklar tek kayıt kabul edilir ve engellenir.
- Başlık **farklı kategoride** varsa uyarı çıkar; birden fazla anlam olması halinde onayla yeni kayıt eklenebilir.
- Aynı kısaltma, başka terime aitse ayrıca **kısaltma çakışması uyarısı** gösterilir.
- Arama, büyük/küçük harfe duyarlı değildir (SQLite'ın yerleşik `NOCASE` karşılaştırması özellikle İngilizce ASCII karakterlerde güvenilirdir). Türkçe özel harflerin tamamı için Unicode düzeyinde normalizasyon bu sürümde garanti edilmez.
- CSV aktarımında aynı başlık+kategori tekrarları otomatik atlanır. Kısaltmaların farklı anlamları CSV ile içe alınırken ayrıca etkileşimli sorulmaz; liste üzerinden kontrol edilebilir.

## 8. Var olan kayıtları düzenleme / silme

Seçtiğiniz kayıt **kendi eklediğiniz terimse**, `✎ Kaydı düzenle` veya `Sil` düğmesini kullanabilirsiniz. Başlangıç sözlük kayıtları yanlışlıkla silinmemesi için korumalıdır. Düzeltme önerilerinizi yeni bir kategoriye eklemektense kaynak editoryal dosyasında güncellemek ve yeniden paketlemek ileride bir yönetici özelliği olabilir.

## 9. Kaynak ve güven düzeyi

Her kayıt `Source / Kaynak bağlantısı` ve `Verification / Doğrulama` alanlarını gösterir. Başlangıç kayıtlarının statüsü `editorial_seed`'dir. Bu, **resmî kurumlar tarafından satır bazında tek tek onaylanmış tanım** anlamına gelmez. Kullanıcı terimleri `user_added`, içe aktarılanlar `imported_unreviewed` olarak işaretlenir. Kaynağı aç düğmesi tarayıcıyı açar ve internete erişim gerektirebilir; sözlük araması internetsiz çalışır.

## 10. CSV içe / dışa aktarma

`CSV dışa aktar` tüm kayıtları Excel uyumlu UTF-8 BOM ile dışa verir. Kolonlar: `term, abbreviation, category, definition_en, definition_tr, tags, source_url, source_kind, review_status, notes, origin`.

`CSV içe aktar` aynı sütun adlarını bekler; zorunlu: `term`, `category`, `definition_en`, `definition_tr`. Kategori önceden tanımlı listeden olmalıdır. Aynı kategori+terim tekrarlarını atlar. İçe aktarılan kayıtlar kullanıcı girdisi ve henüz doğrulanmamış veri olarak işaretlenir. Büyük dosyaları içe almadan önce yedek alın.

## 11. Kalıcı veri / USB taşıma

Uygulama veritabanı dosyasını **yanındaki `UserData` klasöründe** tutar. `UserData`'yı ve uygulamayı birlikte taşırsanız kullanıcı eklemeleri kaybolmaz. Windows'ta sürücü harfinin D:/E:/F: olarak değişmesi sorun oluşturmaz çünkü yollar uygulama konumundan belirlenir. USB'yi çalışırken çıkarmayın; veritabanı hasar görebilir. USB yazma izni yoksa uygulama hatayla durur, sessizce iç diske geçmez.

Mac `.app` oluşturulduğunda veritabanı `.app` paketinin **dışına**, yanındaki `UserData` dizinine yazılır. Linux exFAT ayarları ve macOS Gatekeeper kısıtları için yerel sistem izinlerini kontrol edin. Daha gelişmiş konum denetimi için `BILISIM_TERIMLERI_DATA_DIR` ortam değişkenini kullanabilirsiniz.

## 12. Yedekleme ve kurtarma

`Yedekle` düğmesi tutarlı SQLite dosyası oluşturur. `terms.sqlite3` dosyasını elle değiştirmeyin. Veritabanını geri yüklemek için uygulamayı kapatın, mevcut `UserData/terms.sqlite3` dosyasını ayrıca saklayın ve yedek kopyayı aynı adla yerine koyun. İlk kurulum verisini sıfırlamak isterseniz, **kendi terimleriniz kaybolacağı için önceden yedek alın**.

## 13. Kurulum olmadan taşınabilir paket derleme

- Windows: PowerShell'de `build/build_windows.ps1`.
- Linux x64: Linux makinesinde `bash build/build_linux.sh`.
- macOS ARM64: Apple Silicon Mac'te ARM64 Python ile `bash build/build_macos.sh`.

Üç platform **ayrı ayrı** derlenir. PyInstaller dağıtımını uygun platformda bir kez oluşturduktan sonra çalıştırılan bilgisayarda ayrıca Python kurulması gerekmez; ancak işletim sistemine özgü güvenlik kısıtlamaları ve sistem kitaplıkları söz konusu olabilir.

## 14. Hata giderme

- **`No module named tkinter` / `TclError`**: Python dağıtımına uygun Tkinter yükleyin; Linux'ta genellikle `python3-tk` paketi gerekir.
- **USB salt okunur**: Dosya sistemini ve dizin yazma iznini kontrol edin.
- **Aynı terim uyarısı**: Diğer kategorilerde aynı terimin başka anlamı olup olmadığına bakın.
- **CSV içe aktarımda atlananlar**: Kategori listesinde olmayan veya eksik zorunlu alanlı satırları kontrol edin.
- **macOS uygulama engellendi**: Gatekeeper kod imzası/karantina politikalarını kontrol edin; bilinmeyen dosyalara gelişigüzel güvenlik istisnası vermeyin.
- **Linux USB'den çalışmıyor**: Dosya sistemi `noexec` ile bağlanmış olabilir; uygulamanın çalıştırılabilir kısmını yerel sistemden açıp USB veri klasörünü seçin.

## 15. Veri kapsamı ve sınırlar

328 iki dilli açıklama, 17 dolu başlangıç kategorisi ve 30 seçimli üst kategori **genişleyebilir bir başlangıç** sunar; bilişim dünyasının tüm terimleri ve tüm akademik kaynakları eksiksiz toplandığı anlamına gelmez. Bazı kısaltmalar marka/protokol adı olarak kullanılır ve tek bir açılımları bulunmayabilir. Her yeni terimin kendi resmî bağlamını, makalesini ve anlam farklarını doğrulamak bilimsel titizlik için şarttır.

## 16. Güvenlik ve gizlilik

İnternete bağlı sunucu veya hesap yoktur. Arama, ekleme ve düzenleme yerel SQLite dosyasında yapılır. `Kaynağı aç` düğmesi harici tarayıcıyı başlatabilir. CSV dışa aktarmaları kullanıcı tarafından seçilen konuma yazılır. Veritabanına hassas kişisel bilgi kaydetmemeyi öneriyoruz.
