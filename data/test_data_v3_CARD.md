# Türkçe embedding değerlendirme veri kartı · v3.0

12 Aralık 2026 · [Veri](test_data_v3.json) · [Önceki sürüm](test_data_v2_CARD.md) · [Sonuçlar](../results/2026-12-12_sample_v3/summary.json)

Bu sentetik pilot set, Türkçe metinleri karşılaştıran modellerin hangi ayrımlarda zorlandığını incelemek için hazırlandı. v3’te **72 zor üçlünün 65’i değişti**. v2.1’de karakter benzerliğinin açığa çıkardığı ipucu, aynı kontrolle v3’te şans düzeyine yaklaştı. Modeller arasındaki fark da daraldı.

## Kapsam

| Görev | İçerik | v2.1’e göre değişiklik |
|---|---|---|
| Belge arama | 48 sorgu, 305 belge, 89 dereceli ilgi etiketi | q3, c19, c21 ve q11’in çeldiricileri |
| Anlam benzerliği | 32 kolay, 56 orta, 72 zor üçlü | 9 çapa, 61 doğru aday, 30 çeldirici. Aynı üçlüde birden fazla alan değişebiliyor. |
| Dilsel dayanıklılık | 40 biçimbilim, 40 yazım, 40 olumsuzluk veya karşıtlık çifti | m36, n9 |
| Analoji | 79 soru, 20’si biçimbilim | a15 |

Tüm kimlikler, görev ayarları, sıralama, zorluklar, konu etiketleri, kolay ve orta üçlüler korundu. Her zor alt türde sekiz örnek var. Finans, hukuk, sağlık, sosyal bilimler ve genel alanlarının her birinde toplam 32 üçlü bulunuyor.

## Etiket ve metin düzeltmeleri

- **q3 / c19** aynı güne, 17 Nisan 2024’e bağlandı. Tarih, kur ve fiyatlar sentetik senaryonun parçalarıdır. Tarihsel piyasa verisi olarak kullanılmamalı.
- **q9 / c21** için önceki kapanış ve yeni seviye birlikte verildi. Ons altın 2.035 dolardan 2.050 dolara, gram altın 1.835 TL’den 1.850 TL’ye çıkıyor. Böylece 2 puanlık belge, yükseliş sorusunu yanıtlıyor.
- **q11** için c144 ve c145 çeldiricilerden çıkarıldı. Her iki belge de 1 puanla kısmen ilgili kaldı. Hiçbir sorguda aynı belge hem ilgili hem çeldirici olarak kayıtlı değil. Toplam 258 açık çeldirici kaydı var.
- **m36** içinde “sözleşme maddesi” ile “sözleşmedeki madde” karşılaştırılıyor. İki tarafta da tek madde, aynı onay ve aynı zaman var.
- **n9** içinde “Veriler açıklandıktan sonra borsa” bölümü sabit. Yalnızca “yükseldi” ve “düştü” yer değiştiriyor.
- **a15** için beklenen yanıt “FTSE 100” oldu. Analoji adayları ortak bir havuzdan geldiği için bu değişiklik başka soruların sıralamasını da etkileyebilir.

## Zor üçlülerde anlam denetimi

[Önceki değişiklik kaydında](v2_staging/semantic_similarity_v3.json) gerekçesi `ayna` ile başlayan 47 farklı kimlik esas alındı. Bu 47 örnekte çapa ve doğru aday boşluklardan bölündüğünde aynı sayıda sözcük içeriyor. **Her örnekte yalnızca bir konumdaki sözcük farklı.** Salt sıra değişimi yok. Diğer 25 örnekte, aynı olayı etken ve edilgen çatıyla anlatmak gibi daha geniş yeniden ifadeler de var.

Değişen üçlüler için kim ne yaptı, hangi koşulda, ne zaman, ne miktarda ve hangi kesinlikle yaptı soruları üzerinden çapa ile doğru aday karşılaştırıldı. Ayrıca iki alt ajan, son dosyadaki tf40–tf75 ve tf76–tf111 aralıklarını ayrı ayrı okudu. Bu aşamada anlam kayması bildirilmedi. İnsan değerlendirmesi henüz yapılmadı.

