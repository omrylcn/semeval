"""4. görevin ek sorularını tek bir JSON dosyasına yazar. Model puanı görmeden yazıldı."""
import json
from pathlib import Path

DEYIM = """
Haberi duyunca etekleri zil çaldı.|Haberi duyunca çok sevindi.|Haberi duyunca okulun zili çaldı.
Sonunda ağzındaki baklayı çıkardı.|Sonunda sakladığı şeyi söyledi.|Sonunda ağzındaki yemeği çıkardı.
Bu iş için kolları sıvadı.|Bu işe hevesle başladı.|Bu iş için kollarını yıkadı.
Müdürün gözüne girmeye çalışıyor.|Müdürün beğenisini kazanmaya çalışıyor.|Müdürün gözüne bakmaya çalışıyor.
Sınavdan sonra küplere bindi.|Sınavdan sonra çok öfkelendi.|Sınavdan sonra otobüse bindi.
Kardeşi ona taş çıkarır.|Kardeşi ondan daha üstündür.|Kardeşi ona taş taşır.
Bu haber tüylerimi diken diken etti.|Bu haber beni çok ürpertti.|Bu diken parmağımı kanattı.
Komşumuz dut yemiş bülbüle döndü.|Komşumuz birden sessizleşti.|Komşumuz bahçedeki dutları yedi.
Ekipte pabucu dama atıldı.|Ekipte eski önemini yitirdi.|Ekipte ayakkabısı yırtıldı.
Akşama kadar ağzını bıçak açmadı.|Akşama kadar hiç konuşmadı.|Akşama kadar bıçakları biledi.
Parayı görünce gözleri fal taşı gibi açıldı.|Parayı görünce çok şaşırdı.|Parayı görünce gözlerini kapattı.
Rakibine kök söktürdü.|Rakibini çok zorladı.|Bahçedeki ağacı köküyle söktürdü.
İki kardeş kedi köpek gibi.|İki kardeş sürekli kavga ediyor.|İki kardeş kedi ve köpek besliyor.
Adamın eli çok açık.|Adam çok cömert.|Adamın eli çok büyük.
Adamın eli uzun.|Adam hırsızlık yapar.|Adamın parmakları uzun.
Yan odadaki sese kulak kabarttı.|Yan odadaki sesi dikkatle dinledi.|Yan odadaki ses kulağını ağrıttı.
Bu parayla iki yakası bir araya gelmez.|Bu parayla geçinemez.|Bu gömleğin iki yakası kapanmaz.
Olanları duyunca dizlerinin bağı çözüldü.|Olanları duyunca korkudan ayakta duramadı.|Koşarken ayakkabısının bağı çözüldü.
Yeni proje suya düştü.|Yeni proje gerçekleşmedi.|Yeni telefon suya düştü.
Telefonda ateş püskürüyordu.|Telefonda çok öfkeliydi.|Telefon ateş gibi ısınmıştı.
Yeni işinde dikiş tutturamadı.|Yeni işinde kalıcı olamadı.|Yeni işinde düğme dikemedi.
Bu konuda ince eleyip sık dokuyor.|Bu konuda çok titiz davranıyor.|Bu tezgâhta sık halı dokuyor.
Sınavı kazanınca havalara uçtu.|Sınavı kazanınca çok mutlu oldu.|Sınavı kazanınca uçağa bindi.
Yalanı ortaya çıkınca yerin dibine girdi.|Yalanı ortaya çıkınca çok utandı.|Yalanı ortaya çıkınca bodruma indi.
"""
MECAZ = """
Sözleri kalbimi kırdı.|Söyledikleri beni üzdü.|Top camımı kırdı.
Polisiye romanı bir gecede yuttu.|Polisiye romanı bir gecede okuyup bitirdi.|Hapı bir bardak suyla yuttu.
Şehir geceleri hiç uyumuyor.|Şehir geceleri de çok hareketli.|Bebek geceleri hiç uyumuyor.
Fiyatlar tavan yaptı.|Fiyatlar en yüksek düzeye çıktı.|Ustalar tavanı yaptı.
Bugün bana çok soğuk davrandı.|Bugün bana ilgisiz davrandı.|Bugün hava çok soğuktu.
Kafamda bir ampul yandı.|Aklıma bir fikir geldi.|Salonda bir ampul yandı.
Toplantıda buzlar eridi.|Toplantıda gerginlik azaldı.|Bardakta buzlar eridi.
Zaman su gibi aktı.|Zaman çok çabuk geçti.|Musluktan su aktı.
Onun kalemi çok güçlü.|O çok iyi yazıyor.|Onun kalemi çok pahalı.
Bu haber içimi ısıttı.|Bu haber beni mutlu etti.|Bu soba odayı ısıttı.
Şirket iflasın eşiğinde.|Şirket iflas etmek üzere.|Çocuk kapının eşiğinde.
Ekonomi hasta.|Ekonomi kötü durumda.|Ekonomist hasta.
Sınıfın en parlak öğrencisi o.|Sınıfın en başarılı öğrencisi o.|Sınıfın en parlak lambası o.
Eleştiriler çok keskindi.|Eleştiriler çok acımasızdı.|Bıçaklar çok keskindi.
Bu iş boyumu aşar.|Bu işi yapacak gücüm yok.|Bu su boyumu aşar.
Aralarına duvar ördüler.|Birbirlerinden uzaklaştılar.|Bahçelerine duvar ördüler.
Haberi alınca dünyası yıkıldı.|Haberi alınca çok üzüldü.|Depremde evi yıkıldı.
Borç batağına saplandı.|Ödeyemeyeceği kadar borçlandı.|Araba çamura saplandı.
Gençler geleceğin tohumlarıdır.|Geleceği gençler kuracak.|Çiftçiler tarlaya tohum ekiyor.
Konuşması herkesi büyüledi.|Konuşması herkesi çok etkiledi.|Cadı prensesi büyüledi.
"""
OLCU = """
Okul 1 kilometre uzakta.|Okul 1000 metre uzakta.|Okul 100 metre uzakta.
Film yarım saat sürdü.|Film 30 dakika sürdü.|Film 50 dakika sürdü.
Pastanın çeyreğini yedi.|Pastanın yüzde 25'ini yedi.|Pastanın yüzde 45'ini yedi.
Bir düzine yumurta aldı.|12 yumurta aldı.|10 yumurta aldı.
Yolculuk bir gün sürdü.|Yolculuk 24 saat sürdü.|Yolculuk 14 saat sürdü.
Marketten 2 kilo un aldı.|Marketten 2000 gram un aldı.|Marketten 200 gram un aldı.
Bu köprü bir asır önce yapıldı.|Bu köprü 100 yıl önce yapıldı.|Bu köprü 10 yıl önce yapıldı.
Öğrencilerin yarısı geldi.|Öğrencilerin yüzde 50'si geldi.|Öğrencilerin yüzde 15'i geldi.
Tatil bir hafta sürecek.|Tatil 7 gün sürecek.|Tatil 5 gün sürecek.
Şişede 1,5 litre su var.|Şişede 1500 mililitre su var.|Şişede 150 mililitre su var.
Sınav 90 dakika sürüyor.|Sınav bir buçuk saat sürüyor.|Sınav iki buçuk saat sürüyor.
Satışlar iki katına çıktı.|Satışlar yüzde 100 arttı.|Satışlar yüzde 20 arttı.
Kamyon 1 ton kum taşıdı.|Kamyon 1000 kilo kum taşıdı.|Kamyon 100 kilo kum taşıdı.
Bebek bir yaşında.|Bebek 12 aylık.|Bebek 10 aylık.
Toplantı 14.00'te başlıyor.|Toplantı öğleden sonra ikide başlıyor.|Toplantı öğleden sonra dörtte başlıyor.
Kutuda üç düzine kalem var.|Kutuda 36 kalem var.|Kutuda 30 kalem var.
Nüfusun dörtte üçü oy kullandı.|Nüfusun yüzde 75'i oy kullandı.|Nüfusun yüzde 43'ü oy kullandı.
Masanın boyu 2 metre.|Masanın boyu 200 santimetre.|Masanın boyu 20 santimetre.
Bilet fiyatı yarıya indi.|Bilet fiyatı yüzde 50 düştü.|Bilet fiyatı yüzde 5 düştü.
Savaş on yıl sürdü.|Savaş 120 ay sürdü.|Savaş 100 ay sürdü.
"""
TERS = """
Ahmet Mehmet'in babasıdır.|Mehmet Ahmet'in oğludur.|Ahmet Mehmet'in oğludur.
Ayşe Fatma'dan daha uzun.|Fatma Ayşe'den daha kısa.|Ayşe Fatma'dan daha kısa.
Kedi masanın altında.|Masa kedinin üstünde.|Kedi masanın üstünde.
Ali Veli'den önce geldi.|Veli Ali'den sonra geldi.|Ali Veli'den sonra geldi.
Ev okulun solunda.|Okul evin sağında.|Ev okulun sağında.
Deniz evi Can'a sattı.|Can evi Deniz'den aldı.|Deniz evi Can'dan aldı.
Elif Zeynep'in öğretmeni.|Zeynep Elif'in öğrencisi.|Elif Zeynep'in öğrencisi.
Kitap defterden ağır.|Defter kitaptan hafif.|Kitap defterden hafif.
Ankara İstanbul'dan küçük.|İstanbul Ankara'dan büyük.|Ankara İstanbul'dan büyük.
Mert Selin'e borçlu.|Selin Mert'ten alacaklı.|Mert Selin'den alacaklı.
Cem Ece'nin kiracısı.|Ece Cem'in ev sahibi.|Cem Ece'nin ev sahibi.
Takımımız rakibi yendi.|Rakip takımımıza yenildi.|Takımımız rakibe yenildi.
"""
CIKARIM = """
Ali Veli'den uzun. Veli Can'dan uzun.|Ali Can'dan uzun.|Can Ali'den uzun.
Zehra Elif'ten yaşlı. Elif Nur'dan yaşlı.|Zehra Nur'dan yaşlı.|Nur Zehra'dan yaşlı.
Tren otobüsten hızlı. Otobüs bisikletten hızlı.|Tren bisikletten hızlı.|Bisiklet trenden hızlı.
Demir tahtadan ağır. Tahta mantardan ağır.|Demir mantardan ağır.|Mantar demirden ağır.
Bütün kediler memelidir. Pamuk bir kedidir.|Pamuk bir memelidir.|Pamuk bir memeli değildir.
Anahtar çantada. Çanta arabada.|Anahtar arabada.|Anahtar evde.
Toplantı salıdan sonraki gün.|Toplantı çarşamba günü.|Toplantı pazartesi günü.
Dün cumaydı.|Bugün cumartesi.|Bugün perşembe.
Evde ya çay ya kahve var. Çay yok.|Evde kahve var.|Evde kahve yok.
Depoda 5 kutu vardı, 2 kutu satıldı.|Depoda 3 kutu kaldı.|Depoda 7 kutu kaldı.
Yağmur yağarsa maç ertelenecek. Yağmur yağdı.|Maç ertelendi.|Maç oynandı.
Mağaza 9'da açılıyor. Saat şu an 8.|Mağaza şu an kapalı.|Mağaza şu an açık.
"""
MANTIK = """
Her öğrenci sınavı geçti.|Sınavdan kalan öğrenci yok.|Sınavı geçen öğrenci yok.
Toplantıya kimse gelmedi.|Toplantıya gelen olmadı.|Toplantıya gelmeyen olmadı.
Bu ilaç zararsız değil.|Bu ilaç zararlı.|Bu ilaç zararsız.
Onu sevmeyen yok.|Onu herkes seviyor.|Onu seven yok.
En az üç kişi geldi.|Gelenlerin sayısı üçten az değil.|Gelenlerin sayısı üçten çok değil.
Yalnızca Ayşe geldi.|Ayşe'den başka gelen olmadı.|Ayşe'den başka herkes geldi.
Kapı açık değil.|Kapı kapalı.|Kapı açık.
Bazı kuşlar uçamaz.|Uçamayan kuşlar vardır.|Uçabilen kuş yoktur.
Anlaşma imkânsız değil.|Anlaşma mümkün.|Anlaşma mümkün değil.
Hiçbir soru boş bırakılmadı.|Bütün sorular cevaplandı.|Bütün sorular boş bırakıldı.
Yağmur yağarsa maç iptal olur.|Maç iptal olmadıysa yağmur yağmamıştır.|Maç iptal olduysa yağmur yağmıştır.
Bilet almadan giremezsin.|Girmek için bilet alman gerekir.|Girdikten sonra bilet alman gerekir.
18 yaşından küçükler oy kullanamaz.|Oy kullanan herkes en az 18 yaşındadır.|18 yaşından büyük herkes oy kullanır.
Çalışmazsan kalırsın.|Geçmek için çalışman gerekir.|Çalışırsan kesin geçersin.
Ancak üye olanlar indirim alır.|Üye olmayanlar indirim alamaz.|Üye olan herkes indirim alır.
Kar yağmadıkça yol açık kalır.|Yol, kar yağana kadar açıktır.|Kar yağdıkça yol açık kalır.
Şifre yanlışsa hesap kilitlenir.|Hesap kilitlenmediyse şifre yanlış değildir.|Hesap kilitlendiyse şifre yanlıştır.
İzin gelmeden inşaat başlamaz.|İnşaat izin geldikten sonra başlayabilir.|İnşaat izin gelmeden önce başlar.
"""
ILISKI = {
    "Ülke → başkent": "Türkiye Ankara, Almanya Berlin, Fransa Paris, İtalya Roma, İspanya Madrid, Yunanistan Atina, Japonya Tokyo, Çin Pekin, Rusya Moskova, İngiltere Londra, Mısır Kahire, İran Tahran",
    "Ülke → para birimi": "ABD dolar, Türkiye lira, Japonya yen, İngiltere sterlin, Rusya ruble, Çin yuan, İsviçre frank, Meksika peso, Hindistan rupi, Macaristan forint, İsveç kron, Azerbaycan manat",
    "Zıt anlam": "büyük küçük, uzun kısa, sıcak soğuk, açık kapalı, hızlı yavaş, eski yeni, ağır hafif, zengin fakir, güçlü zayıf, dolu boş, kalın ince, kolay zor",
    "Eril → dişil": "kral kraliçe, baba anne, erkek kadın, oğul kız, amca hala, dayı teyze, dede nine, ağabey abla, damat gelin, prens prenses, horoz tavuk, koç koyun",
    "Tekil → çoğul": "ev evler, kitap kitaplar, araba arabalar, çocuk çocuklar, şehir şehirler, okul okullar, kalem kalemler, ağaç ağaçlar, kuş kuşlar, doktor doktorlar, masa masalar, yol yollar",
    "Mastar → geçmiş": "gitmek gitti, gelmek geldi, okumak okudu, yazmak yazdı, almak aldı, vermek verdi, görmek gördü, içmek içti, koşmak koştu, uyumak uyudu, satmak sattı, açmak açtı",
    "Meslek → yer": "doktor hastane, öğretmen okul, hâkim mahkeme, aşçı mutfak, çiftçi tarla, işçi fabrika, oyuncu tiyatro, garson restoran, imam cami, kaptan gemi, asker kışla, pilot uçak",
    "Neden → sonuç": "yağmur sel, ateş duman, virüs hastalık, kıvılcım yangın, kuraklık kıtlık, hız kaza, sigara kanser, gece karanlık, yorgunluk uyku, deprem yıkım, savaş göç, zam enflasyon",
}


