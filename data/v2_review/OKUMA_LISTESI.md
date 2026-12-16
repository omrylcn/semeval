# Okuma listesi: test_data_v2.json (sürüm 2.1)

Bu liste, setin bir dil modeli tarafından yazılmış olmasından doğan riskleri yakalamak için hazırlandı. Her görevden rastgele ama dengeli seçilmiş öğeler var: toplam 94 öğe (25 triplet, 24 robustness çifti, 25 analoji, 20 retrieval sorgusu).

## Nasıl işaretlenir

Her öğenin altındaki kutulardan uygun olanı `[ ]` yerine `[x]` yaparak işaretle. Birden fazla kutu işaretlenebilir. Gerekirse `Not:` satırına kısa bir açıklama yaz.

- **Doğru:** Öğe sorunsuz.
- **Yanlış:** Cevap yanlış ya da tartışmalı (örneğin "aynı anlam" denen cümle aslında farklı, etiket hatalı, analoji ters).
- **Yapay:** Bir Türkçe konuşan böyle yazmaz ya da konuşmaz; çeviri gibi, ders kitabı gibi ya da kalıp gibi duruyor.

Her öğenin kimliği (`tf57`, `q12` gibi) başlıkta yazıyor; düzeltme yaparken bunu kullanacağım.

## 1. Triplet (25 öğe)

Her öğede bir **çapa** cümle, onunla **aynı anlamda** olması gereken bir cümle ve **farklı anlamda** olması gereken bir cümle var. Kontrol et: "aynı anlam" gerçekten aynı mı (bilgi eklemiyor, eksiltmiyor, yönü değiştirmiyor mu)? "Farklı anlam" tartışmasız farklı mı? Cümleler doğal mı?

### tf97 (zor, ek)

- Çapa: Banka, haksız kesilen hesap işletim ücretini müşteriye ödedi.
- Aynı anlam: Banka, haksız kesilen hesap işletim ücretini müşteriye geri ödedi.
- Farklı anlam: Banka, haksız kesilen hesap işletim ücretini müşteriye ödetti.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf85 (zor, niceleyici)

- Çapa: Evde hepimiz grip aşısı olduk.
- Aynı anlam: Ailecek grip aşısı yaptırdık.
- Farklı anlam: Evde birkaçımız grip aşısı olduk.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf41 (zor, olumsuzluk)

- Çapa: Hemogram ve CRP sonuçlarında enfeksiyon bulgusu var.
- Aynı anlam: Kan tahlilleri hastada enfeksiyona işaret ediyor.
- Farklı anlam: Hemogram ve CRP sonuçlarında herhangi bir enfeksiyon bulgusu yok.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf67 (zor, rol)

- Çapa: Öğrenciler dönem sonunda öğretmenlerini değerlendirdi.
- Aynı anlam: Dönem sonunda öğretmenlerini öğrenciler değerlendirdi.
- Farklı anlam: Öğretmenler dönem sonunda öğrencilerini değerlendirdi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf54 (zor, sayı)

- Çapa: Sanık 5 yıl hapis cezasına çarptırıldı.
- Aynı anlam: Sanık 5 yıl hapis cezasına mahkûm oldu.
- Farklı anlam: Sanık 5 ay hapis cezasına çarptırıldı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf63 (zor, tarih)

- Çapa: Kontrol randevunuz 12 Mayıs'ta, saat 10.30'da.
- Aynı anlam: Kontrol randevunuz 12 Mayıs günü, saat 10.30'da.
- Farklı anlam: Kontrol randevunuz 12 Temmuz'da, saat 10.30'da.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf95 (zor, zaman)

- Çapa: Film bu akşam ana haber bülteninden sonra yayınlanacak.
- Aynı anlam: Bu akşam ana haber bülteninden sonra film yayınlanacak.
- Farklı anlam: Film bu akşam ana haber bülteninden önce yayınlanacak.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf107 (zor, zıtlık)

- Çapa: Kırsaldan kente göç son on yılda hızlandı.
- Aynı anlam: Kırsaldan kente göç son on yılda hız kazandı.
- Farklı anlam: Kırsaldan kente göç son on yılda yavaşladı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf72 (zor, çatı)

- Çapa: Eski genel müdürün şirketi 3 milyon lira dolandırdığı ortaya çıktı.
- Aynı anlam: Şirketin eski genel müdür tarafından 3 milyon lira dolandırıldığı ortaya çıktı.
- Farklı anlam: Eski genel müdürün şirket tarafından 3 milyon lira dolandırıldığı ortaya çıktı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf84 (zor, niceleyici)

- Çapa: Sis nedeniyle uçuşların tamamı iptal edildi.
- Aynı anlam: Sis yüzünden tek bir sefer bile yapılamadı.
- Farklı anlam: Sis nedeniyle uçuşların bir kısmı iptal edildi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf46 (zor, olumsuzluk)

- Çapa: Bu aşı gebelikte önerilen aşılar arasında.
- Aynı anlam: Hamilelere önerilen aşılardan biri de bu.
- Farklı anlam: Bu aşı gebelikte önerilen aşılar arasında değil.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf48 (zor, sayı)

- Çapa: Banka ihtiyaç kredilerinde azami vadeyi 36 aya çıkardı.
- Aynı anlam: İhtiyaç kredilerinde artık 36 aya kadar vade sunuluyor.
- Farklı anlam: Banka, ihtiyaç kredilerinde azami vadeyi iki yılla sınırladı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tg4 (orta, genel)

- Çapa: Arabam bozuldu, tamirciye götürmem lazım.
- Aynı anlam: Aracımı servise götürmeliyim, arızalı.
- Farklı anlam: Yeni bir araba almayı düşünüyorum.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf152 (orta, sosyal_bilimler)

- Çapa: Sosyal medya, siyasi kutuplaşmayı derinleştiriyor.
- Aynı anlam: Twitter, Facebook gibi platformlar siyasi kamplar arasındaki ayrışmayı keskinleştiriyor.
- Farklı anlam: Partiler bu seçimde kampanya bütçelerinin büyük kısmını sosyal medya reklamlarına ayırdı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf10 (orta, finans)

- Çapa: Dolar/TL kuru yükseldi.
- Aynı anlam: Türk lirası dolar karşısında değer kaybetti.
- Farklı anlam: Döviz bürolarında alım satım hacmi arttı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tg14 (orta, genel)

- Çapa: Çok mutluyum bugün.
- Aynı anlam: Bugün kendimi çok iyi hissediyorum.
- Farklı anlam: Dün üzgündüm.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf1 (orta, finans)

- Çapa: TÜFE bu ay yüzde 3 arttı.
- Aynı anlam: Tüketici fiyat endeksi aylık bazda %3 yükseldi.
- Farklı anlam: ÜFE verileri açıklandı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf136 (orta, sağlık)