| Alt tür | Denetlenen anlam ve örnekler |
|---|---|
| Olumsuzluk · tf40–47 | tf43’te öğretmenlerin çoğunluğu ve görünüş bildiren kip korunuyor. tf44’te geçiş izni aynı araçları kapsıyor. tf47’de anketin artış göstermemesi, azalma gösterdiği şeklinde yorumlanmıyor. |
| Sayı · tf48–55 | tf49’da tedavi başlamış durumda ve süre on gün. tf50’de süre tanınması, tf53’te en az yedi saat koşulu, tf55’te yıllık net kâr artışı korunuyor. |
| Tarih · tf56–63 | tf57’de geçerlilik başlangıcı 1 Ocak. tf61’de duruşma erteleniyor. tf63’te kontrol randevusunun hem günü hem saati aynı. |
| Rol · tf64–71 | tf65’te Murat borç veriyor. tf66’da anne bağışçı. tf68’de otobüs arkadan çarpıyor. tf71’de desteği alanlar göçmenler. |
| Çatı · tf72–79 | tf74’te oyuncu gazeteciyi tehdit ediyor. tf78’de hasta şikâyetçi. tf79’da araştırmacılar katılımcıları kasten yanıltıyor. |
| Niceleyici · tf80–87 | tf80’de 40 hastanın tamamı, tf81’de hiçbir sanık, tf85’te ailenin tamamı kastediliyor. tf86’da “sınavı geçti” her iki tarafta aynı. |
| Zaman · tf88–95 | tf92’de katılımcılar korunuyor. tf94’te ifade sonrasında tutuklama kararı veriliyor, kararın uygulandığı varsayılmıyor. tf95’te televizyon yayını, gelecek zaman ve bülten sonrası sıra korunuyor. |
| Ek · tf96–103 | tf97’de banka müşteriye ödeme yapıyor. tf100’de yemeği anne pişiriyor. tf101’de şekerin türü belirtilmiyor. tf102’de yanıtı avukat yazıyor. |
| Zıtlık · tf104–111 | tf106’da Yargıtay’ın onama kararı korunuyor. tf110’da yeni kararın hapis süresini kısaltması ve uzatması karşılaştırılıyor. tf111’de artış yönü aynı. |

Çapası yenilenenler tf49, tf57, tf63, tf65, tf66, tf85, tf100, tf102 ve tf110. Üç alanı da v2.1 ile aynı kalan zor kayıtlar tf42, tf45, tf89, tf91, tf103, tf105 ve tf109. [v2.1 okuma listesi](test_data_v2_REVIEW.md) arşiv niteliğinde. Değişen kimliklere ait eski değerlendirmeler v3’e otomatik taşınmamalı.

## Kabul ölçümleri

Proje kökünden çalıştırılan iki komut da 0 koduyla tamamlandı.

```bash
.venv/bin/python -I data/v2_staging/check_cues.py data/test_data_v3.json
.venv/bin/semeval validate data/test_data_v3.json --strict
```

[Kontrol betiği](v2_staging/check_cues.py) ve eşikleri değiştirilmedi. Tabloda zor üçlülerde kuralın **doğrudan** isabet oranı veriliyor. Eşitlikler paydaya girmiyor. Betik, kuralın tersini de denetlemek için iki yönün daha yüksek oranını eşikle karşılaştırıyor.

| Kural | v2.1 | v3 doğru / karar | v3 oranı |
|---|---:|---:|---:|
| Daha fazla ortak sözcük | %44 | 24/42 | %57,1 |
| Daha benzer karakter dizisi | %14 | 33/69 | %47,8 |
| Daha yüksek karakter 3-gram kosinüsü | %29 | 33/72 | %45,8 |
| Daha yakın uzunluk | %41 | 26/60 | %43,3 |
| Aynı rakam kullanımı | %40 | 3/6 | %50,0 |
| Sözcük ve uzunluk aynı adayı seçtiğinde | %32 | 17/32 | %53,1 |
| Yüzey özellikleriyle lojistik regresyon | %83 | 72 örnek, 20 tekrar | %57 |

Türkçeye göre küçük harfe çevrilen metinlerde **daha az benzeyeni seçme** kuralı v2.1’de 61/71, v3’te 36/69 doğru verdi. İlk denetimdeki ham, büyük/küçük harfe duyarlı `SequenceMatcher` ile v2.1’de 62/72, v3’te 36/68 doğru var. Normalize Levenshtein benzerliğiyle aynı ters kural v3’te 38/71. Bu ek kontrollerde de eşitlikler ayrı tutuldu.

