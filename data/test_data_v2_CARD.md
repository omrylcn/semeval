# Veri kartı: `test_data_v2.json` (sürüm 2.1)

Tarih: 2026-12-12

Türkçe embedding modellerini dört görevde sınayan küçük bir örnek set. Asıl benchmark değildir; değerlendirme kodunu, modelleri ve ölçüm yöntemini sınamak için kullanılır. Asıl ölçüm planı için bkz. [docs/PLAN.md](../docs/PLAN.md).

## İçerik

| Görev | v1 | v2.1 | Not |
|---|---|---|---|
| Retrieval | 12 sorgu, 35 doküman | 48 sorgu, 305 doküman | Dereceli etiketler: 2 = tam cevap, 1 = kısmen ilgili |
| Triplet | 40 | 160 | Zorluk dağılımı: 32 kolay, 56 orta, 72 zor |
| Robustness | 30 çift | 120 çift | Morfoloji, yazım hatası ve olumsuzluk için 40'ar |
| Analoji | 20 | 79 | 20'si Türkçe morfoloji analojisi |

Domainler: finans, hukuk, sağlık, sosyal bilimler, genel. Retrieval'da finans 16 sorgu, diğer domainler 8'er sorgu. Triplet'lerde her domain 32 öğe.

Zor triplet'lerin alt türleri 8'er öğe: olumsuzluk, sayı, tarih, rol, çatı, niceleyici, zaman, ek, zıtlık.

## Nasıl üretildi

1. **Üretim.** v1'in her öğesi tek tek incelendi ve korundu, düzeltildi ya da atıldı. Ardından dört ayrı agent (Claude Opus) her görevi 4 katına çıkardı. Ortak kurallar [v2_staging/BRIEF_COMMON.md](v2_staging/BRIEF_COMMON.md) dosyasında; doğallık kuralları da orada.
2. **Birinci bağımsız denetim.** Ayrı bir agent, üreticilerin gerekçelerini görmeden her öğeyi baştan değerlendirdi. Dört modelle eksik etiket taraması yapıldı. 53 düzeltme uygulandı. Kritik (olgu hatası ya da yanlış cevap) bulgu çıkmadı.
3. **Yüzeysel ipucu düzeltmesi.** İlk sürümde zor triplet'ler basit kurallarla çözülebiliyordu: "çapayla daha az kelime paylaşanı seç" kuralı 72 zor öğenin hepsini doğru biliyordu. Zor öğelerin bir kısmı, doğru cümlenin de çapaya kelimece yakın olduğu "ayna" öğelere çevrildi; rakam biçimi ve uzunluklar dengelendi. Retrieval havuzuna 161 zor çeldirici eklendi (konuya yakın ama soruyu cevaplamayan dokümanlar), çünkü modeller tavana yapışıyordu.
4. **İkinci bağımsız denetim.** Değişen öğeler ve belirsiz 19 etiket yeniden incelendi. 4 etiket eklendi; doğallık ve olgu düzeltmeleri yapıldı.
5. **Kodla kontrol.** [v2_staging/check_cues.py](v2_staging/check_cues.py) zor triplet'lerde dört basit kuralı ölçer: kelime örtüşmesi, uzunluk, rakam biçimi ve ilk ikisinin birleşimi. Hepsi şans düzeyinde. BM25 nDCG@10 değeri 0,461.

Ara çıktılar ve uygulanan her düzeltmenin listesi `data/v2_staging/` klasöründe:
- `AUDIT.json`, `AUDIT_ROUND2.json`
- `APPLIED_AUDIT_FIXES.txt`, `APPLIED_ROUND2_FIXES.txt`

## İlk sonuçlar (2026-12-12)

| Model | nDCG@10 [%95 GA] | Zor triplet doğruluğu [%95 GA] | Analoji MRR |
|---|---|---|---|
| Bilge-embedding-1B | 0,890 [0,84-0,93] | 0,79 [0,69-0,89] | 0,77 |
| YTÜ Cosmos E5-Large | 0,867 [0,82-0,91] | 0,57 [0,46-0,68] | 0,62 |
| BGE-M3 | 0,855 [0,79-0,91] | 0,51 [0,40-0,63] | 0,55 |
| Qwen3-Embedding-0.6B | 0,725 [0,64-0,80] | 0,42 [0,31-0,53] | 0,44 |