- Çapa: Hastanede yatak doluluk oranı yüzde 90'ı aştı.
- Aynı anlam: Hastanedeki yatakların onda dokuzundan fazlası şu an dolu.
- Farklı anlam: Hastanede 24 yataklı yeni yoğun bakım ünitesi hizmete açıldı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tg17 (orta, sosyal_bilimler)

- Çapa: Cumhuriyet 1923 yılında ilan edildi.
- Aynı anlam: Türkiye Cumhuriyeti 1923'te kuruldu.
- Farklı anlam: Atatürk 1881 yılında doğdu.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf150 (orta, sosyal_bilimler)

- Çapa: Kadınların işgücüne katılım oranı son on yılda arttı.
- Aynı anlam: Çalışan ya da iş arayan kadınların oranı geçtiğimiz on yılda yükseldi.
- Farklı anlam: Kadın girişimcilere yönelik yeni bir hibe programının başvuruları başladı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf132 (kolay, sağlık)

- Çapa: Polen mevsiminde alerjim azıyor.
- Aynı anlam: Çiçek tozlarının arttığı dönemde alerjim şiddetleniyor.
- Farklı anlam: Bu yaz tatil için Ege kıyılarında küçük bir pansiyon ayırttık.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf119 (kolay, hukuk)

- Çapa: Şüpheli, gözaltı süresi dolunca serbest bırakıldı.
- Aynı anlam: Gözaltında tutulabileceği süre bittiği için şüpheli salıverildi.
- Farklı anlam: Mahalledeki fırın artık sabah altıda açılıyor, ilk ekmek yedide çıkıyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf143 (kolay, sosyal_bilimler)

- Çapa: Sosyologlara göre geniş aile yerini giderek çekirdek aileye bırakıyor.
- Aynı anlam: Toplumbilimciler, birkaç kuşağın bir arada yaşadığı ailelerin yerini anne, baba ve çocuklardan oluşan hanelerin aldığını söylüyor.
- Farklı anlam: Futbol federasyonu yeni sezonun fikstürünü açıkladı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf128 (kolay, sağlık)

- Çapa: Dişlerimi fırçalarken diş etlerim kanıyor.
- Aynı anlam: Fırçalama sırasında diş etimden kan geliyor.
- Farklı anlam: Göz numaram yine arttı, gözlüğümü yeniletmem gerekiyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### tf140 (kolay, sosyal_bilimler)

- Çapa: Nüfus yaşlandıkça sosyal hizmetlere olan talep artıyor.
- Aynı anlam: Yaşlı nüfusun büyümesi, bakım ve destek hizmetlerine ihtiyacı çoğaltıyor.
- Farklı anlam: Kentsel dönüşüm projelerinde mahalle sakinlerinin görüşü yeterince alınmıyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

## 2. Dilsel dayanıklılık (24 öğe)

**Morfoloji:** iki cümle arasındaki ek değişikliği anlamı korumalı. **Yazım hatası:** ikinci cümle, birincinin gerçek bir kullanıcının yapabileceği türden hatalı yazımı olmalı. **Olumsuzluk:** ikinci cümle birincinin anlamını tersine çevirmeli ya da onunla çelişmeli.

### m22 (Morfoloji, ilgi)

- 1: Mahkeme kararı geçen hafta taraflara tebliğ edildi.
- 2: Mahkemenin kararı geçen hafta taraflara tebliğ edildi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m24 (Morfoloji, ilgi)

- 1: Köy nüfusu son yirmi yılda yarı yarıya azaldı.
- 2: Köyün nüfusu son yirmi yılda yarı yarıya azaldı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m32 (Morfoloji, soru_eki)

- 1: Doktorum yazdı ama bu ilacı aç karnına mı almalıyım?
- 2: Doktorum yazdı ama bu ilacı aç karnına almalı mıyım?

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m4 (Morfoloji, hal_eki)

- 1: Kredi kartı borcumu bankanın şubesinden ödedim.
- 2: Kredi kartı borcumu bankanın şubesinde ödedim.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m21 (Morfoloji, hal_eki)

- 1: Akşam annemle telefonda uzun uzun konuştum.
- 2: Akşam annemle telefonla uzun uzun konuştum.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m5 (Morfoloji, hal_eki)

- 1: Bu yıl borsada epey para kaybettim.
- 2: Bu yıl borsadan epey para kaybettim.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m18 (Morfoloji, hal_eki)

- 1: Avukat dün mahkemeye dilekçe sundu ve ek süre istedi.
- 2: Avukat dün mahkemeye dilekçeyi sundu ve ek süre istedi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### m33 (Morfoloji, soru_eki)

- 1: Vadeli hesabı erken bozarsam faizin tamamı mı yanar?
- 2: Vadeli hesabı erken bozarsam faizin tamamı yanar mı?

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t31 (Yazım hatası, türkçe_ses)

- 1: Telefonumun şarjı bitti, herhalde akşama kadar ulaşamazsın.
- 2: Telefonumun şarzı bitti, heralde akşama kadar ulaşamazsın.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t11 (Yazım hatası, türkçe_karakter)

- 1: Kıdem tazminatı hesaplanırken brüt maaş mı esas alınıyor, net mi?
- 2: Kidem tazminati hesaplanirken brut maas mi esas aliniyor, net mi?

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t38 (Yazım hatası, büyük_küçük)

- 1: İŞ SÖZLEŞMESİNİN FESHİNDE İHBAR SÜRESİ NASIL HESAPLANIR?
- 2: IŞ SÖZLEŞMESININ FESHINDE IHBAR SÜRESI NASIL HESAPLANIR?

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t21 (Yazım hatası, eksik_harf)

- 1: Bu akşamki konser yağmur nedeniyle ertelendi.
- 2: Bu akşamki konser yağmur nedeniyle ertelndi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t3 (Yazım hatası, türkçe_karakter)

- 1: Yatırım fonlarında getiri bu yıl düşük kaldı.
- 2: Yatirim fonlarinda getiri bu yil dusuk kaldi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t25 (Yazım hatası, harf_değişimi)

- 1: Sosyologlar bu değişimi bireyselleşmenin bir sonucu olarak yorumluyor.
- 2: Sosyologlar bu değişimi bireyselleşmenin bir sonucu olraak yorumluyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t36 (Yazım hatası, bitişik_ayrı)

- 1: Faiz kararı bugün açıklanacak mı, yoksa toplantı ertelendi mi?
- 2: Faiz kararı bugün açıklanacakmı, yoksa toplantı ertelendimi?

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### t41 (Yazım hatası, büyük_küçük)

- 1: Bu yıl İzmir'deki konut fiyatları hızla yükseldi.
- 2: Bu yıl Izmir'deki konut fiyatları hızla yükseldi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n27 (Olumsuzluk, çift_olumsuzluk)

