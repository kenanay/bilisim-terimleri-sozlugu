# İleri geliştirme önerileri (mevcut v1.0 kapsamında değildir)

**Geliştiren: Kenan AY**

1. **Akademik doğrulama iş akışı:** Her terim için çoklu atıf, DOI, erişim tarihi, uzman inceleme durumu, terim bazında sürüm geçmişi.
2. **Çok anlamlı sözcük modeli:** Başlık yerine `concept_id / sense_id` ve kategori-bağlam ilişkisi; aynı kavramın farklı alt dallardaki kullanımlarının yönetimi.
3. **Türkçe/Unicode mükerrer kontrolü:** `casefold + Unicode NFKC`, eşanlam, yazım varyantı ve özel ad koruma kuralları.
4. **Terim ilişki grafiği:** `is-a`, `part-of`, `related-to`, `broader/narrower` ilişkileri.
5. **Akıllı öğrenme:** Aralıklı tekrar, seviye, kart çalışması, kendini test etme; mevcut kapsam gereği eklenmedi.
6. **Yüksek ölçekli katalog:** 10 bin–100 bin+ kayıt için SQLite FTS5 tam metin araması, indeks ve sayfalama.
7. **Kaynak lisans denetimi:** Her veri seti için CC/lisans ve izin bilgisi; resmî metinleri izinsiz çoğaltmadan referans gösterme.
8. **Akademik alan genişletme:** Quantum Computing, Robotics, Bioinformatics, HCI, Computational Linguistics, Formal Methods, Cryptanalysis, Digital Forensics.
9. **Değişiklik ve yedek yönetimi:** Açık onaylı toplu düzeltme, otomatik USB yedekleri, günlük dosyaları ve geri alma.
10. **Gerçek üç platform test ve imzalama:** Windows imzalı EXE, Linux AppImage, macOS notarized `.app`, portable exFAT uyumluluk testi.

Bu fikirler bilinçli olarak V1'in arama, tanım ve terim ekleme amacından ayrı tutulmuştur.
