# V4 ikinci okuma · Veri ve ölçüm ayrı değerlendirildi

12 Aralık 2026 · [Kaynak veri](../../../data/test_data_v4.json) · [427 karar](kararlar.tsv) · [Okuma görünümü](okuma.html)

**Kararım** — Genel Türkçe embedding pilotu için belge arama ve anlam sıralamasını ana sonuç, yazım ve anlam değişimlerini tanı amaçlı sonuç, vektör aritmetiğini ayrı deney olarak kullanırım. Örnek sayısını ve gelecekteki genişletme planını bu değerlendirmeye katmadım. Aynı anda dört farklı yeteneği tek ortalamayla özetlemek, iyi bir arama modelinin neden düşük puan aldığını gizleyebilir.

Bu okumayı tek bir yapay zekâ değerlendiricisi olarak kendim yaptım. V4’ün anahtarını ve önceki sonuçları biliyordum. Kör ya da bağımsız insan onayı yok. Sorgularda 48 metnin tamamını 55 tam ve 14 kısmi eşleşmeyle birlikte okudum. Ayrıca v3’ten çıkarılan 20 eşleşmeyi v4 sorgularıyla okudum. Havuzun geri kalanını bu turda baştan taramadım. Sağlık, hukuk, finans ve güvenlikle ilgili örneklerde metnin soruyu karşılayıp karşılamadığına baktım. Olgusal doğruluğu bu incelemenin dışında tuttum.

## 1. Kayıt kararları

**K** koru. **Y** yorum sınırı var, ayrıca etiketle veya ikinci okura göster. **D** sonraki sürümde düzenle. Y grubuna anlamı doğru olup ölçme amacı daraltılması gerekenler de girer. D bir hata oranı değildir. Çıkarılan ilişkilerde K, çıkarma kararını korumak anlamına gelir.

| Grup | K | Y | D | Toplam |
|---|---:|---:|---:|---:|
| Sorgu ve mevcut yanıtları | 32 | 12 | 4 | 48 |
| Üçlüler | 133 | 23 | 4 | 160 |
| Biçimbilim | 17 | 23 | 0 | 40 |
| Yazım | 23 | 17 | 0 | 40 |
| Karşıtlık | 25 | 15 | 0 | 40 |
| Analoji, ekler | 18 | 2 | 0 | 20 |
| Analoji, diğer | 31 | 23 | 5 | 59 |
| Çıkarılan eşleşme | 17 | 3 | 0 | 20 |
| **Toplam** | **296** | **118** | **13** | **427** |

TSV’deki dört metin sütunu sorguda v4, v3, tam ve kısmi belge kimlikleridir. Üçlüde çapa, doğru ve çeldirici yer alır. Analojide sıra b, a, c, d. Çiftlerde iki sütun kaynak metinlerdir.

### Öncelik verdiğim 13 kayıt

| Kayıt | Karar ve gerekçe |
|---|---|
| q3 | “Örnek bültende” ifadesini arayüz açıklamasına taşı. V3’te zaten tarih var. “17 Nisan 2024’te dolar/TL kuru nasıl hareket etti?” doğal ve yeterli. |
| q11 | “TÜFE, ÜFE veya TCMB faiz politikası” şeklinde ayrı seçenekler tanımla. c35’in Türkiye kapsamını ve c2 ile c146 arasındaki puan farkını yeniden değerlendir. |
| q30 | Tek kavram soruluyor. c100’de “anomik” bir türü niteliyor. Kavramın kendisini adlandırma ölçütünde 1 yerine 0 öneriyorum. |
| q35 | c110 benzer haberlere maruz kalmayı, c107 gerilimden kaçınmayı anlatıyor. İnanılırlık değerlendirmesini açıklama ölçütünde ikisini de 0’a aday gösteriyorum. |
| tf70 | Göreli küçüklüğü mutlak küçüklüğe dönüştürme. “İki aracı kurumdan büyük olanı küçük olanı satın aldı” biçiminde iki adayda yönü ters çevir. |
| tf72 | “Eski genel müdürün şirketi” tamlama gibi de okunabiliyor. İlk okumadaki karışıklığı gider, olayın sonradan ortaya çıktığı bilgisini üç ifadede de koru. |
| tf136 | “Yüzde 90’ı aştı” geçmişteki değişim, “şu an dolu” bugünkü durum. “Hastanede dolu yatakların oranı onda dokuzun üzerine çıktı” daha kesin. |
| tf146 | “Göçle birlikte” beraberlik de bildirebilir. Doğru adayda göçün hızlanmaya yol açtığı açık kalsın. |
| a5, a6, a9, a33 | Karşıt uçları a34’teki aynı yönde derece artışından ayrı etiketle. Beklenen sözcükler korunabilir. |
| a17 | Alıcı ve satıcı karşılıklı roller, talep ve arz büyüklükler. Aynı türden rol çiftleri kullan veya kavramsal eşleşme olarak ayır. |