- 1: Uzmanlara göre gençlerin siyasete ilgisiz olduğu iddiası temelsiz değil.
- 2: Uzmanlara göre gençlerin siyasete ilgisiz olduğu iddiası temelsiz.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n5 (Olumsuzluk, zıt_kelime)

- 1: Dolar bu hafta TL karşısında güçlendi.
- 2: Dolar bu hafta TL karşısında zayıfladı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n25 (Olumsuzluk, çift_olumsuzluk)

- 1: Duruşmadaki deliller incelendiğinde sanığın suçsuz olmadığı anlaşıldı.
- 2: Duruşmadaki deliller incelendiğinde sanığın suçsuz olduğu anlaşıldı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n35 (Olumsuzluk, bağlaç)

- 1: Geçen hafta hem faiz hem de döviz kuru yükseldi.
- 2: Geçen hafta ne faiz ne de döviz kuru yükseldi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n31 (Olumsuzluk, niceleyici)

- 1: Klinik çalışmaya katılan hastaların tamamında ateş düştü.
- 2: Klinik çalışmaya katılan hastaların hiçbirinde ateş düşmedi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n7 (Olumsuzluk, zıt_kelime)

- 1: Bankalar konut kredisi faizini bu ay artırdı.
- 2: Bankalar konut kredisi faizini bu ay azalttı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n39 (Olumsuzluk, bağlaç)

- 1: Katılımcılar hem eğitim hem de gelir düzeyi bakımından benzerdi.
- 2: Katılımcılar ne eğitim ne de gelir düzeyi bakımından benzerdi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### n32 (Olumsuzluk, niceleyici)

- 1: Görüşülen öğretmenlerin hepsi yeni müfredatı destekliyor.
- 2: Görüşülen öğretmenlerin hiçbiri yeni müfredatı desteklemiyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

## 3. Analoji (25 öğe)

Her satır "**a**, **b** için neyse, **d** de **c** için odur" biçiminde okunur (formül: a - b + c ≈ d). Kontrol et: ilişki doğru mu, yön doğru mu, cevap tek ve tartışmasız mı, kelimeler yaygın mı?

### a79 (morfoloji_li, finansal)

- **faizli**, **faiz** için neyse; **vadeli** de **vade** için odur.
- Formül: faizli - faiz + vade = vadeli

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a75 (morfoloji_olumsuzluk, finansal)

- **yükselmedi**, **yükseldi** için neyse; **düşmedi** de **düştü** için odur.
- Formül: yükselmedi - yükseldi + düştü = düşmedi

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a48 (morfoloji_siz, genel_turkce)

- **evsiz**, **ev** için neyse; **işsiz** de **iş** için odur.
- Formül: evsiz - ev + iş = işsiz

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a76 (morfoloji_ci, finansal)

- **bankacı**, **banka** için neyse; **borsacı** de **borsa** için odur.
- Formül: bankacı - banka + borsa = borsacı

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a44 (morfoloji_lik, genel_turkce)

- **kulaklık**, **kulak** için neyse; **gözlük** de **göz** için odur.
- Formül: kulaklık - kulak + göz = gözlük

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a49 (morfoloji_ce, genel_turkce)

- **Türkçe**, **Türk** için neyse; **Almanca** de **Alman** için odur.
- Formül: Türkçe - Türk + Alman = Almanca

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a42 (morfoloji_yönelme_hali, genel_turkce)

- **eve**, **ev** için neyse; **okula** de **okul** için odur.
- Formül: eve - ev + okul = okula

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a45 (morfoloji_lik, genel_turkce)

- **güzellik**, **güzel** için neyse; **iyilik** de **iyi** için odur.
- Formül: güzellik - güzel + iyi = iyilik

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a31 (ülke_dil, genel_turkce)

- **Fransızca**, **Fransa** için neyse; **Rusça** de **Rusya** için odur.
- Formül: Fransızca - Fransa + Rusya = Rusça

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a33 (derece, genel_turkce)

- **uzun**, **kısa** için neyse; **kalın** de **ince** için odur.
- Formül: uzun - kısa + ince = kalın

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a34 (derece, genel_turkce)

- **sıcak**, **ılık** için neyse; **soğuk** de **serin** için odur.
- Formül: sıcak - ılık + serin = soğuk

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a66 (getiri, finansal)

- **kupon**, **tahvil** için neyse; **temettü** de **hisse** için odur.
- Formül: kupon - tahvil + hisse = temettü

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a1 (cinsiyet, genel_turkce)

- **oğul**, **erkek** için neyse; **kız** de **kadın** için odur.
- Formül: oğul - erkek + kadın = kız

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a51 (para_ülke, finansal)

- **ruble**, **Rusya** için neyse; **rupi** de **Hindistan** için odur.
- Formül: ruble - Rusya + Hindistan = rupi

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a14 (borsa_ülke, finansal)

- **BIST 100**, **Türkiye** için neyse; **DAX** de **Almanya** için odur.
- Formül: BIST 100 - Türkiye + Almanya = DAX

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a64 (para_alt_birim, finansal)

- **kuruş**, **TL** için neyse; **sent** de **dolar** için odur.
- Formül: kuruş - TL + dolar = sent

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a8 (hayvan, genel_turkce)

- **inek**, **buzağı** için neyse; **at** de **tay** için odur.
- Formül: inek - buzağı + tay = at

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a3 (coğrafya, genel_turkce)

- **Paris**, **Fransa** için neyse; **Londra** de **İngiltere** için odur.
- Formül: Paris - Fransa + İngiltere = Londra

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a60 (merkez_bankası, finansal)

- **Fed**, **dolar** için neyse; **ECB** de **euro** için odur.
- Formül: Fed - dolar + euro = ECB

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a71 (bilanço, finansal)

- **aktif**, **pasif** için neyse; **varlık** de **kaynak** için odur.
- Formül: aktif - pasif + kaynak = varlık

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a57 (borsa_ülke, finansal)

- **BIST 100**, **Türkiye** için neyse; **Nikkei** de **Japonya** için odur.
- Formül: BIST 100 - Türkiye + Japonya = Nikkei

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a6 (derece, genel_turkce)

- **sıcak**, **soğuk** için neyse; **hızlı** de **yavaş** için odur.
- Formül: sıcak - soğuk + yavaş = hızlı

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a54 (para_ülke, finansal)

- **sterlin**, **İngiltere** için neyse; **won** de **Güney Kore** için odur.
- Formül: sterlin - İngiltere + Güney Kore = won

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a28 (meslek_alet, genel_turkce)

- **terzi**, **makas** için neyse; **doktor** de **stetoskop** için odur.
- Formül: terzi - makas + stetoskop = doktor

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### a73 (ekonomi_kavram, finansal)

