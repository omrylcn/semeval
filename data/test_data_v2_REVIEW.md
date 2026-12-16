# SemEval 2.1 Türkçe okuma listesi

Her görevden 20 örnek, toplam 80 örnek. Kaynak sürümü [test_data_v2.json](test_data_v2.json).

Her örnekte görev yanıtını ve doğallığı işaretle. **D** doğal, **Y** yapay veya zorlama, **?** kararsız. Sorunlu ifadeyi ya da şüpheli bilgiyi kısa bir notla belirt. Örnek `örnek kimliği · A=2, B=0 · Y · B pasajı kalıp gibi`.

Yanıtları bu dosyaya yazabilir veya yalnızca örnek kimliğiyle birlikte paylaşabilirsin. Atladığın örneklerde alanları boş bırak.

## 1. Arama

Her pasajı soruya göre puanla. **2** yanıtlıyor, **1** kısmen yanıtlıyor, **0** yanıtlamıyor, **?** kararsız. Doğallık için soru ve pasajların bütününe bak, sorunlu kısmı notta belirt.

### `q22`

**Soru** tansiyon hastası günde kaç gram tuz yiyebilir

- **A** Danışanlarıma tansiyon için en çok DASH tipi beslenmeyi öneriyorum. Tabağın yarısı sebze, yanında tam tahıl ya da baklagil; ara öğünde meyve, yoğurt, bir avuç çiğ kuruyemiş. Kırmızı eti haftada bir iki kezle sınırlıyoruz, şekerli içecekleri ve şarküteri ürünlerini neredeyse tamamen çıkarıyoruz. Bu modele sodyum kısıtlaması da eklendiğinde kan basıncındaki düşüşün daha belirgin olduğunu gösteren çalışmalar var.
- **B** Hocam merhaba, tansiyonum genelde 9'a 6 civarında, ayağa kalkınca gözlerim kararıyor diye yazmışsınız. 90/60 mmHg'nin altındaki değerler düşük tansiyon olarak kabul edilir; belirti yoksa genellikle tedavi gerekmez. Sizdeki tablo ani pozisyon değişikliğine bağlı olabilir. Yeterli sıvı almanız, yataktan yavaş kalkmanız faydalı olur; hekiminiz uygun görürse tuz alımınızı biraz artırmanızı da önerebilir. Bayılma olursa mutlaka muayene olun.
- **C** Dünya Sağlık Örgütü, yetişkinlerin günlük tuz tüketiminin 5 gramı, yani yaklaşık bir silme çay kaşığını aşmamasını öneriyor. Türkiye'de ise ortalama tüketim bu miktarın oldukça üzerinde. Kardiyologlar, tansiyon hastalarında tuzun azaltılmasının ilaç tedavisine ek olarak kan basıncını birkaç mmHg düşürebildiğini hatırlatıyor ve sofradan tuzluğu kaldırmayı, ekmek, turşu, salamura peynir ve hazır çorbayı sınırlamayı öneriyor.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q35`

**Soru** insanlar neden hep kendi fikrine uyan haberlere inanıp gerisini yalan sayıyor

- **A** Kafamızda bir kanaat oluştuğunda onu destekleyen haberleri daha kolay fark ediyor, daha iyi hatırlıyor ve daha inandırıcı buluyoruz; karşıt kanıtları ise ya görmezden geliyor ya da kaynağını sorgulamaya başlıyoruz. Psikologlar buna doğrulama yanlılığı diyor. Siyaset, sağlık ya da futbol fark etmiyor: konu kimliğimize ne kadar yakınsa yanlılık da o kadar güçleniyor. En zekice argüman bile, yanlış tarafta duruyorsa bize zayıf görünebiliyor.
- **B** Bilişsel çelişki (bilişsel uyumsuzluk), kişinin birbiriyle bağdaşmayan iki inanca sahip olduğunda ya da davranışı tutumlarıyla ters düştüğünde yaşadığı psikolojik gerilimdir. Kavramı 1957'de ortaya koyan Leon Festinger'e göre insanlar bu gerilimi azaltmak için ya davranışlarını değiştirir ya da tutumlarını yaptıklarına uyacak biçimde yeniden yorumlar. Festinger, kişilerin uyumsuzluğu artıracak bilgilerle karşılaşmaktan kaçınma eğiliminde olduğunu da öne sürmüştür.
- **C** Twitter üzerinde siyasi içerik paylaşan 48 bin kullanıcının etkileşim ağını inceleyen bu araştırmanın bulguları, kullanıcıların büyük ölçüde benzer görüşteki hesapları takip ettiğini ve onların paylaşımlarını yaydığını, öneri algoritmalarının da bu örüntüyü pekiştirerek karşıt görüşlere maruz kalmayı azalttığını göstermektedir. Ortaya çıkan yankı odaları, kutuplaşmayı derinleştirmekte ve doğrulanmamış bilginin grup içinde hızla dolaşmasını kolaylaştırmaktadır.
- **D** Grup düşüncesi, uyumun ve oybirliğinin aşırı önemsendiği gruplarda üyelerin eleştirel değerlendirmeyi bırakarak hatalı kararlara varması durumudur. Kavramı geliştiren Irving Janis, Domuzlar Körfezi çıkarması gibi dış politika başarısızlıklarını incelemiştir. Yenilmezlik yanılsaması, muhalif görüşlerin baskılanması ve oybirliği yanılsaması tipik belirtiler arasında sayılır.
- **E** Dunning ve Kruger'ın 1999'daki çalışmasında mantık, dilbilgisi ve mizah testlerinde en düşük puanı alan katılımcılar, kendi performanslarını ortalamanın oldukça üzerinde tahmin etti. Araştırmacılara göre bunun nedeni, bir alandaki beceri eksikliğinin kişinin kendi hatalarını fark etmesini de engellemesi. Bilgisi arttıkça insanlar kendilerini daha gerçekçi, hatta bazen olduğundan düşük değerlendirmeye başlıyor.

A `___` · B `___` · C `___` · D `___` · E `___` · Doğallık `___` · Not `___`

### `q18`

**Soru** internetten aldığım montu iade süresi kaç gün