def uclu(ad, metin, n):
    satir = [s.split("|") for s in metin.strip().splitlines()]
    assert len(satir) == n and all(len(s) == 3 and len(set(s)) == 3 for s in satir), ad
    return [dict(id=f"{ad}{i:02}", anchor=a, positive=p, negative=q) for i, (a, p, q) in enumerate(satir, 1)]


veri = {
    "aciklama": "TR-EmbedEval 4. görev eki: deyim, mecaz, ölçü, ters ilişki, çıkarım, mantık ve ilişki çiftleri",
    "surum": "1.0",
    "uclu": {
        "Deyim": uclu("deyim", DEYIM, 24), "Mecaz": uclu("mecaz", MECAZ, 20), "Ölçü ve oran": uclu("olcu", OLCU, 20),
        "Ters ilişki": uclu("ters", TERS, 12), "Çıkarım": uclu("cikarim", CIKARIM, 12), "Mantık": uclu("mantik", MANTIK, 18),
    },
    "iliski": {k: [c.split() for c in v.split(", ")] for k, v in ILISKI.items()},
}
assert all(len(v) == 12 and all(len(c) == 2 for c in v) for v in veri["iliski"].values())
if __name__ == "__main__":
    yol = Path(__file__).parent / "veri" / "bilgi_mantik_v1.json"
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1) + "\n")
    print(yol, {k: len(v) for k, v in veri["uclu"].items()}, {k: len(v) for k, v in veri["iliski"].items()})