- **talep**, **tüketici** için neyse; **arz** de **üretici** için odur.
- Formül: talep - tüketici + üretici = arz

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

## 4. Bilgi erişimi (20 sorgu)

Her sorgu için etiketli dokümanlar ve bir çeldirici var. **2** = soruyu doğrudan ve tam cevaplıyor, **1** = kısmen ilgili. **Çeldirici:** konuya yakın ama soruyu cevaplamaması gereken bir doküman. Kontrol et: etiketler doğru mu, çeldirici soruyu gerçekten cevaplamıyor mu, sorgu gerçek bir kullanıcının yazacağı gibi mi, metinler doğal mı?

### q18 (hukuk)

**Sorgu:** internetten aldığım montu iade süresi kaç gün

- **[2] c66:** Mesafeli satışlarda, yani internet, telefon ya da katalog üzerinden yapılan alışverişlerde tüketici, ürünü teslim aldığı günden itibaren on dört gün içinde hiçbir gerekçe göstermeden ve cezai şart ödemeden sözleşmeden cayabilir. Bu süre içinde satıcıya cayma bildiriminde bulunmak yeterlidir. Satıcı, bildirim kendisine ulaştıktan sonra on dört gün içinde ödenen bedeli iade etmek zorundadır. Ürün satıcının anlaşmalı kargo firmasıyla geri gönderilirse iade masrafı tüketiciden istenemez.
- **[1] c67:** Her internet alışverişinde koşulsuz iade yok, bunu bilmeyen çok. Size özel ölçüyle diktirilen ya da üzerine isim yazdırılan ürünler, çabuk bozulan gıdalar, ambalajı açılmış kozmetik ve iç çamaşırı gibi hijyen ürünleri, açılmış yazılım ve dijital içerik iade edilemiyor. Uçak bileti, otel rezervasyonu gibi belirli bir tarihe bağlı hizmetler de kapsam dışında. Normal bir giysi ya da ayakkabıda ise bu istisnalar geçerli değil.
- **[çeldirici] c200:** Posta ve hızlı kargo yoluyla gelen gönderilerde belirli bir değere kadar basitleştirilmiş usulde vergilendirme uygulanır; oran ürünün türüne ve gönderinin geldiği yere göre değişir. Değer sınırını aşan gönderiler normal ithalat prosedürüne tabidir. Kargo firması vergiyi sizin adınıza ödeyip teslimat sırasında tahsil edebilir.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q43 (genel)

**Sorgu:** Deprem anında evdeysem ne yapmalıyım?

- **[2] c130:** Sarsıntıyı hissettiğiniz anda dışarı koşmaya ya da merdivenlere yönelmeye çalışmayın. Sağlam bir masa veya koltuğun yanına çökün, başınızı ve ensenizi kollarınızla koruyun, sarsıntı bitene kadar tutunduğunuz yerden ayrılmayın. Pencerelerden, devrilebilecek dolaplardan ve asılı eşyalardan uzak durun. Asansörü kesinlikle kullanmayın. Bu hareket dizisi kısaca 'çök, kapan, tutun' olarak bilinir.
- **[çeldirici] c140:** Evde yangın çıktığında önce 112'yi arayın ve evdeki herkesi dışarı çıkarın. Duman yukarıda biriktiği için odadan çıkarken eğilerek, yere yakın ilerleyin. Kapıyı açmadan önce elinizin tersiyle kapı kolunun sıcaklığını kontrol edin; sıcaksa başka bir çıkış arayın. Elektrik kaynaklı yangınlara su dökmeyin, mümkünse sigortayı kapatın.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q10 (finans)

**Sorgu:** Ekonomik büyüme rakamları nasıl?

- **[2] c31:** Gayri Safi Yurt İçi Hasıla (GSYİH) üçüncü çeyrekte yıllık bazda yüzde 4.1 büyüdü. İmalat sanayi ve inşaat sektörü büyümeye katkı sağladı.
- **[çeldirici] c178:** Gayrisafi yurt içi hasıla üç yöntemle hesaplanabilir. Üretim yönteminde ekonomideki tüm sektörlerin katma değerleri toplanır. Harcama yönteminde hane halkı tüketimi, devletin nihai tüketimi, yatırımlar ve net ihracat bir araya getirilir. Gelir yönteminde ise ücretler, faiz, kira ve kâr gibi üretim faktörlerine ödenen gelirler toplanır. Teoride üç yöntem aynı sonucu verir; uygulamada aradaki istatistiki fark ayrı bir kalemle gösterilir.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q5 (finans)

**Sorgu:** Hazine tahvil ihalesi sonuçları nedir?

- **[2] c25:** Hazine, 10 yıllık tahvil ihalesinde 18 milyar TL borçlandı. Bileşik faiz yüzde 28.5 olarak gerçekleşti. Talep/teklif oranı 2.1 seviyesinde.
- **[1] c29:** Tahvil piyasasında vade uzadıkça getiri yükseliyor. 5 yıllık tahvil faizi yüzde 27 iken, 10 yıllık yüzde 29 seviyesinde.
- **[çeldirici] c163:** Kira sertifikası (sukuk), faizsiz finansman ilkelerine uygun bir borçlanma aracıdır. İhraççı, bir varlık kiralama şirketi aracılığıyla varlıkları ya da bu varlıklardan doğan hakları satın alır, sonra bunları kiralayarak elde edilen kira gelirini yatırımcılara dağıtır. Türkiye'de Hazine 2012'den bu yana kira sertifikası ihraç etmektedir. Getirisi faiz değil kira geliri olarak tanımlandığından, faizsiz yatırım yapmak isteyenlerce tercih edilir.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q42 (genel)

**Sorgu:** deprem çantasına neler konur

- **[2] c129:** Acil durum çantanız, dışarıdan yardım gelene kadar ilk 72 saati karşılayacak şekilde hazırlanmalı. İçine kişi başı yeterli su, konserve ve kuru gıda gibi bozulmayan yiyecekler, el feneri ve yedek pil, düdük, ilk yardım malzemesi ve düzenli kullandığınız ilaçları koyun. Kimlik, tapu, sigorta poliçesi gibi belgelerin fotokopilerini su geçirmez bir poşette saklayın. Biraz nakit para, battaniye ve mevsime uygun yedek kıyafet de unutulmamalı. Gıda ve ilaçların son kullanma tarihlerini yılda bir kontrol edin.
- **[çeldirici] c272:** İlk kez çadır kampına gideceklere çanta listem: uyku tulumu ve mat, kafa lambası ve yedek pil, katlanır bıçak, ocak ve kartuş, yağmurluk, bir de polar. Yiyecek olarak paketli makarna ve kuruyemiş işimi görüyor. Güneş kremini ve sivrisinek kovucuyu unutmayın. Çantayı ağır eşyalar sırta yakın ve ortada kalacak şekilde doldurursanız yürüyüşte çok daha rahat edersiniz.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q3 (finans)