- **A** Mağazadan aldığım pantolonu ertesi gün iade etmek istedim, kasadaki çalışan 'sadece değişim yapıyoruz' dedi. Araştırdım, mağazadan yüz yüze yapılan alışverişlerde ayıpsız bir ürünü iade etmek gibi yasal bir hak yokmuş. İade ya da değişim tamamen mağazanın kendi politikasına bağlı. Fişin arkasında ya da kasada yazan kurala bakmak lazım; bazı markalar 30 gün iade kabul ediyor, bazıları sadece değişim yapıyor.
- **B** Her internet alışverişinde koşulsuz iade yok, bunu bilmeyen çok. Size özel ölçüyle diktirilen ya da üzerine isim yazdırılan ürünler, çabuk bozulan gıdalar, ambalajı açılmış kozmetik ve iç çamaşırı gibi hijyen ürünleri, açılmış yazılım ve dijital içerik iade edilemiyor. Uçak bileti, otel rezervasyonu gibi belirli bir tarihe bağlı hizmetler de kapsam dışında. Normal bir giysi ya da ayakkabıda ise bu istisnalar geçerli değil.
- **C** Mesafeli satışlarda, yani internet, telefon ya da katalog üzerinden yapılan alışverişlerde tüketici, ürünü teslim aldığı günden itibaren on dört gün içinde hiçbir gerekçe göstermeden ve cezai şart ödemeden sözleşmeden cayabilir. Bu süre içinde satıcıya cayma bildiriminde bulunmak yeterlidir. Satıcı, bildirim kendisine ulaştıktan sonra on dört gün içinde ödenen bedeli iade etmek zorundadır. Ürün satıcının anlaşmalı kargo firmasıyla geri gönderilirse iade masrafı tüketiciden istenemez.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q20`

**Soru** şeker hastalığının ilk belirtileri neler

- **A** Kan şekeriniz yükseldiğinde vücudunuz çoğu zaman bazı sinyaller verir: sık sık idrara çıkma, özellikle gece tuvalete kalkma, sürekli susama ve ağız kuruluğu. Bunlara açıklanamayan kilo kaybı, halsizlik, bulanık görme, ciltte kaşıntı ve yaraların geç iyileşmesi eşlik edebilir. Tip 2 diyabette yakınmalar yıllarca hafif seyredebildiğinden hastalık çoğu zaman rutin kan tahliliyle fark edilir. Bu yakınmalardan birkaçını yaşıyorsanız aile hekiminize başvurun.
- **B** Tanı ölçütleri: En az sekiz saatlik açlık sonrası plazma glukozu ≥126 mg/dL; 75 g oral glukoz tolerans testinde 2. saat plazma glukozu ≥200 mg/dL; HbA1c ≥%6,5; ya da klasik hiperglisemi yakınmaları olan bir hastada rastgele plazma glukozu ≥200 mg/dL. Bu ölçütlerden biri diyabet tanısı için yeterlidir. Belirgin hiperglisemisi olmayan hastalarda sonucun ayrı bir günde tekrarlanan testle doğrulanması önerilir.
- **C** Diyabetli hastalarda ayak bakımı: Ayaklarınızı her gün ılık suyla yıkayın, özellikle parmak aralarını iyice kurulayın. Tabanınızı her gün bir ayna yardımıyla kontrol edin; kızarıklık, nasır, çatlak ya da yara fark ederseniz hekiminize gösterin. Tırnaklarınızı düz kesin, nasırları kendiniz kesmeyin. Çıplak ayakla yürümeyin, dikişsiz çorap ve ayağınızı sıkmayan ayakkabı tercih edin.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q1`

**Soru** BIST 100 endeksinin son durumu nedir?

- **A** New York borsası günü sert düşüşle kapattı. Teknoloji hisselerindeki satış baskısıyla Nasdaq endeksi yüzde 2,1, S&P 500 yüzde 1,4 geriledi; Dow Jones ise yüzde 0,8 kayıpla günü tamamladı. Yatırımcılar, yapay zekâ şirketlerinin değerlemelerinin fazla yükseldiği endişesiyle kâr satışına yöneldi. Oynaklık endeksi VIX son iki ayın zirvesine çıktı.
- **B** BIST 100 endeksi günü yüzde 2.8 artışla 8.450 seviyesinden kapattı. Bankacılık endeksi günün yıldızı oldu. Yabancı yatırımcılar net alıcı konumundaydı.
- **C** BIST 100, Borsa İstanbul'da işlem gören şirketler arasından seçilen 100 payın performansını ölçen endekstir. Endekse girecek paylar, halka açıklık oranı, piyasa değeri ve işlem hacmi gibi ölçütlere göre dönemsel olarak yapılan değişikliklerle belirlenir. Her payın ağırlığı, fiilen dolaşımdaki kısmının piyasa değerine göre hesaplanır. Endeksin hem fiyat hem de temettüleri hesaba katan getiri versiyonu yayımlanır.
- **D** Borsa İstanbul'da işlem gören şirketlerin toplam piyasa değeri 7.2 trilyon TL'ye ulaştı. Yabancı yatırımcı oranı yüzde 45 seviyesinde.
- **E** Teknik analizde direnç seviyesi 8.500'de görülüyor. Bu seviye aşılırsa BIST 100'ün 9.000'e doğru yükseliş potansiyeli var. RSI göstergesi 65 seviyesinde.

A `___` · B `___` · C `___` · D `___` · E `___` · Doğallık `___` · Not `___`

### `q15`

**Soru** 4 yıllık işçiyi çıkarırken kaç hafta önceden haber vermek gerekiyor

- **A** Belirsiz süreli iş sözleşmesini feshetmek isteyen taraf, durumu karşı tarafa önceden bildirmek zorundadır. Bildirim süreleri işçinin o işyerindeki kıdemine göre belirlenir: altı aydan az çalışmışsa iki hafta, altı aydan bir buçuk yıla kadar dört hafta, bir buçuk yıldan üç yıla kadar altı hafta, üç yıldan fazla çalışmışsa sekiz hafta. Bu sürelere uymayan işveren, süreye ait ücreti ihbar tazminatı olarak öder. Süreler sözleşmeyle artırılabilir, azaltılamaz.
- **B** Kıdem tazminatına hak kazanabilmek için aynı işverene bağlı olarak en az bir yıl çalışmış olmak gerekir. İşçinin kendi isteğiyle işten ayrılması halinde kural olarak bu tazminat ödenmez. Ancak işçinin sözleşmeyi haklı bir nedene dayanarak feshetmesi, muvazzaf askerlik görevi nedeniyle ayrılması, emeklilik ya da yaşlılık aylığı almak için işten çıkması veya kadın işçinin evlendiği tarihten itibaren bir yıl içinde kendi isteğiyle ayrılması durumunda tazminat hakkı saklıdır.

A `___` · B `___` · Doğallık `___` · Not `___`