## 2. Arama itirazını ölçtüm

**Sorgular asıl etken.** V3 belgesi ve sorgusu sabit tutulup yalnız etiketi değiştirince BM25 nDCG@10 değeri 0,4484’ten 0,4567’ye geliyor. Tüm bileşimlerin sonuçları aşağıda. Üç hane sırayla sorgu, belge ve etiket sürümü.

| Birleşim | BM25 | Bilge | YTÜ | BGE-M3 | Qwen |
|---|---:|---:|---:|---:|---:|
| 333 | 0,4484 | 0,8896 | 0,8665 | 0,8555 | 0,7248 |
| 334 | 0,4567 | 0,8987 | 0,8673 | 0,8539 | 0,7370 |
| 343 | 0,4210 | 0,8879 | 0,8534 | 0,8596 | 0,7084 |
| 344 | 0,4195 | 0,8985 | 0,8544 | 0,8608 | 0,7221 |
| 433 | 0,5098 | 0,9392 | 0,8931 | 0,8876 | 0,7670 |
| 434 | 0,5138 | 0,9536 | 0,8973 | 0,8866 | 0,7820 |
| 443 | 0,5419 | 0,9450 | 0,8941 | 0,8935 | 0,7969 |
| 444 | 0,5581 | 0,9668 | 0,9025 | 0,8987 | 0,8227 |

Her üç değişikliği uygulamanın altı olası sırasındaki marjinal farkları ortaladım. BM25 artışının +0,0963’ü sorguya, +0,0048’i belgeye, +0,0086’sı etikete düşüyor. Sorgu payı yaklaşık %88. Bilge’de aynı sıra +0,0580, +0,0048, +0,0144. Bunlar değişikliklerin sayısal paylaştırılmasıdır. Bazı eski belgeler yeni talepleri karşılamıyor. Karma sürümlerin skorları geçerli birer benchmark sonucu olarak kullanılmamalı.

**17 Nisan tarihinin payı sınırlı.** Tarih 305 belgenin yedisinde var. Beş sorguda q1, q3, q4, q5 ve q9 tam yanıt bu yedi belgeden biri. Tarihi bu beş sorgudan çıkarınca BM25 0,5504, Qwen 0,8150 oldu. İkisinde de yalnız q1 puan kaybetti. Bilge, YTÜ ve BGE-M3’ün sorgu başına nDCG@10 değerleri değişmedi. Bu deney diğer tarihleri, sayıları veya metin içindeki sıralama farklarını kapsamıyor. Yalnız q3’ü v3 biçimine döndürmek BM25’i 0,5658’e çıkardı. Doğallık adına önerdiğim bu değişiklik puanı yükseltiyor.

**Nerede zorlaştırmalı?** Bilge hukukta 0,644’ten 0,944’e yükseliyor. Finans 0,915’ten 0,972’ye geliyor. q14’e “kıdem” eklenmesi soruyu netleştiriyor. q19’da ise eski kullanıcı “mağaza değiştirmiyor, ne yapabilirim” diyordu. Yeni kullanıcı “satıcıdan değişim dışında ne talep edebilirim” diyor. Uyuşmazlık süreci ile alternatif talep farklı bilgi ihtiyaçları. q19’u tek bir yeniden ifade gibi saymamak gerekir. q12, q44, q10, q20 ve q35 BM25’te en büyük pozitif sorgu katkılarını verdi. Beşi de 17 Nisan grubunun dışında.

**Kaldırılan 20 etiket** — Soruya doğrudan kısmi yanıt aranırsa 20’sinin de 0 kalması savunulabilir. q18/c67 kapsamı, q24/c83 kullanım örüntüsünü, q26/c89 ölçümü anlatıyor. Bu üç çiftte yardımcı bağlamın sayılıp sayılmayacağı ikinci okura sorulmalı. Aynı ölçüt kalan 14 kısmi etikete de uygulanmalı. Özellikle q30 ve q35. Önceki raporumdaki 20 etiketin tamamına “hatalı” demem fazla kesindi.

## 3. Karşıtlık için eşlenik deneme

V4’te n22 aynı trenin boş koltuğu olup olmadığını anlatıyor. Bilge bu iki cümleye 0,820 benzerlik verdi. İlk cümle ile “Akşamki Ankara treninde boş yer bulunuyor” arasındaki kosinüs 0,972, “bulunmuyor” ile 0,795. Eski 0,50 eşiği bu örneği başarısız sayarken sıralama doğru.

40 çiftin her iki tarafını [yeni sözcüklerle yazdım](eslenik.tsv). A ve B kaynaklar, A′ ve B′ aynı yöndeki yeniden anlatımlar. Her kaynak için iki adayı bağımsız kodladım. Modelden şık seçmesi istenmedi. Kosinüsleri sonradan karşılaştırdım. İki yön sütununda hem A için A′ hem B için B′ daha yakın olmalı. Son sütunda karşı aday, kaynakta sadece birkaç sözcüğü değişmiş olan diğer cümlenin kendisi. İkinci deney sözcük örtüşmesine direnç açısından daha zor.

