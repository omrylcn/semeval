# Part 1 · Bilge-embedding-1B Türkçeyi ne kadar iyi anlıyor?

Makalenin birinci bölümünün verisi, kodu ve sonuçları. Amaç modelleri sıralamak değil, bir embedding modelinin Türkçede nasıl davrandığını görmek.

**Rapor:** [Bilge-V1-Bolum-1.pdf](Bilge-V1-Bolum-1.pdf) (sürüm 6.1, 36 sayfa) · [Hakem raporuna yanıt](HAKEM_YANIT.md)

## Hızlı başlangıç

```bash
git clone https://github.com/omrylcn/semeval.git
cd semeval
python -m venv .venv && source .venv/bin/activate
pip install -e . jupyterlab
jupyter lab experiments/bilge-1b/part1/part1.ipynb
```

Notebook'un ilk bölümü **kayıtlı puanlarla** çalışır: model indirmez, ekran kartı istemez, bir dakikadan kısa sürer. Son hücresi istersen modelleri baştan çalıştırır.

## Modelleri baştan çalıştırmak

```bash
python experiments/bilge-1b/part1/calistir.py --model bge-m3             # tek model
python experiments/bilge-1b/part1/calistir.py                            # dört model
python experiments/bilge-1b/part1/calistir.py --cihaz cpu --yigin 4      # ekran kartı yoksa
python experiments/bilge-1b/part1/hakem_deneyleri.py
python experiments/bilge-1b/part1/hakem_deneyleri.py --fp32 --cihaz cpu
python experiments/bilge-1b/part1/hakem_deneyleri2.py
```

Her model 1,2–2,5 GB iner. En büyüğü Bilge, yaklaşık 3 GB ekran kartı belleği kullanıyor. Her koşu modelin sürümünü, yönergesini, sayı hassasiyetini, paket sürümlerini ve veri dosyasının özetini de kaydeder. Bilge'nin kendi model kodunu çalıştırması gerekir (`trust_remote_code`).

## Veri

| Dosya | İçerik |
|---|---|
| [`../../../data/test_data_v4_1.json`](../../../data/test_data_v4_1.json) | Ana sorular: 48 retrieval, 160 triplet, 120 dilsel dayanıklılık, 79 analogy |
| [`veri/bilgi_mantik_v1.json`](veri/bilgi_mantik_v1.json) | 4. görevin ekleri: deyim, mecaz, ölçü, mantık ve 8 ilişki × 12 sözcük çifti |
| [`../../../data/`](../../../data) | Ana soruların önceki sürümleri ve veri kartları |

Sorular bu çalışma için yazıldı; finans bültenlerindeki şirket ve rakamlar kurgu. Farklı etiketleyicilerin uyumu ölçülmedi.

## Dosyalar

| Dosya | Görevi |
|---|---|
| `part1.ipynb` | Sonuçları adım adım yeniden hesaplar ve çizer |
| `calistir.py` | Modelleri çalıştırır, `sonuc/` klasörüne yazar |
| `analiz_ek.py` | İlişki, deyim, mantık ve sayı sonuçları |
| `rapor/veri.py` | Bölümdeki ana sayılar |
| `rapor/build.py` | Raporu HTML ve PDF olarak üretir. Google Chrome gerekir |
| `hakem_deneyleri.py`, `hakem_deneyleri2.py` | Hakem incelemesinden sonra eklenen deneyler: rol × ad sırası, ters ilişki, bozuk yazılmış query, analogy kontrolü |
| `tablolar.py`, `tablolar/` | Bütün kararların madde madde CSV dökümü |
| `veri_yaz.py` | 4. görev eklerinin kaynağı |
| `BEKLENTI.md`, `BEKLENTI_HAKEM.md`, `kilit.sha256` | Ölçümden önce yazılan beklentiler ve dosya özetleri |

## Beklentiler ve sonuç (Bilge)

| Ölçüm | Beklenti | Sonuç | |
|---|---|---|---|
| İlişki vektörünün katkısı | Çoğul ve geçmişte açık | Geçmişte 110 → 132. Çoğulda 132 → 132, yardıma gerek yok | Tutmadı |
| Aynı ilişkinin okları | Hepsinde daha paralel | Zıt anlamda fark yok | Tutmadı |
| Deyim | En az 18/24 | 12/24 | Tutmadı |
| Mecaz | En az 16/20 | 15/20 | Tutmadı |
| Ölçü ve oran | 10–14/20 | 15/20 | Tutmadı |
| Ters ilişki | En çok 6/12 | 1/12 | Tuttu |
| Çıkarım | 6–9/12 | 9/12 | Tuttu |
| Mantık | 9–13/18 | 11/18 | Tuttu |
| Toplama | En çok %30 | 0/81 | Tuttu |
| Yer değiştirme | Toplama ve çıkarmada yakın | 0,92 ve 0,85 | Tuttu |
| Yazı → rakam | En az %80 | 90/101 | Tuttu |
| Sayı büyüklüğü | Yazılış benzerliği de açıklar | Ortak rakam belirleyici | Tuttu |

## Tekrarlanabilirlik

Ana dört görev 12 ve 17 Aralık 2026'da çalıştırıldı. Dört modelde de hiçbir karar ve hiçbir sıra değişmedi. Farklı ekran kartı veya paket sürümünde puanların son basamakları oynayabilir.

## Lisans

Kod [MIT](../../../LICENSE), veri seti ve rapor [CC BY 4.0](../../../data/LICENSE.md). Ölçülen modeller kendi lisanslarına tabidir.