Kolay ve orta triplet'lerde bütün modeller %95'in üzerinde. Bunlar kontrol öğeleridir ve modeller arasında ayrım yapmaz. Ayrıntılı sonuçlar `results/2026-12-12_sample_v2.1/` klasöründe.

## Bilinen sorun (2026-12-12, dış denetimden sonra)

**Zor triplet'lerde karakter düzeyinde ipucu var.** "Çapaya karakter dizisi olarak daha az benzeyen adayı seç" kuralı 72 zor örneğin 61'ini (%85) doğru biliyor. Sebep: "ayna" örneklerin çoğu kelime sırası değiştirilerek kuruldu. Bu yöntem kelime örtüşmesini dengeledi ama karakter dizisi benzerliğini bozdu. Bu yüzden zor triplet sonuçları (yukarıdaki tabloda Bilge %79) güçlü bir anlam testi olarak yorumlanmamalı. `check_cues.py` artık karakter dizisi ve karakter 3-gram benzerliğini de ölçüyor; bu sürüm o kontrolden geçmiyor. Düzeltme v3'te yapılacak.

Aynı denetimde bulunan küçük sorunlar:
- q9'da 2 puanlık doküman yalnızca fiyat seviyesini veriyor, fiyatın yönünü söylemiyor.
- q11'de c144 ve c145 hem ilgili hem çeldirici olarak işaretli.
- m36 ve n9 birden fazla şeyi değiştiriyor.
- a15'teki "FTSE" ifadesi "FTSE 100" olarak netleşmeli.

## Sınırlar

- **Bütün metinleri bir dil modeli yazdı.** Doğallık kuralları ve iki denetim turuna rağmen ortak bir "model sesi" kalmış olabilir. Henüz insan okumasından geçmedi. Bir Türkçe konuşanın her görevden rastgele bir örneklem okuması önerilir; bulunan hata oranı bu karta eklenmelidir.
- **Küçük örneklem.** Zor triplet alt türlerinde 8'er öğe var; alt tür sonuçları yalnızca yön gösterir. Retrieval'da 48 sorgu var; Bilge ile diğer iki güçlü modelin farkı güven aralıklarıyla sınırda ayrışıyor.
- **İpucu kontrolünün marjı dar.** Zor triplet'lerde kelime örtüşmesi ve uzunluğun birleşik kuralı 0,68 çıkıyor, sınır 0,69. Öğelerde yapılacak küçük bir değişiklik bu dengeyi bozabilir; her değişiklikten sonra `check_cues.py` çalıştırılmalı.
- **Kolay ve orta triplet'ler kasıtlı olarak sözcüksel ipucu taşır.** "Yanlış" cümle başka bir konudan ya da olgudan söz eder. Bu yüzden sonuçlar zorluğa göre ayrı raporlanmalı; tek bir toplam doğruluk yanıltıcıdır.
- **Robustness çiftlerinde doğru cevap yok.** Yalnızca benzerlik değeri ölçülür. Modellerin benzerlik ölçekleri farklı olduğu için ham değerler doğrudan karşılaştırılamaz. Bu görevin kodundaki sabit eşikli "başarı oranı" bu yüzden kullanılmamalı.
- **Analojide aday havuzu kapalı.** Havuz yalnızca setteki 79 analojinin kelimelerinden oluşuyor; sonuçlar açık bir kelime dağarcığına genellenemez.
- **Retrieval etiketlerinde zaman çerçevesi.** Mevzuattaki güncel durum, setin kendi içinde sabittir (örneğin kira artış sınırının 1 Temmuz 2024'te sona ermesi, %7 seçim barajı). Eski düzenlemeleri anlatan çeldiriciler 0 etiketlidir.
- **Retrieval'da finans ağırlığı.** v1'den gelen 12 finans sorgusu yüzünden finans 16, diğer domainler 8'er sorgu.
