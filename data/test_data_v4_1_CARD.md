# Türkçe embedding değerlendirmesi · v4.1

**Araştırma sorusu** — Türkçe metinleri vektöre dönüştüren bir model, aranan bilgiyi ne ölçüde buluyor, aynı anlamın farklı ifadelerini ne ölçüde yakın tutuyor ve anlamı değiştiren ayrımları ne ölçüde koruyor? Analoji, ayrıca sözcükler arasındaki ilişkinin vektör aritmetiğiyle taşınmasını inceliyor. Her görevin puanı ayrı okunmalı.

**Kullanım sınırı** — Sentetik bir geliştirme ve hata inceleme seti. Dört model aynı metinleri, adayları ve etiketleri kullanıyor. Önceki sürümlerin sonuçları ve etiketleri düzenleme sırasında biliniyordu. Yüzey kuralları geliştirme sırasında tekrar tekrar çalıştırıldı. Bu nedenle bağımsız bir test kümesi iddiası yok. V4.1 dosyası bu sürümün model koşularından önce sabitlendi. Koşulardan sonra model hatalarına göre kayıt seçilmedi.

Bir örneğin kolay olması veya dört modelin de yanılması tek başına değişiklik gerekçesi sayılmaz. Okur, anlamı, doğallığı, sorgunun yanıtlanabilirliğini ve etiketin savunulabilirliğini model puanlarını görmeden değerlendirmeli. Doğal ve doğru örnekler başarı oranına bakılmaksızın korunmalı.

[Veri](test_data_v4_1.json) · [Değişiklikler](v4_1_review/degisiklikler.tsv) · [34 etiketin gerekçesi](v4_1_review/kismi_etiketler.tsv) · [Etiketleme sayfası](v4_1_review/etiketleme.html) · [Öğe düzeyinde sonuçlar](../results/2026-12-12_sample_v4_1/summary.json)

## Denge değerlendirmesi

[İki veri setinin ortak ilkelerine](../docs/PLAN.md) göre v4.1, genel kullanım pilotudur. Dilsel teşhis çalışması ayrı planlanıyor. Aşağıdaki sayılar mevcut sürümü betimler. Yeni örnekler için kota oluşturmaz.

| Alan | Arama sorgusu | Kolay üçlü | Orta üçlü | Zor üçlü | Toplam üçlü |
|---|---:|---:|---:|---:|---:|
| Finans | 16 | 5 | 16 | 11 | 32 |
| Hukuk | 8 | 8 | 6 | 18 | 32 |
| Sağlık | 8 | 7 | 8 | 17 | 32 |
| Sosyal bilimler | 8 | 7 | 9 | 16 | 32 |
| Genel | 8 | 5 | 17 | 10 | 32 |
| Toplam | 48 | 32 | 56 | 72 | 160 |

- **Anlam üçlüleri.** Alan toplamları eşit. Dokuz zor alt türün her birinde sekiz örnek var. Hukukta 18/32, genelde 10/32 örnek zor. Alan puanlarının farkı kısmen zorluk dağılımından gelebilir. Dört model kolaylarda 32/32, orta düzeyde 55–56/56, zorlarda 50–64/72 aldı. İlk iki etiketin farkı bu modellerin sonuçlarında küçük. Kolay kontrolleri korumak yararlı.
- **Arama ve üslup.** Aramada finansın ağırlığı üçte bir. Kısa arama (q16), gündelik soru (q13) ve bağlamlı hesap sorusu (q46) var. Üslup etiketi ve gerçek kullanıcı dağılımı olmadığından temsil gücü kesinleşmedi. Finans sorgularında tarihli bültenlerin yoğunluğu alan ile soru biçimini birlikte değiştiriyor.
- **Dilsel kapsam.** Biçimbilimde iyelik ve çoğul uyumu altışar, zarf-fiil ve karşılaştırma birer örnekle temsil ediliyor. Karşıtlıkta zıt sözcük 13, olumsuzluk eki 9 ailede geçiyor. Alt türler tek tek genelleme için sınırlı. Yazımda sabit eşik yalnızca ön bilgi veriyor.
- **Analoji.** 40 genel Türkçe ve 39 finans örneği var. Diğer alanlara ilişkin ayrı sonuç çıkarılamaz. Analoji ikincil görev olarak okunmalı.
- **İnsan okuması.** tf65’te kimin borç verdiği açık bir rol ayrımı. tf146’da “gecekondulaşmayı hızlandırdı” ifadesinin “gecekonduların daha hızlı inşa edilmesine yol açtı” ile eşdeğerliği tartışılabilir. Yerleşimin yaygınlaşması ile tekil yapıların inşa hızı farklı okunabilir. Bu kaydı ikinci okumada özellikle incele. Sabit sürümde etiket değiştirilmedi.

## Kapsam ve düzeltmeler

V4 korundu. 48 sorgu, 160 anlam üçlüsü, 120 dil örneği, 79 analoji ve 305 belge var. 407 görev kaydının 175’inde ve 12 belgede en az bir alan değişti. Bu 187 kimliğin 135’inde önceden var olan metin değişti. Kalanlarda etiket, kategori veya yeni alan farkı var.