**Sorgu:** Dolar kuru bugün nasıl hareket etti?

- **[2] c19:** Dolar/TL kuru bugün yüzde 0.8 değer kazanarak 32.50 seviyesine yükseldi. TCMB'nin döviz rezervlerinde azalma görüldü. Piyasa, yeni faiz kararını bekliyor.
- **[çeldirici] c148:** 1 Ocak 2005'te yürürlüğe giren düzenlemeyle Türk lirasından altı sıfır atıldı ve 1.000.000 TL, 1 Yeni Türk Lirası'na eşitlendi. Bir süre eski ve yeni banknotlar birlikte tedavülde kaldı. Para biriminin adındaki 'Yeni' ibaresi 1 Ocak 2009'da kaldırıldı; Merkez Bankası aynı tarihte yeni tasarımlı E9 emisyon grubu banknotları tedavüle verdi. Eski banknotlar bir süre daha Merkez Bankası ve Ziraat Bankası şubelerinde değiştirilebildi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q2 (finans)

**Sorgu:** Konut kredisi faiz oranları ne durumda?

- **[2] c13:** Konut kredisi faiz oranları son 3 ayda 200 baz puan arttı. Bankalar, yüksek enflasyon nedeniyle kredi faizlerini yukarı çekti. Ortalama konut kredisi faizi yüzde 36 seviyesinde.
- **[çeldirici] c154:** TÜİK verilerine göre Ekim ayında Türkiye genelinde konut satışları bir önceki yılın aynı ayına göre yüzde 6 arttı. İpotekli satışlar toplam içinde yaklaşık yüzde 10'luk bir paya sahip olurken, satışların büyük bölümü diğer satış türleriyle gerçekleşti. İstanbul en fazla konut satılan il oldu, onu Ankara ve İzmir izledi. Yabancılara yapılan konut satışlarındaki düşüş ise sürdü.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q24 (saglik)

**Sorgu:** Gripken antibiyotik içmek işe yarar mı?

- **[2] c82:** Antibiyotikler yalnızca bakterilerin yol açtığı enfeksiyonlara etki eder. Grip ve soğuk algınlığının etkeni virüs olduğundan antibiyotik kullanmak hastalığı kısaltmaz, belirtileri de hafifletmez. Gereksiz kullanım ise ishal, alerjik reaksiyon gibi yan etkilere ve bakterilerin ilaca direnç kazanmasına yol açar. Grip sırasında dinlenin, bol sıvı alın, gerekirse hekiminizin önerdiği ateş düşürücüyü kullanın. Ateşiniz düşmüyorsa ya da nefes darlığı gelişirse yeniden muayene olun; zatürre gibi bakteriyel bir komplikasyon gelişmişse tedaviye hekiminiz karar verir.
- **[1] c83:** Amaç: Birinci basamakta akut solunum yolu enfeksiyonlarına yönelik antibiyotik reçeteleme alışkanlıklarını değerlendirmek. Yöntem: Bir ilin 14 aile sağlığı merkezinde 2021 yılında düzenlenen 6.812 reçete geriye dönük incelendi. Bulgular: Tanısı viral üst solunum yolu enfeksiyonu ya da grip olan hastaların yüzde 41'ine antibiyotik reçete edildiği saptandı. Sonuç: Viral enfeksiyonlarda uygunsuz antibiyotik kullanımı yaygındır ve antimikrobiyal direnci artıran önemli bir etkendir.
- **[çeldirici] c217:** Gribin tedavisinde antiviral ilaçlar: Grip virüsüne karşı etkili antiviral ilaçlar, özellikle belirtiler başladıktan sonraki ilk 48 saat içinde başlandığında hastalığın süresini kısaltabilir ve komplikasyon riskini azaltabilir. Bu ilaçlar herkese rutin olarak verilmez; 65 yaş üstü, gebe, kronik hastalığı olan ya da ağır seyreden hastalarda hekim kararıyla kullanılır. Antiviral ilaçlar aşının yerini tutmaz.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q28 (sosyal_bilimler)

**Sorgu:** maslow ihtiyaçlar hiyerarşisi basamakları

- **[2] c94:** Abraham Maslow 1943'te yayımladığı makalede insan ihtiyaçlarını aşamalı bir sırayla ele aldı. Modelin sonradan piramit biçiminde gösterilen hâlinde en altta yeme, içme, uyku gibi fizyolojik ihtiyaçlar yer alır. Bunları güvenlik, ait olma ve sevgi, ardından saygınlık ihtiyaçları izler. Tepede kişinin potansiyelini tam olarak gerçekleştirmesi anlamına gelen kendini gerçekleştirme bulunur. Maslow'a göre alt basamaklar büyük ölçüde karşılanmadan üst basamaklar davranışı yönlendirmez.
- **[1] c95:** Bu derlemede ihtiyaçlar hiyerarşisi kuramının ampirik dayanakları tartışılmaktadır. Farklı kültürlerde yürütülen çalışmalar, ihtiyaçların evrensel bir sırayı izlemediğini; kolektivist toplumlarda ait olma gereksiniminin bireysel saygınlıktan önce gelebildiğini göstermektedir. Ayrıca temel ihtiyaçları karşılanmamış bireylerin de anlam arayışı ve yaratıcılık sergileyebildiği bulgusu, katı aşamalı sıralamayı sorgulatmaktadır.
- **[çeldirici] c230:** Bloom taksonomisi ders hedefi yazarken kullanılıyor. Revize edilmiş hâlinde bilişsel basamaklar alttan yukarı doğru hatırlama, anlama, uygulama, analiz etme, değerlendirme ve yaratma. Alttaki basamaklar daha basit düşünme becerilerini, üsttekiler karmaşık becerileri gösteriyor. KPSS'de soru kökündeki fiile bakmak işe yarıyor: 'tanımla' hatırlama, 'ayırt et' analiz basamağına giriyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q13 (hukuk)

**Sorgu:** ev sahibi oğlu evlenecek diye bizi çıkarabilir mi

