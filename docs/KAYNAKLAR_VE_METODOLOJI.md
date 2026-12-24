# Kaynaklar ve bilimsel doğrulama yaklaşımı

**Geliştiren: Kenan AY**

İlk sözlük kayıtları kullanıcı tarafından kolay anlaşılabilmesi için yazılmış özgün kısa tanım ve çevirilerdir. Kaynak adresi, o terimin o sayfadaki birebir tanımının karşılaştırıldığını kanıtlamaz. Kaynak referansları kategorinin otoritatif inceleme adresleridir.

| Alan | Resmî / akademik ana başvuru |
|---|---|
| Genel bilişim | [ISO/IEC 2382 Information technology — Vocabulary](https://www.iso.org/standard/63598.html) |
| Ağ protokolleri | [RFC Editor](https://www.rfc-editor.org/), [IETF Datatracker](https://datatracker.ietf.org/) |
| Siber güvenlik | [NIST Computer Security Resource Center Glossary](https://csrc.nist.gov/glossary) |
| Makine öğrenmesi / LLM | [Google Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) |
| .NET yazılım kavramları | [Microsoft .NET Glossary](https://learn.microsoft.com/en-us/dotnet/standard/glossary) |
| Web teknolojileri | [MDN Glossary](https://developer.mozilla.org/en-US/docs/Glossary), [W3C](https://www.w3.org/), [WHATWG](https://whatwg.org/) |
| Python | [Python Glossary](https://docs.python.org/3/glossary.html) |
| PostgreSQL / SQL | [PostgreSQL Glossary](https://www.postgresql.org/docs/current/glossary.html), [ISO](https://www.iso.org/) |
| Algoritmalar | [NIST Dictionary of Algorithms and Data Structures](https://www.nist.gov/dads/) |
| Kriptografi | [NIST CSRC](https://csrc.nist.gov/) |
| Grafik teknolojileri | [Khronos Group](https://www.khronos.org/) |
| DOI/akademik makaleler | [Crossref](https://www.crossref.org/), [DOI](https://www.doi.org/) |
| Açık standart ve terim kaynakları | [IEEE Standards](https://standards.ieee.org/), [ACM Digital Library](https://dl.acm.org/) |

**Lisans:** ISO, IEEE, ACM ve pek çok yayıncının tanımları telif kapsamındadır; lisans olmadan metinlerin topluca kopyalanması uygun değildir. Bu yazılım bağlantı verir ve özgün editoryal açıklamalar sağlar.

## Terim doğrulama basamakları

1. İngilizce orijinal terimi ve yazım standardını kontrol edin.
2. Alan içinde anlam ayrımını tanımlayın; yalnızca kısaltmadan karar vermeyin.
3. Birincil standarda, resmî sözlüğe veya hakemli makaleye doğrudan kaynak URL/DOI ekleyin.
4. English definition ve Türkçe açıklamanın aynı kavramı tanımladığını doğrulayın.
5. Sürüm/standart numarası ve tarih notlarını belgeleyin.
6. `verified_official`, `verified_peer_reviewed` gibi gelecek sürüm etiketlerini yalnızca gerçek inceleme sonrası kullanın.

Mevcut uygulamada başlangıç kayıtları `editorial_seed`; kullanıcı girişleri `user_added`; içe aktarımlar `imported_unreviewed` olarak işaretlenir. Bunlar bilimsel doğrulama sertifikası değildir.