### `q8`

**Soru** Halka arz edilecek şirketler hangileri?

- **A** Halka arz tarihi açıklanan Tuzla Yazılım, 2 milyar TL değerlemeyle Borsa İstanbul'da işlem görmeye başlayacak. Talep toplama önümüzdeki hafta başlıyor.
- **B** Halka arza katılmak için ne gerekiyor? Bir banka ya da aracı kurumda yatırım hesabınızın bulunması yeterlidir. Talep toplama günlerinde mobil uygulamada halka arz menüsüne girip katılmak istediğiniz arzı seçer, lot sayısını ve ödeme yöntemini belirlersiniz. Talep ettiğiniz tutar hesabınızda bloke edilir; dağıtım tamamlanınca size düşen payların bedeli tahsil edilir, kalan blokaj kaldırılır.
- **C** Uzun yıllardır borsada işlem gören bir gıda şirketinin hâkim ortağı, payları Borsa İstanbul kotundan çıkarmak için pay alım teklifinde bulunacağını açıkladı. SPK'ya yapılan başvuruya göre teklif, son altı ayın ortalama fiyatının üzerinde bir fiyattan yapılacak. Süreç tamamlandığında şirketin payları borsada işlem görmeyecek; teklife katılmayan yatırımcılar paylarını borsa dışında tutmaya devam edebilecek.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q46`

**Soru** Mevduat faizi yüzde 45, enflasyon yüzde 60 ise param gerçekte artıyor mu?

- **A** Yüksek enflasyon ortamında tüketicilerin satın alma gücü azalır. Sabit gelirli vatandaşlar en çok etkilenen kesimdir. Devlet, enflasyonla mücadele için sıkı maliye politikası uygulamaktadır.
- **B** Bankalar mevduat faizlerinde yeni bir yükseliş dalgası başlattı. 32 gün vadeli TL mevduatta bazı bankalar yeni müşterilere 'hoş geldin' kampanyalarıyla yüzde 50'ye varan oranlar sunarken, mevcut müşterilere verilen oranlar bunun birkaç puan altında kaldı. Uzmanlar, kampanya faizlerinin genellikle belirli bir tutar sınırı ve yalnızca ilk vade için geçerli olduğunu hatırlatıyor.
- **C** Hesap basit aslında. Bankanın verdiği faiz yüzde 45, fiyatlar yılda yüzde 60 artıyorsa paran rakam olarak büyüyor ama alım gücün küçülüyor. Kabaca 45 eksi 60, yani eksi 15 puan; doğru formülle (1,45 / 1,60) − 1 hesaplarsan yaklaşık yüzde 9,4'lük bir reel kayıp çıkıyor. Bu duruma negatif reel faiz deniyor. Bir yıl sonra hesabında daha çok lira olur ama o parayla bugünkünden daha az şey alırsın.
- **D** Bu çalışmada, nominal faiz oranlarının beklenen enflasyondaki değişimlere bire bir uyum sağladığını öngören Fisher hipotezi Türkiye verileriyle sınanmaktadır. 2006-2022 dönemine ait aylık mevduat faizi ve enflasyon serileri eşbütünleşme yöntemleriyle incelenmiştir. Uzun dönemde iki değişken arasında pozitif ve anlamlı bir ilişki bulunmakla birlikte katsayının birden küçük çıkması, faizlerin enflasyonu tam olarak telafi etmediğine ve hipotezin ancak zayıf biçimde geçerli olduğuna işaret etmektedir.

A `___` · B `___` · C `___` · D `___` · Doğallık `___` · Not `___`

### `q33`

**Soru** meclise girmek için seçim barajı yüzde kaç

- **A** Mart 2022'de TBMM'de kabul edilen seçim kanunu değişikliğiyle milletvekili genel seçimlerindeki ülke geneli baraj yüzde 10'dan yüzde 7'ye indirildi. Böylece bir partinin mecliste temsil edilebilmesi için Türkiye genelinde geçerli oyların en az yüzde 7'sine ulaşması yeterli hale geldi. İttifak kuran partilerde barajın aşılıp aşılmadığına ittifakın toplam oyu üzerinden bakılıyor; bağımsız adaylar ise bu sınırdan etkilenmiyor.
- **B** Yüzde 10'luk ülke barajı ilk kez 1983 genel seçimlerinde uygulandı ve uzun yıllar Avrupa'daki en yüksek seçim barajlarından biri olarak eleştirildi. Barajın etkisi en çarpıcı biçimde 2002 seçimlerinde görüldü: yalnızca iki parti barajı aşabildi ve geçerli oyların yaklaşık yüzde 46'sı mecliste temsil edilemedi. Bazı siyasi hareketler bu dönemde adaylarını bağımsız olarak göstererek barajı aşmanın yolunu aradı.

A `___` · B `___` · Doğallık `___` · Not `___`

### `q4`

**Soru** Temettü ödeyen bankalar hangileri?

- **A** Temettü dağıtımında en cömert şirketler listesinde enerji ve bankacılık sektörü öne çıkıyor. Akçay Bankası hisse başına 1,5 TL temettü dağıtacağını açıkladı.
- **B** BDDK, salgının ekonomik etkilerine karşı bankaların sermaye yapısını korumak amacıyla 2020 yılında bankaların nakit kâr payı dağıtımına sınırlama getirmişti. Bu nedenle o yıl genel kurulunu yapan bankaların büyük çoğunluğu dağıtım yapmayarak kârını yedek akçe olarak bünyesinde tuttu. Sınırlamalar sonraki yıllarda kademeli olarak gevşetildi, ancak dağıtım öncesinde kurumun görüşünün alınması uygulaması bir süre daha devam etti.

A `___` · B `___` · Doğallık `___` · Not `___`

### `q27`

**Soru** geceleri uyuyamıyorum ilaçsız ne yapabilirim