- **[2] c51:** Kiraya veren, kiralananı kendisi, eşi, altsoyu, üstsoyu veya kanun gereğince bakmakla yükümlü olduğu diğer kişiler için konut olarak kullanma gereksinimi duyuyorsa, belirli süreli sözleşmenin bitiminde dava yoluyla sözleşmeyi sona erdirebilir. Mahkeme ihtiyacın gerçek, samimi ve zorunlu olup olmadığını araştırır; ihtiyaç iddia edilen kişinin halihazırda oturabileceği başka uygun bir konutu olup olmadığına bakılır. Bu gerekçeyle boşaltılan konut, haklı bir sebep olmadıkça üç yıl geçmeden eski kiracıdan başkasına kiralanamaz.
- **[1] c52:** Oturduğunuz daire satıldıysa yeni malikin de ihtiyaç nedeniyle tahliye isteme hakkı var. Yeni sahip, kendisi ya da yakınları için konut ihtiyacı bulunduğunu mülkü edindiği tarihten itibaren bir ay içinde size yazılı olarak bildirirse, altı ay sonra tahliye davası açabilir. Bu bildirimi süresinde yapmazsa dava ancak sözleşme döneminin bitiminde gündeme gelebilir.
- **[çeldirici] c186:** Tüketici şikâyetlerinde en sık karşılaşılan konu, düğün salonlarının sözleşmede yazan cayma bedelini kesmesi. Hakem heyetleri, sözleşmedeki cezai şartın makul olup olmadığına ve salonun o tarihi başka birine kiralayıp kiralayamadığına bakıyor. Hizmet salon tarafından iptal edilmişse ödenen bedelin tamamı geri isteniyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q17 (hukuk)

**Sorgu:** Boşandıktan sonra çocuğun masrafları için eski eşimden her ay para isteyebilir miyim?

- **[2] c63:** Boşanmayla birlikte üç ayrı nafaka türü gündeme gelir. Tedbir nafakası, dava sürerken eşin ve çocukların geçimi için hükmedilir. Yoksulluk nafakası, boşanma yüzünden yoksulluğa düşecek ve kusuru daha ağır olmayan eşe ödenir. İştirak nafakası ise velayet kendisine verilmeyen ebeveynin, çocuğun bakım, eğitim ve sağlık giderlerine gücü oranında katılmak için her ay ödediği tutardır; kural olarak çocuk ergin oluncaya kadar sürer ve ekonomik koşullar değişirse artırılması istenebilir.
- **[çeldirici] c64:** Aile mahkemesi, 9 yaşındaki çocuğun velayetini annesine verirken uzman pedagog raporuna ve çocuğun kendi görüşüne dayandı. Kararda, idrak çağındaki çocuğun hangi ebeveynle yaşamak istediğinin dinlenmesinin çocuğun üstün yararının bir gereği olduğu vurgulandı. Babayla çocuk arasında ayın iki hafta sonu ve yaz tatilinde bir ay sürecek kişisel ilişki kuruldu.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q21 (saglik)

**Sorgu:** HbA1c kaç olunca diyabet sayılır

- **[2] c72:** Tanı ölçütleri: En az sekiz saatlik açlık sonrası plazma glukozu ≥126 mg/dL; 75 g oral glukoz tolerans testinde 2. saat plazma glukozu ≥200 mg/dL; HbA1c ≥%6,5; ya da klasik hiperglisemi yakınmaları olan bir hastada rastgele plazma glukozu ≥200 mg/dL. Bu ölçütlerden biri diyabet tanısı için yeterlidir. Belirgin hiperglisemisi olmayan hastalarda sonucun ayrı bir günde tekrarlanan testle doğrulanması önerilir.
- **[1] c73:** Uzmanlar, kan şekeri normalin üzerinde olduğu halde henüz hastalık eşiğine ulaşmayan prediyabetlilerin sayısının hızla arttığı uyarısında bulundu. Açlık kan şekerinin 100 ile 125 mg/dL arasında ya da HbA1c'nin yüzde 5,7 ile 6,4 arasında olması bu tabloya işaret ediyor. Haftada 150 dakika tempolu yürüyüş ve vücut ağırlığının yüzde 5-7'si kadar kilo verilmesiyle diyabete geçiş riskinin belirgin şekilde azaldığı biliniyor.
- **[çeldirici] c71:** Kan şekeriniz yükseldiğinde vücudunuz çoğu zaman bazı sinyaller verir: sık sık idrara çıkma, özellikle gece tuvalete kalkma, sürekli susama ve ağız kuruluğu. Bunlara açıklanamayan kilo kaybı, halsizlik, bulanık görme, ciltte kaşıntı ve yaraların geç iyileşmesi eşlik edebilir. Tip 2 diyabette yakınmalar yıllarca hafif seyredebildiğinden hastalık çoğu zaman rutin kan tahliliyle fark edilir. Bu yakınmalardan birkaçını yaşıyorsanız aile hekiminize başvurun.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q12 (hukuk)

**Sorgu:** kira artışı bu sene en fazla ne kadar olabilir

- **[2] c48:** Türk Borçlar Kanunu'na göre konut ve çatılı işyeri kiralarında, yenilenen kira yılında uygulanacak artış oranı bir önceki kira yılında tüketici fiyat endeksinin on iki aylık ortalamalarına göre değişim oranını geçemez. Bu sınır, sözleşmede daha yüksek bir oran kararlaştırılmış olsa bile uygulanır. Konut kiraları için Haziran 2022'de getirilen yüzde 25'lik geçici üst sınır ise 1 Temmuz 2024 itibarıyla sona ermiştir.
- **[2] c49:** Merhaba, sorunuzu okudum. Ev sahibinizin istediği yüzde 90'lık zammı kabul etmek zorunda değilsiniz. Yenileme döneminde yapılabilecek artış TÜİK'in açıkladığı on iki aylık TÜFE ortalamasıyla sınırlı, bunun üzerindeki kısım geçersiz. Sırf zammı kabul etmediğiniz için sizi evden de çıkaramaz. Yasal oranı kendiniz hesaplayın, kirayı bu tutar üzerinden banka aracılığıyla, açıklamasına hangi aya ait olduğunu yazarak ödemeye devam edin.
- **[1] c50:** Kiracı beş yılı doldurduğunda ev sahipleri çoğu zaman kira tespit davasına başvuruyor. Beş yıldan uzun süren ya da beş yıldan sonra yenilenen kira ilişkilerinde, her beş yılın sonunda yeni bedel üzerinde anlaşılamazsa hâkim; TÜFE değişimini, dairenin durumunu ve çevredeki emsal kiraları dikkate alarak hakkaniyete uygun bir bedel belirliyor. Bu yolla belirlenen kira, yıllık artış sınırının epey üzerinde çıkabiliyor.
- **[çeldirici] c183:** Kira gelirim var, her sene beyanname veriyorum. Konut kira gelirinde her yıl belirlenen bir istisna tutarı varmış ama ticari ya da mesleki kazancı olanlar bu istisnadan yararlanamıyor. Mali müşavirim götürü gider yöntemini seçersem hasılatın yüzde 15'ini gider olarak düşebileceğimi söyledi. Beyanname mart ayında veriliyor, vergi de mart ve temmuzda iki taksitte ödeniyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q23 (saglik)

**Sorgu:** büyük tansiyon 14 küçük 9 yüksek mi

