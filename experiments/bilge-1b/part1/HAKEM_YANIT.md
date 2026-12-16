# Hakem raporuna yanıt

Hakem raporu 4. sürüm için yazıldı. Sayfa numaraları 5. ve 6. sürüm için geçerli. 6. sürümde girişteki embedding tanımı hakem önerisiyle düzeltildi (s. 1, 2). Madde düzeyindeki veriler [`tablolar/`](tablolar) klasöründe.

**Durum:** ✅ karşılandı · 🟡 kısmen · ⬜ yapılmadı, nedeni yazıldı.

## Hakemin dört ana isteği

| İstek | Yanıt |
|---|---|
| nDCG sıralarla bağdaşmıyor | ✅ Hesap doğruymuş, açıklama eksikmiş. 39 query'de tek ilgili belge, 9 query'de birden çok ve dereceli ilgili belge var. Tek belgeli 39 query'de ortalama 0,953, hepsinde 0,951. s. 6, `retrieval.csv` |
| Rol ile sözcük sırasını ayır | ✅ 72 örnek yeniden bölündü (s. 13), 48 ailelik yeni deney yapıldı (s. 14) |
| İddiaları daralt | ✅ "Yok", "biliyor", "ezber değil" gibi cümleler test ve payda ile yeniden yazıldı. s. 25–31 |
| Veri ve çalıştırma sürümünü sabitle | ✅ Kod, veri, ham puanlar ve notebook açık depoda, `bilge-1b-part1-v6.1` etiketiyle. Ayarlar s. 5'te |

## 54 soru