- **A** Uyurgezerlik, uykuda konuşma ve gece terörü gibi uyku sırasında ortaya çıkan istem dışı davranışlara parasomni denir. Bu durumlar özellikle çocuklarda sıktır ve çoğu ergenlikle birlikte kendiliğinden azalır. Uyurgezerlik genellikle gecenin ilk üçte birinde, derin uykudan kısmi uyanma sırasında görülür; kişi sabah olanları hatırlamaz. Uyurgezen birini zorla uyandırmaya çalışmak yerine sakince yatağına yönlendirmek önerilir. Merdiven başlarına kapı koymak ve pencereleri kilitlemek yaralanma riskini azaltır. Yetişkinlikte başlayan ya da sıklaşan ataklar için nörolojik değerlendirme gerekebilir.
- **B** Uykuya dalmakta zorlanıyorsanız ilaca başvurmadan önce uyku alışkanlıklarınızı gözden geçirin. Hafta sonu dahil her gün aynı saatte yatıp kalkın. Yatak odanızı karanlık, sessiz ve serin tutun; yatmadan önceki bir saatte telefon ve bilgisayar ekranına bakmayın. Yirmi dakika içinde uyuyamazsanız yataktan kalkın, loş ışıkta sakin bir şeyle uğraşın, uykunuz gelince geri dönün. Gündüz uzun şekerlemelerden ve akşam ağır yemeklerden kaçının. Sorun üç aydan uzun sürüyorsa uykusuzluğa yönelik bilişsel davranışçı terapi en etkili seçeneklerden biridir.
- **C** 8 aylık oğlum gece iki saatte bir uyanıyor, emzirmeden uyumuyordu. Uyku danışmanının önerisiyle akşam rutinine başladık: banyo, pijama, loş ışıkta kitap, sonra yatak. Onu uykulu ama uyanıkken beşiğe koymaya çalışıyoruz ki kendi kendine uykuya dalmayı öğrensin. İlk hafta zor geçti ama gece uyanmaları azaldı. Her bebek farklı tabii, bize iyi geldi.
- **D** Akşam altıda içtiğim filtre kahvenin gece ikide beni neden uyanık tuttuğunu öğrenince şaşırdım. Kafeinin vücuttan yarısının atılması ortalama beş saat sürüyormuş, bu süre kişiden kişiye üç ila yedi saat arasında değişiyor. Yani akşam içilen kahvenin önemli bir kısmı yatarken hâlâ kanınızda oluyor. Ben artık öğleden sonra ikiden sonra kahve ve siyah çay içmiyorum, uykuya dalmam belirgin şekilde kolaylaştı.

A `___` · B `___` · C `___` · D `___` · Doğallık `___` · Not `___`

### `q36`

**Soru** peribacaları nasıl oluştu

- **A** Derinkuyu'ya inerken ilk fark ettiğim şey serinlik oldu, dışarısı otuz derece ama içerisi buz gibi. Yumuşak volkanik kayanın içine oyulmuş katlar aşağıya doğru iniyor: ahırlar, şarap işlikleri, su kuyuları, havalandırma bacaları, hatta küçük bir şapel. Geçitler bazen o kadar dar ki eğilerek yürümek gerekiyor. Girişleri kapatmak için kullanılan değirmen taşı biçimindeki koca sürgü taşları hâlâ yerinde duruyor.
- **B** Peribacalarının hikâyesi milyonlarca yıl önce Erciyes, Hasandağı ve Göllüdağ'ın püskürttüğü kül ve lavlarla başlar. Bölgeyi kalın katmanlar halinde örten küller zamanla sıkışarak yumuşak bir kaya olan tüfe dönüştü. Yağmur, rüzgâr ve donma-çözülme bu tüfü aşındırırken, üstteki daha sert kaya parçaları altlarındaki tüfü korudu. Sonuçta tepesinde şapka gibi bir taş taşıyan konik kayalar ortaya çıktı. Göreme çevresindeki vadiler bu oluşumların en yoğun görüldüğü yerlerdir.
- **C** Kapadokya'da kaya oyma otellerin sayısı son yıllarda hızla arttı. Ancak bölgenin koruma statüsü nedeniyle peribacalarına ve kayalara yapılacak her türlü müdahale izne tabi. Koruma bölge kurulunun onayı alınmadan yapılan kazı, ek oda ya da teras gibi uygulamalar için yıkım kararı verilebiliyor. Göreme'de yapılan son denetimlerde bazı işletmelerde izinsiz eklentiler tespit edildi. Turizmciler kuralların netleştirilmesini isterken, uzmanlar kontrolsüz yapılaşmanın zaten hassas olan kaya oluşumlarını tehdit ettiğini vurguluyor.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q17`

**Soru** Boşandıktan sonra çocuğun masrafları için eski eşimden her ay para isteyebilir miyim?

- **A** Boşanmayla birlikte üç ayrı nafaka türü gündeme gelir. Tedbir nafakası, dava sürerken eşin ve çocukların geçimi için hükmedilir. Yoksulluk nafakası, boşanma yüzünden yoksulluğa düşecek ve kusuru daha ağır olmayan eşe ödenir. İştirak nafakası ise velayet kendisine verilmeyen ebeveynin, çocuğun bakım, eğitim ve sağlık giderlerine gücü oranında katılmak için her ay ödediği tutardır; kural olarak çocuk ergin oluncaya kadar sürer ve ekonomik koşullar değişirse artırılması istenebilir.
- **B** Yardım nafakası, aile bireyleri arasındaki dayanışmanın hukuki karşılığıdır. Herkes, yardım etmediği takdirde yoksulluğa düşecek olan üstsoyu ve altsoyu ile kardeşlerine nafaka vermekle yükümlüdür. Örneğin geliri olmayan yaşlı bir anne, geçimi için yetişkin çocuklarına karşı dava açabilir. Nafaka, alacaklının geçimi için gerekli olan ve yükümlünün mali gücüyle orantılı bir miktar olarak belirlenir; kardeşler ancak refah içindeyse sorumlu tutulur.

A `___` · B `___` · Doğallık `___` · Not `___`

### `q14`

**Soru** 1 yılı doldurmadan istifa edersem tazminat alır mıyım

- **A** Kıdem tazminatına hak kazanabilmek için aynı işverene bağlı olarak en az bir yıl çalışmış olmak gerekir. İşçinin kendi isteğiyle işten ayrılması halinde kural olarak bu tazminat ödenmez. Ancak işçinin sözleşmeyi haklı bir nedene dayanarak feshetmesi, muvazzaf askerlik görevi nedeniyle ayrılması, emeklilik ya da yaşlılık aylığı almak için işten çıkması veya kadın işçinin evlendiği tarihten itibaren bir yıl içinde kendi isteğiyle ayrılması durumunda tazminat hakkı saklıdır.
- **B** Yeni başladığım işte deneme süresindeyken çıkarıldım, tazminat alamaz mıyım diye sormuşsunuz. Maalesef deneme süresinde taraflar sözleşmeyi bildirim süresi beklemeden ve tazminatsız sona erdirebiliyor. Deneme süresi en fazla iki ay olabilir, toplu iş sözleşmesi varsa dört aya kadar uzatılabilir. Ama çalıştığınız günlerin ücretini ve varsa fazla mesai alacağınızı mutlaka isteyin, o haklar saklı.
- **C** Kıdem tazminatı tavanı, memur maaş katsayısındaki değişime bağlı olarak yılda iki kez, Ocak ve Temmuz aylarında güncelleniyor. Hesaplamada işçinin her tam çalışma yılı için otuz günlük giydirilmiş brüt ücreti esas alınıyor; yol, yemek ve düzenli ikramiyeler de ücrete ekleniyor. Brüt ücreti tavanın üzerinde olan çalışanlar ise tavan tutar üzerinden ödeme alıyor. Tazminattan yalnızca damga vergisi kesiliyor.
- **D** İşe girerken imzalattıkları eğitim taahhütnamesinde 'iki yıl dolmadan ayrılırsam eğitim masrafını öderim' yazıyordu. 1 yıl olmadan istifa edersem gerçekten ödemem gerekir mi diye avukata sordum. Gerçekten yapılmış ve belgelenmiş eğitim giderleri için böyle bir taahhüdün geçerli olabileceğini, ancak tutarın çalışılan süreyle orantılı olarak indirilmesi gerektiğini söyledi. Şişirilmiş rakamları mahkeme kabul etmiyormuş.

A `___` · B `___` · C `___` · D `___` · Doğallık `___` · Not `___`

### `q21`

**Soru** HbA1c kaç olunca diyabet sayılır

- **A** Tanı ölçütleri: En az sekiz saatlik açlık sonrası plazma glukozu ≥126 mg/dL; 75 g oral glukoz tolerans testinde 2. saat plazma glukozu ≥200 mg/dL; HbA1c ≥%6,5; ya da klasik hiperglisemi yakınmaları olan bir hastada rastgele plazma glukozu ≥200 mg/dL. Bu ölçütlerden biri diyabet tanısı için yeterlidir. Belirgin hiperglisemisi olmayan hastalarda sonucun ayrı bir günde tekrarlanan testle doğrulanması önerilir.
- **B** Uzmanlar, kan şekeri normalin üzerinde olduğu halde henüz hastalık eşiğine ulaşmayan prediyabetlilerin sayısının hızla arttığı uyarısında bulundu. Açlık kan şekerinin 100 ile 125 mg/dL arasında ya da HbA1c'nin yüzde 5,7 ile 6,4 arasında olması bu tabloya işaret ediyor. Haftada 150 dakika tempolu yürüyüş ve vücut ağırlığının yüzde 5-7'si kadar kilo verilmesiyle diyabete geçiş riskinin belirgin şekilde azaldığı biliniyor.
- **C** Gebelik sırasında ortaya çıkan gebelik diyabeti çoğu zaman belirgin bir şikâyete yol açmaz; bu yüzden daha önce diyabet tanısı olmayan gebelere 24 ile 28. haftalar arasında oral glukoz tolerans testi önerilir. Tedavi edilmeyen gebelik diyabeti bebeğin iri doğmasına ve doğumda komplikasyonlara yol açabilir. Testten önce hekiminizin önerdiği süre kadar aç kalmanız gerekir.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q40`

