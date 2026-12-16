# Türkçe embedding değerlendirme veri kartı · v4.0

12 Aralık 2026 · [Veri](test_data_v4.json) · [V3 kartı](test_data_v3_CARD.md) · [Çalışma talimatı](../docs/V4_TALIMAT.md) · [Ölçüm özeti](../results/2026-12-12_sample_v4/summary.json)

**Kullanım kararı** — V4, Türkçe embedding modellerini aynı örneklerle denemek ve hata örüntülerini araştırmak için kullanılabilir. Tek başına Türkçeyi anlama düzeyi, genel model sıralaması veya gerçek kullanıcı başarısı hakkında kesin sonuç vermez. Veri sentetik. Bağımsız insan ve alan uzmanı doğrulaması yapılmadı.

**Soru** — Türkçe metinlerde bir model ilgili belgeyi ne kadar iyi buluyor, aynı anlamı taşıyan ifadeyi ne sıklıkla yakın görüyor ve yazım, ek, rol veya zıtlık değiştiğinde benzerlikleri nasıl değişiyor? Dört görevin sonuçları ayrı yorumlanır. Biçimbilim ve sözdiziminin etkisini nedensel olarak ayırmak için yeni, eşlenik örnek aileleri gerekir. Bu çalışma [ayrı araştırma tasarımında](../docs/V4_TALIMAT.md#11-sonraki-tur-için-tasarım-kararları) ele alınıyor.

## Ne değişti?

V3 dosyası, kimlikler, sıralama, görev ayarları ve eski kabul betiği korundu. Dört alt ajan, her biri bir görevden sorumlu olacak şekilde öğeleri okuyup gerekçeli karar yazdı. Koordinatör sorunlu örnekleri tekrar karşılaştırdı ve birleştirdi. Her öğe için tek editör kaydı var. Dört bağımsız oy veya kör insan kararı yok.

| Birim | Toplam | Değişen | Korunan |
|---|---:|---:|---:|
| Belge | 305 | 66 | 239 |
| Sorgu ve bağlı etiketler | 48 | 37 | 11 |
| Anlam üçlüsü | 160 | 112 | 48 |
| Dil çifti | 120 | 28 | 92 |
| Analoji | 79 | 28 | 51 |
| **Toplam** | **712** | **271** | **441** |

[712 karar](../docs/v4/KAYITLAR.tsv) arasında kimliğe göre arama yapılabilir. [Önce ve sonra tablosu](../docs/v4/DEGISIKLIKLER.tsv) değişen 405 alanı yan yana verir. Bir sorgunun ilgi sözlüğü tek alan sayılır. Birden çok alanı değişen örnek ana toplamda bir kere sayılır. Kararların gerçek farklarla uyuştuğu kodla denetlendi. Bu denetim gerekçelerin dilsel doğruluğunu garanti etmez.

- **Arama** — 35 sorgunun metni değişti. İki sorguda yalnız eşleşmeler değişti. Zaman ve kapsam netleştirildi, örnek piyasa bültenlerinde ortak tarihler kullanıldı. q41 her dolunayda neden Ay tutulması olmadığını soruyor. c127 tutulmanın rengini anlattığı için kısmi puanı kaldırıldı.
- **Anlam** — 25 kolay, 43 orta, 44 zor üçlü değişti. tg3’te pizzanın yenildiği iki ifadede de açık. tf65’te Murat borç veriyor. İki aday da “ödünç aldı” diyor, alan ve veren yer değiştiriyor. tf78’de iki adayda da “doktor” geçiyor. tf95’te filmin televizyon yayını ve gelecek zaman korunuyor.
- **Dayanıklılık** — 14 biçimbilim, 9 yazım ve 5 karşıtlık çifti değişti. n8’de “ve” iki tarafta da aynı, büyümenin sürmesi ve durması karşılaştırılıyor. n22’de zaman zarfı sabit. İyelik, sayı ve soru odağı değişimlerini [ayrıntılı notlardan](v4_staging/rob_review.jsonl) izlemek mümkün. Yakınlık, tam eşdeğerlik anlamına gelmez.
- **Analoji** — a15 ve a57 aynı endeks adını kullanıyor. a69’da fiyat hareketinden belirli bir işlemi tahmin etme belirsizliği giderildi. İlişki opsiyon türü ile tanınan hak arasında kuruldu. İlgili terimler için [Nikkei endeks profili](https://indexes.nikkei.co.jp/en/nkave/index/profile) ve [Borsa İstanbul opsiyon sözleşmeleri](https://www.borsaistanbul.com/piyasalar/viop/opsiyon-sozlesmeleri) incelendi. Bu kontroller veri genelinde finans, hukuk veya sağlık uzmanı denetimi yerine geçmez. Tarih, tutar ve senaryolar gerçek dünya bilgisi için kaynak olarak kullanılmamalı.

## Arama etiketlerinin kapsamı

2 tam kanıt, 1 kısmi kanıt, 0 yetersiz kanıt. Toplam 55 tam ve 14 kısmi eşleşme var. V3’teki 34 kısmi eşleşmeden 20’si 17 sorguda kaldırıldı. Bunlardan q18/c67, q21/c73, q24/c83 ve q46/c42 açık çeldiriciye taşındı. Çeldirici sayısı 258’den 262’ye çıktı. Her sorgunun tam yanıtı var, hiçbir belge aynı sorguda iki listede birden bulunmuyor.

[İlişki listesi](../docs/v4/ILISKILER.tsv) 14.640 olası çiftin 1.076’sını içeriyor. V3’te kayıtlı 347 ilişki için sorgu veya belge editörünün ortak notları kullanıldı. Dört modelin v3 ilk 10 birleşiminden gelen 476 ek çift ve BM25’ten gelen 253 ek çift ayrıca tarandı. Bu 729 adaydan yeni pozitif çıkmadı. İnceleme kör yapılmadı. Benzer nedenlerle dışlanan çiftler ortak gerekçe taşıyabilir. Sıralamada etiketlenmemiş bir belgenin sıfır sayılması, okur tarafından reddedildiği anlamına gelmez.

V4 koşusunun ardından aynı yöntemle 1.007 farklı çift bulundu. Önceki listede bulunmayan [266 çift](../results/2026-12-12_sample_v4/next_review.tsv) bağımsız okuma bekliyor. Bu liste v4 puanları görüldükten sonra oluşturuldu. Etiketler tekrar değiştirilmedi. Yeni bir ilgili belge saptanırsa yeni sürüm ve yeniden ölçüm gerekir.

### Üslup ve uzunluk

Soru işaretiyle biten sorgu oranı v3’te finansta 13/16, diğer alanların her birinde 2/8 idi. Aşağıda v4 değerleri var. Uzunluk boşluktan ayrılan sözcüklerin ortalamasıdır. Belgeler sorguyla her eşleşmesinde bir kez sayılır.

| Alan | Soru işareti | Sorgu | Tam yanıt | Açık çeldirici |
|---|---:|---:|---:|---:|
| Finans | 11/16 | 9,8 | 35,1 | 52,4 |
| Hukuk | 5/8 | 11,9 | 57,0 | 54,7 |
| Sağlık | 4/8 | 8,2 | 59,1 | 54,6 |
| Sosyal bilimler | 5/8 | 7,9 | 55,3 | 55,5 |
| Genel | 4/8 | 5,4 | 59,9 | 51,5 |

Finansın örnek ağırlığı iki kat. Bu alandaki tam yanıtlar daha kısa. Bülten kalıpları, sayılar ve tarihler sözcük eşleştirmeyi kolaylaştırabilir. Noktalama dağılımı tek başına doğal kullanıcı dili ölçüsü değildir.

## Kabul ve kalan ipuçları

Şema denetimi, [v3’teki kontrol](v2_staging/check_cues.py) ve [ek kontrol](v4_staging/check_v4.py) geçti. Zor üçlülerde sözcük örtüşmesi 0,59, karakter dizisi 0,48, karakter üçlüleri 0,49, uzunluk 0,47 doğruluk verdi. Rakam biçimi kuralı yalnız 6 örnekte karar verdi. Yüzey özelliklerinden öğrenen sınıflandırıcı v3’te 0,57, v4’te **0,60** aldı. Üst sınır 0,62. Geçmiş olmak tüm ipuçlarının giderildiğini kanıtlamaz.

Tek sözcük kuralı yalnızca bir aday çapadan tam bir sözcük konumunda farklıysa onu seçer. Tabloda doğru karar / verilen karar yazıyor. Ters yöndeki başarı da kontrol edildi.

| Sözcük sayımı | V3 | V4 | V4 kararsız | V4 güçlü yön | Kabul üst sınırı |
|---|---:|---:|---:|---:|---:|
| Boşluk | 23/33 | 7/20 | 52 | 0,650 | 0,724 |
| Türkçe küçük harf ve sözcük ayrımı | 25/33 | 7/18 | 54 | 0,611 | 0,736 |

Boşlukla sayıldığında doğru adayın tek sözcükle değiştiği zor üçlü sayısı 50’den 21’e, iki adayın da bu özelliği taşıdığı sayı 27’den 14’e indi. Geri kalan 51 örnek farklı yapıları kapsıyor. Bunların tamamı serbest yeniden yazım sayılmamalı. Rol ve çatı alt türlerinde yalnız iki örnekte uzunlukla karar verilebiliyor. Rol grubundaki 2/2 sonucu küçük payda nedeniyle belirsiz.

## Dört modelle sonuçlar

12 Aralık 2026’da [mevcut model profilleri](../configs/models.yaml) ile her modelde dört görev başarıyla çalıştı. [Ham sonuçlar ve özet](../results/2026-12-12_sample_v4/) ile [v3 özeti](../results/2026-12-12_sample_v3/summary.json) ayrı saklanıyor. Değişen veri ve aday havuzu nedeniyle sürümler arasındaki farklar model gelişimi olarak yorumlanamaz.

### Belge arama

| Model | nDCG@10 v3 → v4 | V4 %95 aralık | Alanlar eşit | Recall@10 | MRR@10 | İlk sırada tam yanıt |
|---|---:|---:|---:|---:|---:|---:|
| Bilge-1B | 0,890 → 0,967 | 0,940–0,989 | 0,966 | 0,977 | 0,979 | 46/48 |
| YTÜ Cosmos E5 | 0,867 → 0,902 | 0,852–0,946 | 0,894 | 0,993 | 0,894 | 37/48 |
| BGE-M3 | 0,855 → 0,899 | 0,853–0,941 | 0,892 | 0,984 | 0,899 | 36/48 |
| Qwen3-0.6B | 0,725 → 0,823 | 0,747–0,891 | 0,809 | 0,939 | 0,813 | 33/48 |

BM25 nDCG@10 değeri de 0,448’den 0,558’e yükseldi. Kabul sınırı 0,60. Metinle birlikte kısmi etiketler de değiştiği için yükselişin ne kadarının hangi etkenden geldiğini bu koşu ayıramıyor.

### Anlam benzerliği

Çapa ile doğru adayın kosinüsü çeldiricininkinden yüksekse başarı sayıldı. Eşitlik yoktu. Beş konu alanının her birinde 32 örnek var. Kolay grupta tüm modeller 32/32, orta grupta YTÜ 56/56, diğerleri 55/56 aldı.

| Model | Zor | %95 aralık | Tek sözcüklü doğru | Diğer | Rol | Çatı |
|---|---:|---:|---:|---:|---:|---:|
| Bilge-1B | 63/72 | %79,2–94,4 | 19/21 | 44/51 | 6/8 | 5/8 |
| YTÜ Cosmos E5 | 60/72 | %75,0–91,7 | 19/21 | 41/51 | 7/8 | 4/8 |
| BGE-M3 | 58/72 | %70,8–88,9 | 19/21 | 39/51 | 6/8 | 4/8 |
| Qwen3-0.6B | 51/72 | %59,7–80,6 | 17/21 | 34/51 | 5/8 | 1/8 |

Zor grupta en yüksek ve en düşük skor arasındaki fark v3’te 5, v4’te 12 örnek. [Eşlenik farklarda](../results/2026-12-12_sample_v4/paired.tsv) Bilge ile YTÜ arasında +4,2 yüzde puanlık farkın aralığı −4,2 ile +12,5. Bilge ile BGE-M3 farkının aralığı da sıfırı içeriyor. Çatı dokuz alt tür içinde dört modelin de en düşük sonuç aldığı grup. Sekiz örnekten genelleme yapılmamalı.

### Dayanıklılık ve analoji

| Model | Ortalama kosinüs · biçim / yazım / karşıtlık | Analoji MRR | İlk 1 / 5 / 10 oranı | Biçim ilk 1 | Diğer ilk 1 |
|---|---|---:|---|---:|---:|
| Bilge-1B | 0,992 / 0,941 / 0,739 | 0,739 | 0,608 / 0,911 / 0,949 | 19/20 | 29/59 |
| YTÜ Cosmos E5 | 0,989 / 0,945 / 0,839 | 0,603 | 0,506 / 0,734 / 0,785 | 17/20 | 23/59 |
| BGE-M3 | 0,991 / 0,946 / 0,814 | 0,471 | 0,367 / 0,595 / 0,646 | 15/20 | 14/59 |
| Qwen3-0.6B | 0,991 / 0,974 / 0,935 | 0,381 | 0,316 / 0,430 / 0,481 | 17/20 | 8/59 |

- Sabit 0,85 / 0,75 / 0,50 eşiklerinde dört model de biçimbilimde 40/40 ve karşıtlıkta 0/40 aldı. Yazımda Qwen 40/40, diğerleri 39/40. Bu eşikler model ayrımı için zayıf. Zor üçlülerdeki olumsuzluk grubunda dört model de 8/8 yaptı. Karşıt cümlelerin mutlak benzerliği yüksek olsa bile daha yakın bir eş anlamlı aday seçilebiliyor. İki görev farklı örnekler kullanıyor.
- Analoji hedefi `a − b + c`. 255 farklı terimden a, b, c çıkarılınca soru başına 252 aday kalıyor. V3 havuzu 227 terimdi. Yalnız c ile adayın karakter dizilerini karşılaştıran yöntem 20 biçimbilim sorusunun 13’ünde tek başına birinci, eşitliklerle 15’inde birinci ve en kötü eşitlik sırasıyla bile 20’sinde ilk beşte. Bu bölümde yazım benzerliği güçlü bir ipucu.

## Tekrar üretim ve sonraki adım

[Talimatın 8. ve 10. bölümleri](../docs/V4_TALIMAT.md) dosya üretimi, doğrulama ve değerlendirme komutlarını içeriyor. [Özet betiği](v4_staging/summarize.py) 20.000 yeniden örnekleme ve 20261212 tohumu kullanıyor. Özet dizileri ortalama ile %2,5 ve %97,5 yüzdelikleridir. Farklarda aynı kimlikler eşlendi. Aile kimlikleri olmadığı için kayıt düzeyinde örnekleme yapıldı. İlişkili örnekler aralıkları daraltabilir. Çoklu karşılaştırma düzeltmesi uygulanmadı.

Öncelik, v4’ten iki bağımsız Türkçe okura tabakalı örneklem sunmak ve yeni arama adaylarını puanlardan bağımsız inceletmek. Eski v3 etiketleme sayfası v3 metinlerini içeriyor. Bu sürüm için henüz insan hata oranı yok.

- V3 SHA-256 `59b531175b17d7eea6e92991a769cf5c7c6e86045617f806ee7bd5f847af6334`
- V4 SHA-256 `e3a35653e82df91d45aa2f5c629adb4cd4739d6fcb5c812db79f9f350e84dd5d`
- Eski kontrol SHA-256 `8b99f9f2f57930d469fc6d85a30d55c43769e61a6edee500c7d9aa395f045b0f`