[İkinci okumada](../docs/v4/ikinci_okuma/README.md) düzeltme kararı verilen 13 kaydın tamamı işlendi.

- **Arama** — q3’te “örnek bülten” kaldırıldı. q11’in ülke ve konu kapsamı açıklaştırıldı. q30 ve q35’te sorulan olguyu açıklamayan yakın konular ayrıldı.
- **Anlam** — tf70’te büyüklük ilişkisi, tf72’de eylemin yönü ve iyelik, tf136’da eşiğin aşılması, tf146’da neden-sonuç ilişkisi korundu. Toplam 16 üçlüde metin değişti. 32 kolay, 56 orta ve 72 zor örnek var.
- **Analoji** — a5, a6, a9 ve a33 sıfat karşıtlığına taşındı. a17’de alıcı → satıcı ilişkisi borçlu → alacaklı ile eşlendi. Ayrıca a44 ve a45’te -lik ekinin nesne ve soyut kavram işlevleri ayrıldı.

### Arama

31 sorgu yeniden yazıldı. Dönemin yanıtı belirlediği dokuz finans sorgusunda tarih korundu. Mevcut dokuz belge aynı konunun başka dönemini anlatacak şekilde değiştirildi. c2, c35 ve c41’de açıklık ve sorguyla örtüşme gözden geçirildi. Finans bültenleri kurgusal. Sorgular gerçek arama günlüklerinden alınmadı. Metinler alan uzmanı doğrulamasından geçmedi.

Doğrudan yanıt 2, sorunun bir bölümünü karşılayan yanıt 1, yalnız konuyu paylaşan veya başka koşula ait belge 0 puan alıyor. V4’teki 14 kısmi ilişkiden 8’i korundu, q11/c146 tam yanıt oldu. q19/c69, q29/c97, q30/c100, q35/c107 ve q35/c110 çeldiriciye taşındı. V3’ten çıkarılan 20 ilişki sıfırda kaldı. q18/c67, q24/c83 ve q26/c89’da yardımcı bağlamın yeterliliği ikinci okuma için özellikle önemli.

56 tam, 8 kısmi ve 274 açık çeldirici ilişkisi var. Sıralama 305 belgenin tamamında yapılıyor. nDCG@10 doğrusal kazanç kullanıyor. Etiketsiz eşleşmeler hesapta sıfır alıyor. Olası 14.640 eşleşmenin tümü insan tarafından incelenmedi.

### Dilsel dayanıklılık

Biçimbilimde 40 kaynak için anlamı koruyan ve değiştiren iki adayın kosinüs benzerlikleri karşılaştırılıyor. Karşıtlıkta 40 ailede iki kaynak cümle aynı iki adaya karşı puanlanıyor. Örneğin n22’de “boş koltuk var” ve “boş koltuk yok” için adaylar “boş koltuk mevcut” ve “boş koltuk bulunmuyor”. Doğru adayın benzerliği kesin olarak yüksek olmalı. Eşitlik başarısızlık sayılıyor. Aile puanı için iki yönün de doğru olması gerekiyor. 80 kararın bağımsız gözlem sayısı 40 aileyi aşmıyor.

Ayna düzeni karşıtlıkta adayların iki yönde yer değiştirmesiyle sağlandı. Her değişiklik tek sözcükle sınırlanmadı. Biçimbilimde bazı çeldiriciler sözcük veya zaman bilgisi de değiştiriyor. Bu görevler tek bir ekin nedensel etkisini izole etmiyor. Karşıtlık bölümünde olumsuzluk eki yanında zıt sözcükler ve gereklilik de var.

Yazımda dokuz metin düzeltildi. Tek ve toplu değişiklikler işaretlendi. 40 yazım çifti için eski sabit eşik korunuyor. Önceki sürümlerle uyum için mutlak eşik sonuçları JSON’da duruyor. Biçimbilim ve karşıtlıkta esas alan `metrics.relative` altındaki `family_accuracy`. Eski olumsuzluk puanının sıfır olması anlam ayrımının sıfır olduğunu göstermiyor.

### Analoji

257 özgün terime 122 yakın biçim eklendi. Tüm modeller aynı 379 sözcüğü kullanıyor. Her soruda üç girdi çıkarılıyor ve a − b + c vektörüne göre 376 aday sıralanıyor. Tek hedef sözcük puanlanıyor. Eşdeğer başka yanıtlar olabileceği için okuma sayfası serbest yanıt alıyor. Yalnız üçüncü sözcüğün yazılışını kullanan kuralın 20 biçimbilim analojisinde ilk beşe girdiği örnek sayısı 20’den 12’ye indi. Bu, yazılışın hâlâ bilgi taşıdığını gösteriyor.

## Kontroller