**Soru** Bitkiler güneş ışığıyla kendi besinlerini nasıl yapar?

- **A** Fotosentez sırasında yapraktaki kloroplastlarda bulunan klorofil, güneş ışığını soğurur. Bitki bu enerjiyi kullanarak yapraklarındaki gözeneklerden aldığı karbondioksiti ve kökleriyle topraktan çektiği suyu birleştirir; sonuçta glikoz oluşur, yan ürün olarak da oksijen havaya verilir. Üretilen glikoz bitkinin hem enerji kaynağı hem de selüloz ve nişasta gibi maddelerin yapı taşıdır.
- **B** Sonbaharda yapraklar neden sararıyor? Günler kısalıp hava soğuyunca ağaç yapraktaki klorofili yenilemeyi bırakıyor. Yeşil renk çekildikçe yaz boyunca orada olan ama klorofilin baskın renginden görünmeyen sarı ve turuncu karotenoidler ortaya çıkıyor. Akçaağaç gibi bazı türlerde ise sonbaharda yeni üretilen antosiyaninler yaprakları kırmızıya boyuyor.
- **C** Okyanus tabanındaki hidrotermal bacaların çevresinde, güneş ışığı hiç ulaşmadığı halde zengin bir yaşam vardır. Buradaki besin zincirinin temelini, bacalardan çıkan hidrojen sülfür gibi kimyasalları oksitleyerek elde ettikleri enerjiyle karbondioksitten organik madde üreten bakteriler oluşturur. Kemosentez adı verilen bu süreç sayesinde dev tüp solucanları, midyeler ve karidesler ışıksız bir ortamda yaşayabilir.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q31`

**Soru** Marx'a göre fabrika işçisi neden yaptığı işe ve ürettiği mala yabancı hale gelir?

- **A** Max Weber'e göre modern toplumu belirleyen süreç rasyonelleşmedir ve bu sürecin en tipik örgütlenme biçimi bürokrasidir. Yazılı kurallar, hiyerarşik yetki yapısı, uzmanlaşma ve kişisel olmayan ilişkiler üzerine kurulan bürokrasi teknik açıdan en verimli yönetim biçimidir. Ancak Weber, bu düzenin bireyi içine hapseden bir 'demir kafes'e dönüşebileceği konusunda da uyarmıştır.
- **B** Pierre Bourdieu, toplumsal eşitsizliğin yalnızca ekonomik sermayeyle açıklanamayacağını savunur. Aileden edinilen dil, beğeni, eğitim ve kültürel birikimi kapsayan kültürel sermaye, okul sisteminde avantaj sağlayarak sınıfsal konumların kuşaktan kuşağa aktarılmasına aracılık eder. Bourdieu bu çerçeveye ilişki ağlarından oluşan sosyal sermayeyi ve sembolik sermayeyi de ekler.
- **C** Marx'ın 1844 El Yazmaları'nda geliştirdiği çözümlemeye göre ücretli emek koşullarında işçi, ürettiği nesneye sahip olmaz; ortaya koyduğu ürün ona ait olmayan, karşısında bağımsız bir güç olarak duran bir şeye dönüşür. Ne üreteceğine ve nasıl üreteceğine karar veremeyen, çalışmayı yalnızca geçimini sağlamanın aracı olarak yaşayan işçi böylece emek sürecine, kendi insani özüne ve diğer insanlara da yabancılaşır.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q38`