Belge aramada kök bulma uygulanmayan BM25 için nDCG@10 değeri 0,461’den 0,448’e geldi. Betikteki üst sınır 0,60.

## Yerel model sonuçları

Veri son hâlini aldıktan sonra [model profilleriyle](../configs/models.yaml) dört model de CUDA üzerinde yeniden çalıştırıldı. [Ham sonuçlar ve özet](../results/2026-12-12_sample_v3/) aynı veri sürümüne ait. Örneğin Bilge koşusu aşağıdaki komutla tekrarlanabilir.

```bash
.venv/bin/semeval eval --model bilge-1b --data data/test_data_v3.json --device cuda --output results/v3_repeat
```

| Model | nDCG@10 | Zor üçlü | Doğruluk ve %95 aralık | Analoji MRR |
|---|---:|---:|---:|---:|
| Bilge-embedding-1B | 0,890 | 62/72 | %86,1 [77,8–93,1] | 0,765 |
| YTÜ Cosmos E5-Large | 0,867 | 61/72 | %84,7 [76,4–93,1] | 0,617 |
| BGE-M3 | 0,855 | 59/72 | %81,9 [72,2–90,3] | 0,544 |
| Qwen3-Embedding-0.6B | 0,725 | 57/72 | %79,2 [69,4–88,9] | 0,438 |

Özet dosyasındaki üçlü sayısal diziler sırasıyla ortalama ve %95 bootstrap aralığının alt ve üst uçlarıdır. Her ölçütte ilgili örnekler 20.000 kez yerine koyarak örneklendi. NumPy `default_rng` tohumu 20261212. Zor üçlülerde aynı kimlikleri eşleştirerek hesaplanan Bilge eksi YTÜ farkı +1,4 yüzde puan, %95 aralığı −4,2 ile +6,9 puan. Bilge’nin diğer iki modelle farkının aralıkları da sıfırı içeriyor. Bu örneklem kesin bir sıralama için yetersiz.

Dört model de q3 ve q9’da beklenen belgeyi ilk sıraya aldı. Zor üçlülerin 51’ini tüm modeller doğru yanıtladı. Altısını tüm modeller kaçırdı. Bunlar rol değişiminde **tf65, tf68, tf71** ve çatıda **tf74, tf78, tf79**. İnsan okumasında önce bu altı örneğe bakılması yararlı olur.

## Yorum sınırları

- Bu pilot üzerinde görülen ipuçlarına göre metinler birkaç tur düzeltildi. Kabul testleri aynı örnekler üzerinde çalışıyor. Bilinmeyen ipuçlarını dışlamak için yeni ve bağımsız bir test seti gerekir. Rakam biçiminde yalnızca altı karar var.
- Zor örneklerin çoğu değiştiği için v2.1’den v3’e puan artışı model gelişimi olarak yorumlanamaz. Zorluk düzeyleri ayrı değerlendirilmeli. Kolay ve orta örnekler sözcük örtüşmesinden yararlanabilen kontrol sorularıdır.
- Arama görevinde ilgili belgelerin dereceleri 1 ve 2. Listelenmeyen eşleşmeler ölçümde sıfır sayılıyor. Her olası eşleşme insan tarafından değerlendirilmedi. Finansın 48 sorguda 16 sorguluk ağırlığı sürüyor.
- Dilsel dayanıklılıkta sabit eşik farklı modellerin benzerlik ölçeklerine duyarlı. Analoji sonuçları setteki kapalı aday havuzuyla sınırlı. Kurgu örnekleri güncel piyasa, klinik veya hukuk bilgisi kaynağı olarak kullanılmamalı.

## Dosya bütünlüğü

| Dosya | SHA-256 |
|---|---|
| `test_data_v2.json` | `a1424f67d53217ee17ece816a2c8e38802a250db8b71a026b2c1174a9ac1b92a` |
| `test_data_v3.json` | `59b531175b17d7eea6e92991a769cf5c7c6e86045617f806ee7bd5f847af6334` |
| `v2_staging/check_cues.py` | `8b99f9f2f57930d469fc6d85a30d55c43769e61a6edee500c7d9aa395f045b0f` |