[Mevcut eşikler](v2_staging/check_cues.py) değişmedi. [Yeni betik](v4_1_staging/check_cues.py) aynı kuralları üç grupta ayrı çalıştırıyor. [Çıktı](../results/2026-12-12_sample_v4_1/checks.txt) tüm kontrollerin geçtiğini gösteriyor.

| Grup | Öğrenen yüzey kontrolü | Üst sınır |
| --- | ---: | ---: |
| Zor üçlü | %61,72 | %61,79 |
| Biçimbilim | %64,00 | %65,81 |
| Karşıtlık | %58,69 | %61,18 |

Zor üçlü sonucu sınıra çok yakın. Eşiklerin geçilmesi yüzey ipuçlarının yokluğunu kanıtlamıyor. Karşıtlık yönleri aynı doğrulama grubunda tutulduğunda sonuç %59,25. “Karakter açısından daha uzak olanı seç” kuralı özgün karşıtı tek yeniden yazımla yarıştıran eski deneyde 80/80, eski iki yeniden yazımda 34/80, v4.1’de 30/80 aldı. Ters kural v4.1’de 50/80 alıyor.

BM25 nDCG@10 için sürümler arasında en az 0,05 mutlak artışta uyarı ekledim. Bu eşik inceleme amaçlı bir tercih. Yükselişin kendisi hata veya kayıt silme gerekçesi sayılmaz. [V3 → v4](../results/2026-12-12_sample_v4_1/drift_v3_v4.txt) geçişinde 0,4484 → 0,5581 uyarı verdi. V4 → v4.1 geçişinde önce yalnız sorguları değiştirince 0,5244, ardından etiketleri değiştirince 0,5310, belgeleri de değiştirince 0,5250 çıktı. Bu ayrıştırma uygulama sırasına bağlı.

## Sabit sürümün sonuçları

[Model profilleri](../configs/models.yaml) ile CUDA üzerinde ölçüldü. BGE-M3, YTÜ ve Qwen için CPU tekrarları da aynı özet değerleri verdi. Ham JSON dosyalarındaki süreler hız kıyası için kullanılmamalı.

| Model | nDCG@10 | İlk sırada tam yanıt /48 | Zor /72 | Biçimbilim /40 | Karşıtlık aile /40 | Karşıtlık yön /80 | Analoji MRR | Ek analojisi ilk sıra /20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bilge 1B | 0,951 | 43 | 64 | 35 | 40 | 80 | 0,687 | 15 |
| YTÜ Cosmos E5 | 0,908 | 38 | 60 | 37 | 39 | 79 | 0,538 | 11 |
| BGE-M3 | 0,905 | 38 | 58 | 38 | 38 | 78 | 0,415 | 10 |
| Qwen3 0.6B | 0,769 | 28 | 50 | 34 | 33 | 73 | 0,276 | 8 |

Ortak hatalar arasında q10’da yanlış çeyrek, q21’de tanı eşiği ile tedavi hedefinin karışması, tf65’te borç veren taraf, tf78’de edilgen çatı, tf90’da olay sırası, tf97’de ödemek ve ödetmek ayrımı var. Bu kayıtların etiketleri model sonuçlarına göre değiştirilmedi. Örnek sayısı ve sürümler arasındaki değişiklikler kesin model sıralaması veya performans artışı iddialarını desteklemiyor.

## Okuma ve yeniden üretim

[Çevrimdışı sayfa](v4_1_review/etiketleme.html) 543 değerlendirme içeriyor. 144 sorgu-belge çifti, 160 anlam üçlüsü, 40 biçimbilim, 80 karşıtlık yönü, 40 yazım ve 79 analoji sunuyor. Yalnız HTML dosyasını okurla paylaş. Yanıtlar tarayıcıda saklanıyor ve JSON olarak indirilebiliyor. [Anahtar](v4_1_review/anahtar.json) ve gerekçeler değerlendirmeden ayrı tutulmalı. Bağımsız insan okuması henüz yapılmadı.

Depo kökünde, kurulu yerel modellerle aşağıdaki komutlar kullanılabilir.

```bash
tmp=$(mktemp -d)
.venv/bin/python -I data/v4_1_staging/build.py "$tmp/rebuilt.json"
cmp "$tmp/rebuilt.json" data/test_data_v4_1.json
.venv/bin/semeval validate data/test_data_v4_1.json --strict
.venv/bin/python -I data/v4_1_staging/check_cues.py data/test_data_v4_1.json data/test_data_v4.json
.venv/bin/python -I data/v4_1_review/build.py
export SEMEVAL_MODEL__BATCH_SIZE=8
for model in bilge-1b ytu-cosmos-e5-large bge-m3 qwen3-emb-0.6b
do
  .venv/bin/semeval eval --model "$model" --device cuda --data data/test_data_v4_1.json --output "$tmp/runs"
done
.venv/bin/python -I data/v4_1_staging/summarize.py "$tmp/runs" "$tmp/archive"
```

V4.1 SHA-256 `6083dbdfa89f39296d1fbad426829a7d82a5a7694a1339112ac637d4b1d88ab4`