**Soru** baştan sona Türkiye'de kalan en uzun nehir

- **A** Fırat, Erzurum yöresinden doğan Karasu ile Ağrı dolaylarından gelen Murat suyunun Keban yakınlarında birleşmesiyle oluşur. Güneydoğu Anadolu'yu geçtikten sonra Suriye ve Irak topraklarına girer, Dicle ile birleşerek Şattülarap adını alır ve Basra Körfezi'ne dökülür. Türkiye kesiminde Keban, Karakaya ve Birecik barajlarıyla birlikte, Adıyaman ile Şanlıurfa arasında kurulan ve GAP'ın en büyük yapısı olan Atatürk Barajı bu nehir üzerindedir.
- **B** Kızılırmak, Sivas'ın kuzeydoğusundaki Kızıldağ'ın eteklerinden doğar. İç Anadolu'da geniş bir yay çizerek Kayseri, Nevşehir, Kırşehir ve Kırıkkale topraklarından geçtikten sonra Bafra yakınlarında Karadeniz'e dökülür. Yaklaşık 1.355 kilometrelik uzunluğuyla, tamamı ülke sınırları içinde akan en uzun ırmaktır. Antik çağda Halys adıyla bilinen nehir üzerinde Hirfanlı, Kesikköprü ve Altınkaya gibi barajlar bulunur.

A `___` · B `___` · Doğallık `___` · Not `___`

### `q29`

**Soru** Çalışanlara zam yapmak neden uzun vadede işe bağlılığı artırmıyor?

- **A** Herzberg'in 1950'lerin sonunda mühendis ve muhasebecilerle yaptığı görüşmelerden çıkan sonuç şaşırtıcıydı: insanları işten soğutan şeylerle işe bağlayan şeyler aynı değildi. Ücret, iş güvencesi, çalışma koşulları, şirket politikaları gibi hijyen faktörleri yetersiz kaldığında hoşnutsuzluk doğuyor; ancak bunlar düzeltildiğinde çalışan sadece şikâyet etmeyi bırakıyor, daha istekli hale gelmiyor. Kalıcı isteği başarma duygusu, takdir, sorumluluk ve işin kendisi gibi motive edici unsurlar yaratıyor.
- **B** 'Sessiz istifa' kavramı 2022'de sosyal medyada yayılarak gündeme geldi. Kavram, işi bırakmadan yalnızca görev tanımındaki işi yapan, mesai dışında e-postalara bakmayan ve ekstra sorumluluk üstlenmeyen çalışanları anlatıyor. Bazı yöneticiler bunu bağlılık kaybının işareti olarak görürken, destekçileri iş ile özel hayat arasına sınır çizmenin gayet normal olduğunu savunuyor.
- **C** Öz-belirleme kuramı, içsel motivasyonun özerklik, yeterlik ve ilişkili olma gereksinimlerinin karşılanmasına dayandığını öne sürer. Deci'nin 1971'deki deneyinde, bulmaca çözmek için para ödenen katılımcıların ödeme kesildikten sonra bulmacalara ödül almayanlardan daha az zaman ayırdığı görülmüştür. Bu bulgu, dışsal ödüllerin bazı durumlarda kişinin işten aldığı içsel hazzı zayıflatabileceğini göstermektedir.

A `___` · B `___` · C `___` · Doğallık `___` · Not `___`

### `q42`

**Soru** deprem çantasına neler konur

- **A** Zorunlu deprem sigortası (DASK) neyi karşılar? Poliçe, depremin ve deprem sonucu oluşan yangın, patlama, tsunami ve yer kaymasının binada doğrudan neden olduğu maddi zararları teminat tutarına kadar karşılar. Ev eşyaları, kira kaybı ve enkaz kaldırma masrafları kapsam dışındadır; bunlar için ayrıca konut sigortası yaptırmanız gerekir. Tapu işlemlerinde ve elektrik, su aboneliğinde geçerli DASK poliçesi istenir.
- **B** Acil durum çantanız, dışarıdan yardım gelene kadar ilk 72 saati karşılayacak şekilde hazırlanmalı. İçine kişi başı yeterli su, konserve ve kuru gıda gibi bozulmayan yiyecekler, el feneri ve yedek pil, düdük, ilk yardım malzemesi ve düzenli kullandığınız ilaçları koyun. Kimlik, tapu, sigorta poliçesi gibi belgelerin fotokopilerini su geçirmez bir poşette saklayın. Biraz nakit para, battaniye ve mevsime uygun yedek kıyafet de unutulmamalı. Gıda ve ilaçların son kullanma tarihlerini yılda bir kontrol edin.

A `___` · B `___` · Doğallık `___` · Not `___`

## 2. Anlamsal benzerlik

Ana cümleyle aynı anlamı taşıyan seçeneği işaretle. **A**, **B**, **ikisi**, **hiçbiri** veya **?**. Tarih, sayı, olumsuzluk ya da kimin ne yaptığı değişiyorsa notta belirt.

### `tf103`

**Ana cümle** Öğretmen bu dönem öğrencilere Sait Faik'in öykülerini okuttu.

- **A** Öğretmen bu dönem öğrencilere Sait Faik'in hikâyelerini okuttu.
- **B** Öğretmen bu dönem öğrencilere Sait Faik'in öykülerini okudu.

Seçim `___` · Doğallık `___` · Not `___`

### `tf83`

**Ana cümle** Fondaki hisselerin çoğu teknoloji şirketlerine ait.

- **A** Fondaki hisselerin birkaçı teknoloji şirketlerine ait.
- **B** Fondaki hisselerin çoğu teknoloji firmalarına ait.

Seçim `___` · Doğallık `___` · Not `___`

### `tf91`

**Ana cümle** Yağmur başlamadan eve vardık.

- **A** Yağmur başladıktan sonra eve vardık.
- **B** Yağmur başlamadan eve ulaştık.

Seçim `___` · Doğallık `___` · Not `___`

### `tf60`

**Ana cümle** Türkiye Büyük Millet Meclisi 23 Nisan 1920'de açıldı.

- **A** Türkiye Büyük Millet Meclisi 23 Nisan 1923'te açıldı.
- **B** Meclis ilk kez 23 Nisan 1920'de toplandı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf146`

**Ana cümle** Köyden kente göç, büyük şehirlerde gecekondulaşmayı hızlandırdı.

- **A** Kente göç edenlerin önemli bir kısmı geçimini tarımdan sağlıyordu.
- **B** Kırsaldan gelen nüfus akını, büyükşehirlerde plansız yapılaşmayı artırdı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf130`

**Ana cümle** Çocuğun ateşi bir türlü düşmüyor.

- **A** Akşama mercimek çorbası pişirdim, yanına da salata yaptım.
- **B** Ufaklığın ateşi geçmek bilmiyor.

Seçim `___` · Doğallık `___` · Not `___`

### `tf48`

**Ana cümle** Banka ihtiyaç kredilerinde azami vadeyi 36 aya çıkardı.

- **A** İhtiyaç kredilerinde artık 36 aya kadar vade sunuluyor.
- **B** Banka, ihtiyaç kredilerinde azami vadeyi iki yılla sınırladı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf57`

**Ana cümle** Değişiklik 1 Ocak'tan itibaren yürürlüğe girecek.

- **A** Değişiklik yılbaşından itibaren yürürlüğe girecek.
- **B** Değişiklik 1 Haziran'dan itibaren yürürlüğe girecek.

Seçim `___` · Doğallık `___` · Not `___`

### `tf140`

**Ana cümle** Nüfus yaşlandıkça sosyal hizmetlere olan talep artıyor.

- **A** Kentsel dönüşüm projelerinde mahalle sakinlerinin görüşü yeterince alınmıyor.
- **B** Yaşlı nüfusun büyümesi, bakım ve destek hizmetlerine ihtiyacı çoğaltıyor.

Seçim `___` · Doğallık `___` · Not `___`

### `tf127`

**Ana cümle** Hamileliğimin başından beri doktorumun önerdiği folik asidi kullanıyorum.

- **A** Doktorum önerdiği için hamile kaldığımdan beri folik asit alıyorum.
- **B** Şehirlerarası otobüs biletlerine bayram öncesi yeniden zam geldi.

Seçim `___` · Doğallık `___` · Not `___`

### `tg5`

**Ana cümle** Galatasaray maçı kazandı.

- **A** Fenerbahçe transfere başladı.
- **B** Galatasaray galibiyetle ayrıldı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf82`

**Ana cümle** Mahalle sakinlerinin tamamı yeni park projesine karşı çıktı.

- **A** Semtte yaşayan herkes park projesine itiraz etti.
- **B** Mahalle sakinlerinin yarısı yeni park projesine karşı çıktı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf67`

**Ana cümle** Öğrenciler dönem sonunda öğretmenlerini değerlendirdi.

- **A** Dönem sonunda öğretmenlerini öğrenciler değerlendirdi.
- **B** Öğretmenler dönem sonunda öğrencilerini değerlendirdi.

Seçim `___` · Doğallık `___` · Not `___`

### `tf74`

**Ana cümle** Ünlü oyuncu, kendisini takip eden gazeteciyi tehdit etti.

- **A** Tanınmış aktör, peşine düşen muhabire gözdağı verdi.
- **B** Ünlü oyuncu, kendisini takip eden gazeteci tarafından tehdit edildi.

Seçim `___` · Doğallık `___` · Not `___`

### `tg6`

**Ana cümle** Cristiano Ronaldo gol attı.

- **A** Messi en iyi futbolcudur.
- **B** Ronaldo ağları havalandırdı.

Seçim `___` · Doğallık `___` · Not `___`

### `tf43`

**Ana cümle** Ankete katılan öğretmenlerin çoğu yeni müfredatı benimsemiş görünüyor.

- **A** Ankete katılan öğretmenlerin çoğu yeni müfredatı benimsemiş gibi görünüyor.
- **B** Ankete katılan öğretmenlerin çoğu yeni müfredatı benimsememiş görünüyor.

Seçim `___` · Doğallık `___` · Not `___`

### `tf108`

**Ana cümle** Bu yaz deniz her zamankinden sıcaktı.

- **A** Bu yazki deniz suyu sıcaklığı alışılmışın üstündeydi.
- **B** Bu yaz deniz her zamankinden soğuktu.

Seçim `___` · Doğallık `___` · Not `___`

### `tf2`

**Ana cümle** Merkez bankası enflasyonla mücadele ediyor.

- **A** Hazine tahvil ihalesine çıktı.
- **B** TCMB fiyat istikrarı için çalışıyor.

Seçim `___` · Doğallık `___` · Not `___`

### `tf144`

**Ana cümle** Çocuk psikologları, okul öncesi çocuklarda ekran süresinin kısıtlanmasını öneriyor.

- **A** Uzmanlar, küçük çocukların tablet ve televizyon başında geçirdiği vaktin sınırlanmasını tavsiye ediyor.
- **B** Yarın 09.00 ile 15.00 arasında şehrin bazı mahallelerinde elektrik kesintisi yapılacak.

Seçim `___` · Doğallık `___` · Not `___`

### `tf59`

**Ana cümle** Grip aşısı kampanyası ekimde başlıyor.

- **A** Grip aşısı kampanyası aralıkta başlıyor.
- **B** Ekimde grip aşısı kampanyası başlıyor.

Seçim `___` · Doğallık `___` · Not `___`

## 3. Dilsel dayanıklılık

İki cümlenin anlamı için **aynı**, **yakın**, **farklı** veya **?** yaz. Yazım hatalı örneklerde hatanın gerçekçi olup olmadığına da bak.

### `n39`

- **A** Katılımcılar hem eğitim hem de gelir düzeyi bakımından benzerdi.
- **B** Katılımcılar ne eğitim ne de gelir düzeyi bakımından benzerdi.

Anlam `___` · Doğallık `___` · Not `___`

### `m20`

- **A** Katılımcılardan yarısı demografik soruları boş bıraktı.
- **B** Katılımcıların yarısı demografik soruları boş bıraktı.

Anlam `___` · Doğallık `___` · Not `___`

### `t26`

- **A** Hastanın tansiyonu yükselince acil servise başvurdular.
- **B** Hastanın tansiyonu yükselince acil servise başvrudular.

Anlam `___` · Doğallık `___` · Not `___`

### `t29`

- **A** Yanlış beyanda bulunan tanık hakkında suç duyurusunda bulunuldu.
- **B** Yalnış beyanda bulunan tanık hakkında suç duyurusunda bulunuldu.

Anlam `___` · Doğallık `___` · Not `___`

### `m18`

- **A** Avukat dün mahkemeye dilekçe sundu ve ek süre istedi.
- **B** Avukat dün mahkemeye dilekçeyi sundu ve ek süre istedi.

Anlam `___` · Doğallık `___` · Not `___`