- **[2] c76:** Muayenehane ölçümlerinde sistolik basıncın 140 mmHg ve üzerinde ve/veya diyastolik basıncın 90 mmHg ve üzerinde olması hipertansiyon olarak tanımlanır. 120-129/80-84 mmHg normal, 130-139/85-89 mmHg yüksek normal kategorisindedir. Tanı tek bir ölçüme dayanmaz; farklı vizitlerde tekrarlanan ölçümler, ev ölçümleri ya da 24 saatlik ambulatuvar kan basıncı takibiyle doğrulanır.
- **[1] c77:** Evde tansiyon ölçerken nelere dikkat etmelisiniz? Ölçümden önce en az beş dakika sırtınız dayalı oturarak dinlenin; son yarım saatte sigara, kahve ve egzersizden kaçının. Kolunuz masaya dayalı ve kalp hizasında olsun, manşonu giysinin üzerine değil çıplak kola takın. Bir hafta boyunca sabah ve akşam ikişer ölçüm yapıp not edin. Ev ölçümlerinin ortalaması 135/85 mmHg ve üzerindeyse doktorunuza bildirin.
- **[çeldirici] c81:** LDL kolesterol, damar duvarında birikip plak oluşturduğu için 'kötü kolesterol' olarak bilinir. Kalp-damar riski düşük olan kişilerde hedef değer genellikle 116 mg/dL'nin altıdır; risk arttıkça hedef de düşer, kalp krizi geçirmiş hastalarda 55 mg/dL'nin altı amaçlanır. Doymuş yağdan zengin beslenme, hareketsizlik ve ailesel yatkınlık LDL düzeyini yükseltir.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q44 (finans)

**Sorgu:** Bankada tuttuğum paranın getirisinden vergi ödüyor muyum?

- **[2] c38:** Türk lirası cinsinden mevduat hesaplarında elde edilen faiz gelirleri gelir vergisine tabidir. Vergi, faiz hesaba geçirilirken banka tarafından kaynakta kesilir; tasarruf sahibinin bu gelir için ayrıca beyanname vermesi gerekmez. Kesinti oranı hesabın vadesine göre farklılaşabilir, uzun vadeli hesaplara genellikle daha düşük oran uygulanır. Oranlar Cumhurbaşkanı kararıyla zaman zaman değiştirildiğinden güncel oranı bankanızdan öğrenmeniz önerilir.
- **[çeldirici] c183:** Kira gelirim var, her sene beyanname veriyorum. Konut kira gelirinde her yıl belirlenen bir istisna tutarı varmış ama ticari ya da mesleki kazancı olanlar bu istisnadan yararlanamıyor. Mali müşavirim götürü gider yöntemini seçersem hasılatın yüzde 15'ini gider olarak düşebileceğimi söyledi. Beyanname mart ayında veriliyor, vergi de mart ve temmuzda iki taksitte ödeniyor.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q22 (saglik)

**Sorgu:** tansiyon hastası günde kaç gram tuz yiyebilir

- **[2] c78:** Dünya Sağlık Örgütü, yetişkinlerin günlük tuz tüketiminin 5 gramı, yani yaklaşık bir silme çay kaşığını aşmamasını öneriyor. Türkiye'de ise ortalama tüketim bu miktarın oldukça üzerinde. Kardiyologlar, tansiyon hastalarında tuzun azaltılmasının ilaç tedavisine ek olarak kan basıncını birkaç mmHg düşürebildiğini hatırlatıyor ve sofradan tuzluğu kaldırmayı, ekmek, turşu, salamura peynir ve hazır çorbayı sınırlamayı öneriyor.
- **[1] c79:** Danışanlarıma tansiyon için en çok DASH tipi beslenmeyi öneriyorum. Tabağın yarısı sebze, yanında tam tahıl ya da baklagil; ara öğünde meyve, yoğurt, bir avuç çiğ kuruyemiş. Kırmızı eti haftada bir iki kezle sınırlıyoruz, şekerli içecekleri ve şarküteri ürünlerini neredeyse tamamen çıkarıyoruz. Bu modele sodyum kısıtlaması da eklendiğinde kan basıncındaki düşüşün daha belirgin olduğunu gösteren çalışmalar var.
- **[çeldirici] c80:** Hocam merhaba, tansiyonum genelde 9'a 6 civarında, ayağa kalkınca gözlerim kararıyor diye yazmışsınız. 90/60 mmHg'nin altındaki değerler düşük tansiyon olarak kabul edilir; belirti yoksa genellikle tedavi gerekmez. Sizdeki tablo ani pozisyon değişikliğine bağlı olabilir. Yeterli sıvı almanız, yataktan yavaş kalkmanız faydalı olur; hekiminiz uygun görürse tuz alımınızı biraz artırmanızı da önerebilir. Bayılma olursa mutlaka muayene olun.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q31 (sosyal_bilimler)

**Sorgu:** Marx'a göre fabrika işçisi neden yaptığı işe ve ürettiği mala yabancı hale gelir?

- **[2] c101:** Marx'ın 1844 El Yazmaları'nda geliştirdiği çözümlemeye göre ücretli emek koşullarında işçi, ürettiği nesneye sahip olmaz; ortaya koyduğu ürün ona ait olmayan, karşısında bağımsız bir güç olarak duran bir şeye dönüşür. Ne üreteceğine ve nasıl üreteceğine karar veremeyen, çalışmayı yalnızca geçimini sağlamanın aracı olarak yaşayan işçi böylece emek sürecine, kendi insani özüne ve diğer insanlara da yabancılaşır.
- **[çeldirici] c102:** Max Weber'e göre modern toplumu belirleyen süreç rasyonelleşmedir ve bu sürecin en tipik örgütlenme biçimi bürokrasidir. Yazılı kurallar, hiyerarşik yetki yapısı, uzmanlaşma ve kişisel olmayan ilişkiler üzerine kurulan bürokrasi teknik açıdan en verimli yönetim biçimidir. Ancak Weber, bu düzenin bireyi içine hapseden bir 'demir kafes'e dönüşebileceği konusunda da uyarmıştır.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q33 (sosyal_bilimler)

**Sorgu:** meclise girmek için seçim barajı yüzde kaç

- **[2] c105:** Mart 2022'de TBMM'de kabul edilen seçim kanunu değişikliğiyle milletvekili genel seçimlerindeki ülke geneli baraj yüzde 10'dan yüzde 7'ye indirildi. Böylece bir partinin mecliste temsil edilebilmesi için Türkiye genelinde geçerli oyların en az yüzde 7'sine ulaşması yeterli hale geldi. İttifak kuran partilerde barajın aşılıp aşılmadığına ittifakın toplam oyu üzerinden bakılıyor; bağımsız adaylar ise bu sınırdan etkilenmiyor.
- **[çeldirici] c106:** Türkiye Büyük Millet Meclisi'ndeki sandalye sayısı, 2017 anayasa değişikliğiyle 550'den 600'e çıkarıldı ve yeni sayı ilk kez 2018 seçimlerinde uygulandı. Milletvekilleri 87 seçim çevresinden beş yıllığına seçiliyor. Aynı değişiklikle milletvekili seçilme yaşı 25'ten 18'e indirildi; milletvekili ve cumhurbaşkanlığı seçimlerinin aynı gün yapılması da kurala bağlandı.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q11 (finans)