| Model | Eski eşik | A doğru | B doğru | İki yön birlikte | Doğru anlatım özgün karşıttan yakın |
|---|---:|---:|---:|---:|---:|
| Bilge | 0/40 | 40/40 | 40/40 | 40/40 | 79/80 |
| YTÜ | 0/40 | 40/40 | 39/40 | 39/40 | 70/80 |
| BGE-M3 | 0/40 | 40/40 | 38/40 | 38/40 | 71/80 |
| Qwen | 0/40 | 37/40 | 33/40 | 30/40 | 46/80 |

80 yön, aynı 40 aileye bağlı. Yeni ifadeleri tek bir değerlendirici yazdı, bağımsız doğrulama yapılmadı. Olumsuzluk ekleri iki tarafta da ipucu verebilir. Sonuçlar yöntem denemesi olarak kalmalı. Biçimbilimde m13 tek sefer ile birden çok seferi, m16 bir tez ile konuşanın kendi tezini karşılaştırıyor. Ortak konu yüksek benzerliği açıklayabilir. Yazımda t13 iki bozuk sözcük, t40 tek karakter içeriyor. Yazım hatası yoğunluğunu ve anlamı değiştiren ekleri ayrı izlemek gerekir.

## 4. Analoji için kontrol

Aynı 252 aday arasından önce yalnız c vektörüne yakınlığı, sonra a − b + c vektörüne yakınlığı kullandım. İki koşulda da a, b, c adaylardan çıkarıldı. Sütunlar ilk sıradaki doğru sayısı.

| Model | 20 ek örneği, c → tam işlem | 59 diğer ilişki, c → tam işlem |
|---|---:|---:|
| Bilge | 13 → 19 | 19 → 29 |
| YTÜ | 15 → 17 | 8 → 23 |
| BGE-M3 | 14 → 15 | 7 → 14 |
| Qwen | 15 → 17 | 4 → 8 |

Örneğin a42’de “okul” verildiğinde “okula” güçlü bir yüzey eşleşmesi. Aynı havuzda “okulu, okulda, okuldan, okullar” gibi biçimler de olmalı. Buna karşılık 59 diğer ilişkide ilk iki terimin eklenmesi dört modelde de fayda sağlıyor. Burada önceki tek analoji notu önemli bir ayrımı örtmüş.

## 5. Sonraki tur sırası

1. V4 temel dosyasını koru. Arşiv araması, kısa gündelik arama ve koşullu soru alt türlerini ayır. Bilgi ihtiyacı aynı kalıyorsa doğal ve teknik yazımı aynı ailede eşle. Yeni ihtiyaçsa ayrı kimlik kullan.
2. Sürüm farkı kontrolünde her sorgu için değişimi, alan ortalamasını ve en çok artanları göster. Aynı tarih veya ürünün birden fazla makul belgesi olup olmadığını incele. BM25 artınca otomatik olarak iyi örnekleri eleme.
3. Sorguları yazan kişiye hedef belgeyi gösterme. Okuma sayfasını hazırlarken 20 çıkarılan ve 14 kalan kısmi ilişkiyi, bunlara benzeyen başka çiftlerle karıştır. Puanları, önceki kararları ve model sırasını gizle. Yeni etiketleri ayrı sürümde değerlendir.
4. Yazım, ek ve karşıtlık puanlarını ayrı ver. Ekler için aynı kökten adaylar koy. Karşıtlıkta eşlenik örnekleri ikinci bir Türkçe okurla doğrula. Bu aşamalardan sonra yeni sürümü sabitle ve yeniden ölç.

## Yeniden üretim

[Arama sonuçları](arama/) ve [ek ölçümler](olcum/) kaynak verinin dışında tutuluyor. Arama dosyalarındaki 544 tarihi çıkarma, 644 yalnız q3’ü v3 metnine döndürme deneyidir. Model arama sonuçları 333 ve 444 için kayıtlı nDCG@10 değerleriyle sorgu düzeyinde örtüştü. Qwen arama koşusunda GPU belleği nedeniyle işlem grubu 8, diğerlerinde 32. Analoji sıraları dört modelin arşiv sonuçlarıyla aynı. Aşağıdaki komutlar proje kökünden yeni bir dizine yazar.

```bash
set -e
dir=docs/v4/ikinci_okuma
work=$(mktemp -d)
export HF_HUB_OFFLINE=1
.venv/bin/python -I "$dir/arama.py" BM25 "$work/arama"
for m in bilge-1b ytu-cosmos-e5-large bge-m3 qwen3-emb-0.6b
do
  .venv/bin/python -I "$dir/arama.py" "$m" "$work/arama"
  .venv/bin/python -I "$dir/kontrol.py" "$m" "$work/olcum"
done
.venv/bin/python -I "$dir/ozet.py" "$work/olcum"
```