### `n15`

- **A** Doktora göre hastanın böbrek fonksiyonlarındaki bozulma ciddi.
- **B** Doktora göre hastanın böbrek fonksiyonlarındaki bozulma ciddi değil.

Anlam `___` · Doğallık `___` · Not `___`

### `n11`

- **A** Yeni tedavi yöntemi hastaların çoğunda ağrıyı azalttı.
- **B** Yeni tedavi yöntemi hastaların çoğunda ağrıyı azaltmadı.

Anlam `___` · Doğallık `___` · Not `___`

### `m32`

- **A** Doktorum yazdı ama bu ilacı aç karnına mı almalıyım?
- **B** Doktorum yazdı ama bu ilacı aç karnına almalı mıyım?

Anlam `___` · Doğallık `___` · Not `___`

### `n14`

- **A** Kira artışı için kiracının yazılı onayı gerekli.
- **B** Kira artışı için kiracının yazılı onayı gerekli değil.

Anlam `___` · Doğallık `___` · Not `___`

### `t35`

- **A** Avukatım dedi ki dava en az iki yıl sürebilir.
- **B** Avukatım dediki dava en az iki yıl sürebilir.

Anlam `___` · Doğallık `___` · Not `___`

### `m25`

- **A** Apartman kapısı gece yarısından sonra kilitleniyor.
- **B** Apartmanın kapısı gece yarısından sonra kilitleniyor.

Anlam `___` · Doğallık `___` · Not `___`

### `n7`

- **A** Bankalar konut kredisi faizini bu ay artırdı.
- **B** Bankalar konut kredisi faizini bu ay azalttı.

Anlam `___` · Doğallık `___` · Not `___`

### `t33`

- **A** Her şey yolunda giderse yarın akşam İzmir'de olacağız.
- **B** Herşey yolunda giderse yarın akşam İzmir'de olacağız.

Anlam `___` · Doğallık `___` · Not `___`

### `t31`

- **A** Telefonumun şarjı bitti, herhalde akşama kadar ulaşamazsın.
- **B** Telefonumun şarzı bitti, heralde akşama kadar ulaşamazsın.

Anlam `___` · Doğallık `___` · Not `___`

### `m30`

- **A** PPK toplantısı perşembe, faiz kararı saat 14.00'te açıklanıyor.
- **B** PPK toplantısı perşembe, faiz kararı saat 14.00'te açıklanacak.

Anlam `___` · Doğallık `___` · Not `___`

### `n25`

- **A** Duruşmadaki deliller incelendiğinde sanığın suçsuz olmadığı anlaşıldı.
- **B** Duruşmadaki deliller incelendiğinde sanığın suçsuz olduğu anlaşıldı.

Anlam `___` · Doğallık `___` · Not `___`

### `m29`

- **A** Kente göç eden ailelerde çocuk sayısı bir iki kuşak içinde düşer.
- **B** Kente göç eden ailelerde çocuk sayısı bir iki kuşak içinde düşüyor.

Anlam `___` · Doğallık `___` · Not `___`

### `t4`

- **A** Bankadan aldığım kredi için ilk taksit gelecek ay ödenecek.
- **B** Bankadan aldığım kreid için ilk taksit gelecek ay ödenecek.

Anlam `___` · Doğallık `___` · Not `___`

### `t11`

- **A** Kıdem tazminatı hesaplanırken brüt maaş mı esas alınıyor, net mi?
- **B** Kidem tazminati hesaplanirken brut maas mi esas aliniyor, net mi?

Anlam `___` · Doğallık `___` · Not `___`

### `m12`

- **A** Saha çalışmasında görüştüğümüz göçmen aile Konya'ya yerleşmiş.
- **B** Saha çalışmasında görüştüğümüz göçmen aileler Konya'ya yerleşmiş.

Anlam `___` · Doğallık `___` · Not `___`

## 4. Analoji

İlk iki sözcük arasındaki ilişkiyi üçüncüye uygula. Yanıtını yaz. Birden çok makul aday varsa alternatifleri, ilişkinin kendisi zorlama geliyorsa nedenini not et.

### `a72`

**tüketici → TÜFE**  /  **üretici → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a33`

**kısa → uzun**  /  **ince → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a0`

**erkek → baba**  /  **kadın → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a10`

**ABD → dolar**  /  **İtalya → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a37`

**geldi → gelmedi**  /  **gitti → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a59`

**Türkiye → TCMB**  /  **ABD → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a26`

**doktor → hastane**  /  **öğretmen → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a45`

**güzel → güzellik**  /  **iyi → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a18`

**enflasyon → deflasyon**  /  **büyüme → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a68`

**yükseliş → boğa**  /  **düşüş → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a69`

**yükseliş → alım opsiyonu**  /  **düşüş → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a38`

**oku → okuyacak**  /  **koş → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a17`

**alıcı → satıcı**  /  **talep → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a7`

**enik → köpek**  /  **kuzu → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a8`

**buzağı → inek**  /  **tay → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a9`

**eski → yeni**  /  **bayat → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a36`

**git → gitti**  /  **gel → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a78`

**vergi → vergisiz**  /  **faiz → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a29`

**uçak → pilot**  /  **gemi → ?**

Yanıt `___` · Doğallık `___` · Not `___`

### `a47`

**tuz → tuzlu**  /  **şeker → ?**

Yanıt `___` · Doğallık `___` · Not `___`

## Örnekleme kaydı

Sabit tohumlu (`20261212`) tabakalı rastgele seçim yapıldı. Aramada her alandan 4 sorgu seçildi ve her sorgunun etiketli adaylarına rastgele seçilen zor çeldiriciler eklendi. Benzerlikte 4 kolay, 4 orta ve 12 zor üçlü seçildi. Zor üçlüler 9 alt türün tamamını kapsıyor. Dilsel dayanıklılıkta 7 morfoloji, 7 yazım hatası ve 6 olumsuzluk örneği var. Analojide 6 morfoloji, 7 genel Türkçe ve 7 finans örneği var.

Kartta her görev için incelenen örnek sayısını ve yapay bulunan örnek sayısını ayrı raporla. Arama ve benzerlikte, inceleme yanıtlarıyla kaynak etiketleri arasındaki farkları ayrıca say. Alt grupların payı seçimde dengelendiği için bu oranlar okunan örneklemi özetler.

Kaynak dosyanın SHA-256 özeti `a1424f67d53217ee17ece816a2c8e38802a250db8b71a026b2c1174a9ac1b92a`.