**Sorgu:** Enflasyon verileri ve merkez bankası politikaları

- **[2] c0:** Türkiye Cumhuriyet Merkez Bankası (TCMB), Para Politikası Kurulu toplantısında politika faizini 500 baz puan artırarak yüzde 30'a yükseltti. Enflasyonla mücadele kapsamında sıkı para politikası sürdürülecek.
- **[2] c1:** Tüketici Fiyat Endeksi (TÜFE) Ekim ayında aylık bazda yüzde 3.4 artış gösterdi. Yıllık enflasyon yüzde 61.5 seviyesinde gerçekleşti. En yüksek artış gıda grubunda gözlendi.
- **[2] c2:** Merkez Bankası faiz artırımı piyasalarda olumlu karşılandı. Analistler, sıkı para politikasının enflasyon beklentilerini düşüreceğini öngörüyor.
- **[2] c5:** Üretici Fiyat Endeksi (ÜFE) Ekim ayında yıllık bazda yüzde 55.8 arttı. ÜFE artışının TÜFE'ye yansıması birkaç ay içinde bekleniyor.
- **[2] c3:** Türkiye 2006'dan bu yana açık enflasyon hedeflemesi uyguluyor: Merkez Bankası yıl başında bir enflasyon hedefi açıklıyor, faiz kararlarını da bu hedefe ulaşmak için alıyor. Amaç fiyat istikrarı.
- **[2] c35:** Faiz artırımı açıklandığı gün manavdaki domatesin fiyatı değişmez. Etki zincirleme ilerler: politika faizi yükselince bankalar kredi ve mevduat faizlerini yukarı çeker, borçla alınan konut, otomobil ve beyaz eşyaya talep azalır, tasarruf etmek daha cazip hale gelir. Kurdaki sakinleşme ithal ürünlerin maliyetini düşürür, şirketler de zam yaparken daha temkinli davranır. Ekonomistlere göre bu kanalların enflasyonda belirgin bir yavaşlamaya dönüşmesi çoğunlukla altı ay ile bir buçuk yıl arasında sürüyor.
- **[1] c4:** Yüksek enflasyon ortamında tüketicilerin satın alma gücü azalır. Sabit gelirli vatandaşlar en çok etkilenen kesimdir. Devlet, enflasyonla mücadele için sıkı maliye politikası uygulamaktadır.
- **[1] c144:** ABD Merkez Bankası Fed, politika faizini beklentilere paralel olarak sabit bıraktı. Karar metninde işgücü piyasasının dengelendiği, ekonomik faaliyetin ise sağlam bir hızla sürdüğü belirtildi. Başkan basın toplantısında indirim için acele etmeyeceklerini, kararları toplantıdan toplantıya gelen verilere bakarak vereceklerini söyledi. Vadeli piyasalar ilk indirimin yılın ikinci yarısında gelmesini fiyatlıyor; açıklamanın ardından dolar endeksi sınırlı bir yükseliş gösterdi.
- **[1] c145:** Merkez Bankası, Para Politikası Kurulu toplantılarının tarihlerini bir önceki yılın sonunda takvim halinde duyurur. Faiz kararı toplantı günü öğleden sonra basın duyurusuyla açıklanır; kararın gerekçelerini anlatan toplantı özeti ise birkaç gün sonra yayımlanır. Bunlara ek olarak yılda dört kez Enflasyon Raporu sunulur ve Başkan raporu bir basın toplantısıyla kamuoyuna anlatır.
- **[1] c146:** Bu çalışmada Türkiye Cumhuriyet Merkez Bankası faiz kararlarının hisse senedi piyasası üzerindeki kısa dönemli etkisi olay çalışması yöntemiyle incelenmektedir. 2011-2023 döneminde açıklanan kararlar için BIST sektör endekslerinde anormal getiriler hesaplanmış; beklenmeyen faiz artışlarının karar gününde bankacılık endeksini olumlu, gayrimenkul ve inşaat endekslerini ise olumsuz etkilediği bulunmuştur. Piyasa tarafından beklenen kararların ise fiyatlara önceden yansıdığı görülmüştür.
- **[çeldirici] c148:** 1 Ocak 2005'te yürürlüğe giren düzenlemeyle Türk lirasından altı sıfır atıldı ve 1.000.000 TL, 1 Yeni Türk Lirası'na eşitlendi. Bir süre eski ve yeni banknotlar birlikte tedavülde kaldı. Para biriminin adındaki 'Yeni' ibaresi 1 Ocak 2009'da kaldırıldı; Merkez Bankası aynı tarihte yeni tasarımlı E9 emisyon grubu banknotları tedavüle verdi. Eski banknotlar bir süre daha Merkez Bankası ve Ziraat Bankası şubelerinde değiştirilebildi.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:

### q15 (hukuk)

**Sorgu:** 4 yıllık işçiyi çıkarırken kaç hafta önceden haber vermek gerekiyor

- **[2] c57:** Belirsiz süreli iş sözleşmesini feshetmek isteyen taraf, durumu karşı tarafa önceden bildirmek zorundadır. Bildirim süreleri işçinin o işyerindeki kıdemine göre belirlenir: altı aydan az çalışmışsa iki hafta, altı aydan bir buçuk yıla kadar dört hafta, bir buçuk yıldan üç yıla kadar altı hafta, üç yıldan fazla çalışmışsa sekiz hafta. Bu sürelere uymayan işveren, süreye ait ücreti ihbar tazminatı olarak öder. Süreler sözleşmeyle artırılabilir, azaltılamaz.
- **[çeldirici] c191:** Toplu işçi çıkarmak isteyen işveren, bu isteğini en az otuz gün önceden yazılı olarak işyeri sendika temsilcilerine, ilgili bölge müdürlüğüne ve Türkiye İş Kurumuna bildirmek zorundadır. Bildirimde çıkarmanın nedenleri, etkilenecek işçi sayısı ve grupları ile işlemin hangi süre içinde yapılacağı yer alır. Bildirimin ardından sendika temsilcileriyle yapılan görüşmelerde çıkarmanın önlenmesi ya da etkilerinin hafifletilmesi ele alınır.

- [ ] Doğru
- [ ] Yanlış
- [ ] Yapay

Not:
