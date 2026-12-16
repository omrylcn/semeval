# Hakem raporundan sonra eklenen deneyler: ölçümden önce yazılan beklentiler

17 Aralık 2026. Kod ve cümleler hazırlandıktan, modeller çalıştırılmadan önce yazıldı. Aksi belirtilmedikçe Bilge için.

Mevcut 72 zor üçlünün yeniden bölünmesi şunu gösterdi (bu bir gözlem, beklenti değil): rol farkı olan ve yanlış adayı yazılışça yakın 9 örnekte 3 doğru, yazılış avantajı olmayan 11 rol örneğinde 11 doğru, yazılış avantajlı 25 öteki örnekte 24 doğru.

| Ölçüm, 48 aile | Beklenti |
|---|---|
| A > D: ad sırası doğru adayı destekliyor | En az 46 |
| A > C: ad sırası aynı, rol farklı | En az 40 |
| B > D: ikisi de ters sırada, rol farklı | En az 34 |
| B > C: ad sırası yanlış adayı destekliyor | En çok 24 |
| Etkileşim (A − D) − (B − C) | Ortalaması pozitif, ailelerin en az 43'ünde pozitif |
| B > Z: aynı sıra düzeni, rol yerine zaman yanlış | B > C'den en az 12 aile fazla |
| Öteki üç model | B > C'de hepsi en çok 24 |

| Öteki kontroller | Beklenti |
|---|---|
| Türkçe karaktersiz query, temizde ilk sırada olan 43 query | En çok 5'i ilk sırayı kaybeder |
| Aynı sayıda rastgele harf hatası | Türkçe karaktersizden daha çok kayıp |
| 79 analogy, yalnız son sözcük | 44'ten belirgin az, en çok 30 |
| Bilge float32, dar marjlı 7 karar | En çok 1 karar değişir |

## İkinci kontrol turu (aynı gün, yukarıdaki sonuçlar görüldükten sonra, bu ölçümlerden önce)

| Ölçüm, Bilge | Beklenti |
|---|---|
| Ters ilişki, D > Y1 (ad sırası yanlışı destekliyor) /48 | En çok 12 |
| Ters ilişki, D > Y2 (ad sırası iki adayda aynı) /48 | 16–32, belirgin tercih yok |
| 20 rastgele harf denemesinde ortalama kayıp /43 | Türkçe karaktersiz yazımın kaybından (3) fazla, 20 denemenin en az 18'inde |