| # | Durum | Yanıt |
|---|---|---|
| 1 | ✅ | Özetteki her iddia sayı ve paydayla yazıldı. s. 1 |
| 2 | 🟡 | "Cevaplamak" ile "aynı şeyi söylemek" ayrıldı, borç örneği üç cümleyle verildi (s. 2). Soru–cevap örneği aynı sayfada değil, s. 6'da |
| 3 | ✅ | Farkların nedeninin söylenemeyeceği açıkça yazıldı. s. 3 |
| 4 | 🟡 | Yeni deneyde fiil, ad ve aile kimlikleri var (`rol_deneyi.csv`). Eski 513 madde için olay ve şablon kimliği çıkarılmadı |
| 5 | 🟡 | Cevapları tek ekibin belirlediği ve uyumun ölçülmediği yazıldı (s. 4, 36). İkinci etiketleme insan gerektiriyor |
| 6 | ✅ | 26 beklentinin özeti s. 32'de, tam metinleri `BEKLENTI.md` ve `BEKLENTI_HAKEM.md` içinde. Sonradan kurulan açıklama s. 13'te belirtildi |
| 7 | ✅ | Revizyon, hassasiyet, kırpma, normalizasyon, kütüphaneler. s. 5 |
| 8 | ✅ | Dört modelin query ve STS yönergeleri olduğu gibi verildi. s. 5 |
| 9 | ✅ | Depo, veri özeti ve ham puanlar birbirine bağlı; sürüm `bilge-1b-part1-v6.1` etiketiyle sabitlendi. s. 1, 36 |
| 10 | ✅ | `retrieval.csv`: tam ve kısmi belgeler |
| 11 | ✅ | Aynı skorlar kullanılıyor. q10: doğru belge 2., tek ilgili belge, DCG 1,262, ideal 2, nDCG 0,631. İlk on `retrieval.csv` içinde |
| 12 | ✅ | `rapor/veri.py` dört model için nDCG'yi ham sıralardan yeniden hesaplayıp kayıtlı değerle karşılaştırıyor; tutmazsa hata veriyor |
| 13 | 🟡 | Tarih veya dönem geçen 11 query'de 2 hata, ötekilerde 37'de 3. Amaç ve durum ayrımı kodlanmadı. s. 8 |
| 14 | ✅ | Türkçe küçük harf, noktalama yok, kök işlemi yok, k1 = 1,5, b = 0,75. s. 7; kod `rapor/veri.py`, `bm25()` |
| 15 | ⬜ | Yeniden sıralama denenmedi; öneri ölçülmemiş olarak yazıldı. s. 8 |
| 16 | ✅ | Ölçümün iki aday arasında tercih olduğu yazıldı. s. 9 |
| 17 | ✅ | Yuvarlamadan, float32 ile. Dört modelin 386'şar kararında eşitlik yok. s. 5 |
| 18 | 🟡 | Bütün marjlar `triplet.csv` içinde. Raporda rol ve öteki zor örneklerin ortanca marjı var (s. 16); alt tür çeyrekleri yok |
| 19 | ✅ | Rol ve çatı türleri (16) + tf97, tf100, tf102, tf103. `triplet.csv`, `rol_grubu` |
| 20 | ✅ | Üç harflik parçaların Dice oranı, Türkçe küçük harfle; noktalama korunuyor (`analiz_ek.py`, `harf()`). İki adayın puanı `triplet.csv` içinde |
| 21 | ✅ | s. 13 ve 14 |
| 22 | ✅ | 80 karşıtlık yönü + zor üçlülerin 16 olumsuzluk ve zıt anlam örneği. `karsitlik.csv`, `triplet.csv` |
| 23 | ✅ | Ortanca marjlar: Bilge 0,019, YTÜ 0,005, BGE 0,003, Qwen −0,003. Yanlış: 6, 8, 9, 13. Toplu dağılım yerine marj kullanılması gerektiği yazıldı. s. 16 |
| 24 | ⬜ | Eşik seçimi yapılmadı; tek eşiğin neden önerilmediği anlatıldı. s. 16 |
| 25 | ✅ | Beş hatanın iki adayı ve puanları. s. 19 |
| 26 | 🟡 | Adaylarda tamlamanın da değiştiği yazıldı, örnek değiştirildi (s. 17, 19). Madde madde dönüşüm türü kodlanmadı |
| 27 | ⬜ | Çoğuldan tekile yön için yeni soru gerekiyor. Part 2'ye bırakıldı |
| 28 | 🟡 | Tür ve marjlar `karsitlik.csv` içinde; dört çift olumsuzluk var. Raporda ayrı tablo yok |
| 29 | ✅ | Aynı sayıda harf değiştirildi, 20 deneme. s. 20 |
| 30 | 🟡 | Temiz ve iki bozuk biçim karşılaştırıldı. Otomatik düzeltici denenmedi. s. 20 |
| 31 | 🟡 | Birim uzunluk, sonra işlem; 379 − 3 = 376 aday (s. 22). İlk beşi gösteren tek bir işlenmiş örnek verilmedi |
| 32 | 🟡 | Yalnız son sözcük kontrolü eklendi: 44'e karşı 20 (s. 23). Doğrudan ilişki sorusu sorulmadı |
| 33 | ⬜ | Alternatif doğru cevaplar insan onayı gerektiriyor. Sınır olarak yazıldı. s. 22 |
| 34 | ✅ | Fark vektörlerinin ikili kosinüs ortalaması; öz eşleşme yok; rastgelelik yok, on bir kaydırmanın tamamı. s. 26 |
| 35 | ✅ | a, b ve c çıkarılıyor. Kaynak çift değişince aday havuzu da değiştiği için sayı 11'in katı olmak zorunda değil |
| 36 | 🟡 | Her çift sırayla çıkarıldı: altı ilişkide net kazancın işareti korunuyor, başkentte 5–18 (s. 25, `disarida()`). Yeni çiftlerle tekrar yapılmadı |
| 37 | ⬜ | İnsan gerektiriyor. Sınır olarak yazıldı. s. 27, 36 |
| 38 | 🟡 | "Aynı sözcükleri taşıyan cümle" diye düzeltildi; çeldirici türü kodlanmadı. s. 21, 27 |
| 39 | ⬜ | İki bağlamlı deyim testi yapılmadı; doğru test olarak önerildi. s. 27 |
| 40 | 🟡 | Koşul örneğinde eşdeğerlik ile çelişki ayrıldı (s. 28). 42 madde tek tek sınıflandırılmadı |
| 41 | ✅ | 8 ilişki, iki yön, 48 aile. Ad sırası eşitken dört model de 0/48. s. 28 |
| 42 | ✅ | Kuralın bildiği 8'in hepsini Bilge de bildi. `ek_ucluler.csv` |
| 43 | ✅ | Kendisi, ters sırası ve ortak terim taşıyanlar yok. s. 29 |
| 44 | ✅ | Rakamlar çıkarılınca doğru toplam 81'de 5 kez ilk sırada, ortanca sıra 9 (s. 29). MRR 0,222; rastgele sıralamada yaklaşık 0,19 |
| 45 | ✅ | İki grupta da ortak terim yok, ikizler (4 + 4 gibi) iki gruptan da çıkarıldı. Ortalamalar 0,575 ve 0,583. s. 29 |
| 46 | ✅ | `sayilar.csv` |
| 47 | ✅ | Grafik kapsamı yazıldı. Bütün farklar ve çift sayıları `sayi_farklari.csv` içinde. s. 30 |
| 48 | 🟡 | Maddeler `ek_ucluler.csv` içinde. Yakın sayı testi 286 denemeyle yapıldı (s. 30). "En fazla" kararı sınanmadı |
| 49 | ✅ | s. 32 |
| 50 | ⬜ | Yönlendirme ölçülmedi; öneri olduğu yazıldı. s. 31 |
| 51 | 🟡 | Üç açık soru yazıldı. İkinci bölümün hipotez tablosu ayrı planda. s. 35 |
| 52 | ✅ | İki yönlü tam McNemar. s. 34 |
| 53 | ✅ | On beş test tek aile, Holm. Sonradan eklendiği yazıldı (s. 34). Ham ve düzeltilmiş p değerleri `mcnemar.csv` içinde |
| 54 | 🟡 | Kalıp paylaşımı sınır olarak yazıldı (s. 4, 36). Yeni deneyde fiile göre yeniden örnekleme yapıldı: sıra yanlışı desteklerken Bilge'nin başarı oranı için %95 aralık 0,17–0,42 |

## Sayfa 21'deki küçük düzeltmeler

Yapıldı: "5 yıl / 5 ay" birim olarak işaretlendi (s. 10), tf59 ay ve eş anlam olarak ayrıldı (s. 12), "deyimsel anlam" (s. 27), "101 sayı" (s. 30), sıfır kosinüs = dik (s. 26), hata tablosuna marj (s. 12), morfolojide doğru aday (s. 19), grafikte çift sayısı (s. 30), test adı (s. 34), yöntem kaynakları (s. 36).

## Bu turda kendi yorumlarımızda düzelttiklerimiz

- **Ters ilişki.** Hatayı ad sırasına bağlamıştık. Sırayı eşitleyen yeni test bunu çürüttü: model "önce", "uzun" gibi ilişki sözcüğünü koruyan cümleyi seçiyor. s. 28
- **Harf benzerliği.** 72 örnekteki örüntü, harf benzerliğini neden gibi gösteriyordu. Rol deneyinde ise doğru cümle 48 ailenin 47'sinde harfçe daha benzer, Bilge yine de 14'te kalıyor. s. 14
- **Sayı büyüklüğü.** 4. sürüm "uzay büyüklükten çok ortak rakamı izliyor" diyordu. Eşlenmiş karşılaştırma rakamla yazınca zayıf bir büyüklük izi gösterdi. s. 30
