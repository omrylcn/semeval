"""Birinci bölüm, projeyi hiç bilmeyen okur için: problem, veri, ölçüm, sonuç, hatalar, ders."""
import json
import re
import subprocess
import sys
from html import escape as e
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from veri import *  # noqa: E402,F403

sys.path.insert(0, str(here.parent))
from analiz_ek import YUZEY, Uzay, disarida, hepsi, yaziyla  # noqa: E402

EKM = hepsi()
EB = EKM[B]


def f(x, n=3):
    return f"{x:.{n}f}".replace(".", ",").replace("-", "−")


def tablo(bas, sat, cls=""):
    return (f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{x}</th>" for x in bas) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in sat) + "</tbody></table>")


def cubuk(sat, not_):
    return ('<div class="bars">' + "".join(
        f'<div class="bar"><span>{a}</span><i><b style="width:{100*v:.2f}%"></b></i><strong>{y}</strong></div>'
        for a, v, y in sat) + f"<small>{not_}</small></div>")


def modeller(fn):
    return [[MODEL[m]] + fn(m) for m in MS]


def uc(t, kimlik=False):
    p = P[1][B][t["id"]]
    marj = f'<em>{f(p["pos_sim"] - p["neg_sim"], 4)}</em>' if kimlik else ""
    return (f'<div class="uc"><p><span>anchor</span><b>{e(t["anchor"])}</b><i>{t["id"] if kimlik else ""}</i>{marj}</p>'
            f'<p class="s"><span>positive</span><b>{e(t["positive"])}</b><i>{f(p["pos_sim"])}</i></p>'
            f'<p class="x"><span>negative</span><b>{e(t["negative"])}</b><i>{f(p["neg_sim"])}</i></p></div>')


def belge(c, n):
    s = IR["corpus"][c]
    return e(s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …")


def by(a):
    return next(t for t in uclu.values() if t["anchor"] == a)


S = []


def sayfa(ust, h1, cevap, govde, sinif="", num=""):
    S.append((ust, h1, cevap, govde, sinif, num))


# 2
sayfa("Başlangıç", "Neyi, neden ölçüyoruz?",
      "Bir embedding modeli metni sayılara çevirir. Biz bu sayıların Türkçede metinler arasındaki ilişkileri ne kadar iyi taşıdığını ölçüyoruz.",
      """<p>Bilgisayar “borç verdi” ile “ödünç aldı”nın ilişkisini yazıya bakarak bilemez. <strong>Embedding modeli</strong>, her metni uzun bir sayı dizisine, yani bir vektöre çevirir. Amaç, metinler arasındaki ilişkinin bu vektörlerin konumundan okunabilmesidir.</p>
<p>İki vektörün yakınlığını <strong>cosine similarity</strong> ile ölçüyoruz. Puan 1’e yaklaştıkça model iki metni daha benzer buluyor demektir. Bu bir yüzde değildir: 0,90 puan “%90 aynı anlam” anlamına gelmez. Önemli olan, doğru metnin yanlış metinden yüksek puan almasıdır.</p>
<h2>Bir embedding modelinden ne beklemeliyiz?</h2>
<p>Hangi metinlerin yakın olması gerektiği, modeli ne için kullandığımıza bağlı:</p>""" + tablo(["Görev", "Yakın olması beklenenler"], [["Retrieval", "Soru ile onu cevaplayan belge"], ["STS, triplet", "Aynı şeyi anlatan iki cümle"], ["Semantic routing", "Aynı isteği dile getiren mesajlar"]], "sol sik") + """
<p>Bu yüzden anlamı farklı olan her şey uzak olmak zorunda değil. “Faiz oranları yükseldi” ile “faiz oranları düştü” karşıt bilgiler veriyor, ama “İstanbul’da yağmur yağdı” cümlesine göre birbirine yakın olmaları doğal: konuları aynı.</p>
<p>Bizim beklentimiz bu yüzden sabit bir uzaklık değil, doğru <strong>sıralama</strong>. Aynı olayı anlatan cümle, sözcükleri çok benzese de başka bir olayı anlatan cümleden daha yakın olmalı:</p>""" + tablo(["Cümle", "Kaynağa göre"], [["Murat, Eren’e borç verdi.", "Kaynak. Parayı veren Murat."], ["Eren, Murat’tan ödünç aldı.", '<span class="s">Aynı olay. Daha yakın olmalı.</span>'], ["Murat, Eren’den ödünç aldı.", '<span class="x">Başka olay. Paranın yönü ters.</span>']], "sol sik") + """
<h2>Nerede işe yarar?</h2>
<p>Arama, soru-cevap ve RAG uygulamalarında kullanıcıya ya da dil modeline verilecek metni çoğu zaman bu yakınlık seçer. Yanlış metnin öne geçmesi, sonraki adımların hata riskini artırır.</p>
""")

# 2b
sayfa("Başlangıç", "Hangi modelleri karşılaştırdık?",
      "Asıl konumuz Bilge-embedding-1B. Öteki üç model, sonuçlarını yorumlamak için karşılaştırma noktası.",
      """<p><strong>Bilge-embedding-1B</strong>’yi TÜBİTAK BİLGEM geliştirdi ve Türkçe odaklı olarak yayımladı. Aynı soruları üç modele daha sorduk: biri Türkçeye uyarlanmış, ikisi çok dilli.</p>"""
      + tablo(["Model", "Raporda", "Parametre", "Vektör boyu", "Özelliği"], [
          ["Bilge-embedding-1B", "Bilge", "1,3 milyar", "2.048", "Türkçe odaklı"],
          ["turkish-e5-large", "YTÜ E5", "0,56 milyar", "1.024", "YTÜ Cosmos, Türkçeye uyarlanmış"],
          ["bge-m3", "BGE-M3", "0,57 milyar", "1.024", "BAAI, çok dilli"],
          ["Qwen3-Embedding-0.6B", "Qwen3", "0,60 milyar", "1.024", "Alibaba, çok dilli"]], "sol")
      + "<h2>Farkları neye bağlayabiliriz?</h2><p>Bilge ötekilerin yaklaşık iki katı büyüklükte, vektörü de iki kat uzun. Üstelik eğitim verisi ve yöntemi farklı. Bu yüzden Bilge bir testte önde olduğunda, bunun Türkçe ağırlıklı eğitimden mi, boyuttan mı, yoksa başka bir farktan mı geldiğini bu karşılaştırma söyleyemez. Bunu ayırmak için aynı boyda, yalnız eğitimi farklı modeller gerekir.</p>"
      + "<h2>Rapor nasıl ilerliyor?</h2><p>Her görevde önce problemi ve verinin bir örneğini, sonra ölçüm yöntemini ve sonucu, en sonda hataları anlatıyoruz. Bir açıklama hataları gördükten sonra kurulduysa bunu yazıyoruz. Böyle açıklamaların en önemlisini ayrı bir deneyle sınadık.</p>")

# 3
sayfa("Veri seti", "Modeli hangi sorularla sınadık?",
      "Bu çalışma için TR-EmbedEval adlı bir veri seti hazırladık. Dört görevde 407 ana soru var. Dördüncü göreve 106 soru ve üretilmiş sözcük ve sayı testleri ekledik.",
      "<p>Her görev modelden farklı bir beceri istiyor. Bu yüzden dört görevi tek bir puanda toplamıyoruz.</p>"
      + tablo(["Görev", "Modele sorduğumuz", "Soru", "Doğru sayılması için"], [
          ["<b>1 · Retrieval</b>", "Bu soruyu cevaplayan belge hangisi?", "48", "Cevabı içeren belge ilk sırada"],
          ["<b>2 · Triplet (STS)</b>", "İki cümleden hangisi kaynakla aynı anlamda?", "160", "Aynı anlamlı cümle daha yüksek puanlı"],
          ["<b>3 · Dilsel dayanıklılık</b>", "Ek, olumsuzluk veya yazım hatası anlamı nasıl etkiliyor?", "120", "Üç alt testin kendi kuralı"],
          ["<b>4 · Bilgi ve ilişki</b>", "Analogy, deyim, mecaz, mantık ve sayılar: model bunların izini taşıyor mu?", "79 + 106", "Beklenen cevap en yakın aday"]], "sol gorev")
      + """<h2>Bu bir benchmark mı?</h2>
<p>Hayır, bu bir <strong>analiz çalışması</strong>. Amacımız modelleri sıralamak değil, Bilge’nin nerede ve neden yanıldığını görmek. Modelleri birkaç puanlık farkla sıralamak çok daha fazla soru ister; kesin sayı, aranan farka ve modellerin kaç soruda ayrıştığına bağlı. 48 soruda %90 başarının hata payı yaklaşık ±8,5 puan, 1.000 soruda ±2, 10.000 soruda ±0,6. Bu hesap soruların birbirinden bağımsız olduğunu varsayar; aynı kalıptan türeyen sorularda gerçek belirsizlik daha büyüktür. Buna karşılık az sayıda soruyu tek tek okuyup her hatayı inceleyebiliyoruz. Öteki üç model bu yüzden yarışmacı değil, karşılaştırma noktası.</p>
<h2>Sorular nasıl hazırlandı?</h2>
<p>Metinler bu çalışma için yazıldı; gerçek kullanıcı kayıtlarından alınmadı. Finans, hukuk, sağlık, sosyal bilimler ve genel konular olmak üzere beş alanı kapsıyorlar. Finans bültenlerindeki şirketler ve rakamlar kurgu.</p>
<p>Her sorunun doğru cevabı baştan belirlendi. Yanına modeli şaşırtabilecek yanlış seçenekler kondu. Bunların zor olanlarına <strong>hard negative</strong> deniyor: konusu ve sözcükleri doğruya çok benziyor, anlamı farklı.</p>
<p>Doğru cevapları biz belirledik. Birden fazla etiketleyici kullanmadık, aralarındaki uyumu ölçmedik. Özellikle deyim ve mantık sorularında başka okumalar mümkün.</p>
<div class="keep"><p>Ana soruların tamamı proje deposunda <b>data/test_data_v4_1.json</b> dosyasında. Hata listelerinde gördüğünüz <b>q10</b> veya <b>tf65</b> gibi kısa kodlar, sorunun bu dosyadaki numarasıdır. Metni anlamak için gerekmez; kaydı bulmak isteyenler için ekledik.</p></div>""")

# 3b
def yon(m, rol_):
    y = json.loads((BOLUM / f"sonuc/{m}.json").read_text())["metadata"]["run"]["encoder"]
    t = y["prompts"].get(rol_, "").strip()
    return e(t).replace("\n", " ⏎ ") if t else "<i>yok</i>"


sayfa("Yöntem", "Modellere tam olarak ne gönderdik?",
      "Metinler dört modelde de aynı. Metnin başına eklenen yönerge ise her modelin kendi yönergesi.",
      "<p>Embedding modellerinin bir bölümü, metnin başında kısa bir yönerge (<strong>prompt</strong>) bekliyor. Aramada query’ye bir yönerge, cümle eşlemede iki cümleye de aynı yönerge ekleniyor. Belgelere yönerge eklemedik. Analogy, deyim, mantık ve sayı testlerinde, tek sözcüklük girdiler dahil, STS yönergesi kullandık.</p>"
      + tablo(["Model", "Query’nin önüne", "STS’de iki cümlenin önüne"], [[f"<b>{MODEL[m]}</b>", yon(m, "query"), yon(m, "sts")] for m in MS], "sol yonerge")
      + """<p>Bilge, Qwen3 ve YTÜ E5’in query yönergeleri model kartlarından. Bilge’nin STS yönergesi de kendi kartından. YTÜ E5 ve Qwen3 için STS yönergesi kartlarında yok; e5-instruct ailesinin yaygın yönergesini biz seçtik. BGE-M3’ün yalnız yoğun (dense) vektörünü kullandık.</p>
<h2>Teknik ayarlar</h2>"""
      + tablo(["Model", "Vektör nasıl çıkıyor?", "Ağırlık biçimi", "Revizyon"], [
          ["Bilge", "Bütün tokenların ortalaması", "float16", "fe3d333f"], ["YTÜ E5", "Bütün tokenların ortalaması", "float32", "02e2362d"],
          ["BGE-M3", "İlk token (CLS)", "float32", "5617a9f6"], ["Qwen3", "Son token", "float32", "97b0c614"]], "sol")
      + f"""<p>Ortalamaya yönergenin tokenları da giriyor. Vektörler birim uzunluğa getiriliyor, metinler 512 tokenda kesiliyor. Vektörleri her modelde float32 olarak sakladık. Benzerliği ana görevlerde ve kontrollü deneylerde float32, 4. görevin eklerinde float64 ile hesapladık. Puanları yuvarlamadan karşılaştırdık; dört modelin 386’şar cümle kararının hiçbirinde eşitlik çıkmadı.</p>
<p>Bilge’nin ağırlıklarını float16 yüklemek sonucu değiştiriyor mu diye, en dar farkla verilmiş yedi kararı float32 ile tekrarladık. Hiçbiri değişmedi: örneğin tf79’un farkı iki biçimde de −0,0004.</p>
<div class="keep"><p>Yazılım: Python 3.11, PyTorch 2.9.0, Transformers 4.57.1, Sentence Transformers 5.1.2. Sonuç dosyaları bu sürümleri ve veri dosyasının özetini içeriyor. Model revizyonları <b>configs/models.yaml</b> dosyasında. Bilge’yi yerel kopyadan çalıştırdık; ağırlık, tokenizer ve model kodunun bu revizyonla aynı olduğunu dosya özetleriyle doğruladık (<b>bilge_dosyalari.sha256</b>).</p></div>""")

# 4
q = "q42"
ids = P[0][B][q]["top_ids"][:3]
assert ids == ["c129", "c272", "c271"] and rel[q].get("c129") == 2
sayfa("Görev 1 · Retrieval", "Doğru belgeyi bulabiliyor mu?",
      "Problem: 305 belgelik bir arşiv var. Kullanıcı bir soru soruyor. Model, cevabı içeren belgeyi en üste getirmeli.",
      f"""<p>Retrieval, arama motorunun yaptığı iştir. Soruya <strong>query</strong>, aranan arşive <strong>corpus</strong> deniyor. Model query’yi ve belgelerin hepsini vektöre çevirir, belgeleri query’ye yakınlığına göre sıralar.</p>
<h2>Veri</h2>
<p>48 query, 305 belge var. Belgeler ortalama 50 sözcük. 16 query finans, sekizer query hukuk, sağlık, sosyal bilimler ve genel konulardan. Bazıları düzgün bir soru, bazıları arama kutusuna yazıldığı gibi: “anlaşmalı boşanma şartları”.</p>
<h2>Bir örnek</h2>
<p class="soru">“{e(IR['queries'][q])}”</p>"""
      + tablo(["Sıra", "Bilge’nin getirdiği belge", "Doğru mu?"], [
          ["1", belge(ids[0], 190), '<span class="s"><b>Cevap burada</b></span>'],
          ["2", belge(ids[1], 125), "Çanta var, deprem yok"],
          ["3", belge(ids[2], 125), "Deprem var, çanta yok"]], "sol belge")
      + """<p>İkinci ve üçüncü belge arşive bilerek kondu. Sorunun konusuna değiyor ama cevabı vermiyorlar. Her query için bu tür belgelerden ortalama 5,7 tane var.</p>
<h2>Nasıl ölçtük?</h2>
<p><strong>Top-1:</strong> Cevabı içeren belge kaç query’de birinci sırada? <strong>Top-2</strong> ve <strong>top-5</strong> aynı şeyi ilk iki ve ilk beş sıra için sorar.</p>
<p><strong>nDCG@10:</strong> İlk on sıranın tamamına verilen not. 1, kusursuz sıralama demek. Tek doğru belge birinci yerine ikinciye düşerse o query’nin notu 1’den 0,63’e iner. Belgelerin iki derecesi var: tam cevap 2, kısmi cevap 1. 39 query’de tek ilgili belge, 9 query’de birden çok ilgili belge bulunuyor. Bu dokuzunda doğru belge birinci olsa bile not 1’in altına inebilir. Örneğin q47’de Bilge tam cevabı birinci sıraya koydu, ama kısmi cevap ilk ona giremedi: not 0,76.</p>""", num="1")

# 5
alan = {"finans": "Finans", "hukuk": "Hukuk", "saglik": "Sağlık", "sosyal_bilimler": "Sosyal bilimler", "genel": "Genel"}
dq = IR["query_domains"]
x1, y1, _ = esli(0, MS[1])
x3, y3, _ = esli(0, MS[3])
sayfa("Görev 1 · Sonuç", "Retrieval’da ne kadar başarılı?",
      "Bilge 48 query’nin 43’ünde doğru belgeyi ilk sıraya koydu. Kalan beşinde doğru belge ikinci sıradaydı.",
      tablo(["Model", "Top-1", "Top-2", "Top-5", "nDCG@10"],
            modeller(lambda m: [f"{sum(s <= k for s in sira[m].values())}/48" for k in (1, 2, 5)] + [f(ndcg[m])]), "ilk")
      + """<p>Karşılaştırma için: yalnız ortak sözcüklere bakan klasik arama yöntemi <strong>BM25</strong>, aynı sorularda 0,525 nDCG@10 aldı. Metinler Türkçe kurallarıyla küçük harfe çevrildi, noktalama atıldı, sözcükler köke indirilmedi (k1 = 1,5, b = 0,75). Türkçe için ayarlanmış bir BM25 daha yüksek alabilir.</p>
<h2>Alanlara göre top-1</h2>"""
      + tablo(["Alan", "Query"] + list(MODEL.values()),
              [[ad, sum(v == a for v in dq.values())] + [sum(sira[m][k] == 1 for k in dq if dq[k] == a) for m in MS] for a, ad in alan.items()])
      + f"""<p>Bilge sosyal bilimlerde ve genel konularda hiç hata yapmadı. Beş hatasının ikisi finansta, ikisi hukukta, biri sağlıkta.</p>
<h2>Öteki modellerle farkı nasıl okumalı?</h2>
<p>Sayısı en yüksek, ama fark az sayıda soruya dayanıyor. Bilge ile YTÜ E5 yalnız {x1 + y1} query’de ayrışıyor: {x1}’inde Bilge, {y1}’ünde YTÜ E5 doğru. Böyle bir fark şansla da çıkabilir. Qwen3’e karşı fark ise bu set için belirgin: {x3}’ye karşı {y3}.</p>
<p>Bu bölüm için asıl değerli olan sıralama değil, Bilge’nin kaçırdığı beş query. Sonraki sayfada onları inceliyoruz.</p>""")

# 6
hata = [k for k in sira[B] if sira[B][k] > 1]
assert hata == ["q8", "q10", "q15", "q19", "q21"] and all(sira[B][k] == 2 for k in hata)
ac = {"q8": ("22 Nisan 2024’te hangi şirket talep toplayacak?", "<b>17 Nisan</b>’da talep toplayacak başka bir şirket", "Tarih"),
      "q10": ("Türkiye ekonomisi Temmuz–Eylül 2024’te ne kadar büyüdü?", "2024’ün <b>ikinci</b> çeyreğindeki büyüme", "Dönem"),
      "q15": ("Dört yıllık bir çalışana çıkış kaç hafta önceden bildirilir?", "<b>Toplu</b> işten çıkarmada bildirim süresi", "Durum"),
      "q21": ("HbA1c yüzde kaçtan sonra diyabet <b>tanısı</b> konur?", "Tanı almış hastada <b>tedavi hedefi</b>", "Amaç"),
      "q19": ("Bozuk çıkan çamaşır makinesi için satıcıdan ne istenebilir?", "Çamaşır makinesinin <b>hata kodunu</b> anlatan bir yazı", "Amaç")}
sayfa("Görev 1 · Hatalar", "Retrieval’da nerede yanılıyor?",
      "Beş hatanın hepsinde belge soruya yakın bir konudan, ama sorudaki ayrıntı kaçmış: tarih, dönem, durum ya da amaç.",
      "<p>Hata sayısı az olduğu için hepsini gösterebiliyoruz. Beşinde de doğru belge ikinci sıradaydı.</p>"
      + tablo(["Kullanıcı ne sordu? (özetle)", "Bilge birinciye neyi koydu?", "Kaçan", ""],
              [[*ac[k], k] for k in ("q8", "q10", "q15", "q21", "q19")], "sol kod")
      + f"""<h2>Yakından bir örnek</h2>
<p class="soru">“{e(IR['queries']['q10'])}”</p>"""
      + tablo(["Sıra", "Belge", ""], [["1", belge("c177", 118), '<span class="x"><b>İkinci çeyrek</b></span>'],
                                     ["2", belge("c31", 128), '<span class="s"><b>Üçüncü çeyrek</b></span>']], "sol belge")
      + """<p>Temmuz–Eylül, yılın üçüncü çeyreği. Doğru belge bunu “üçüncü çeyrek” diye yazıyor. Yanlış belge ise sorudaki “geçen yılın aynı dönemine göre” ifadesini aynen taşıyor. Ortak ifade hatanın olası bir nedeni, ama bu tek örnekle kanıtlanmaz. Dört model de bu soruda aynı belgeyi seçti.</p>
<div class="keep"><h2>Ne öğrendik?</h2>
<p>Bilge konuyu çok iyi buluyor. Aynı konudaki iki belgeyi ayıran <strong>tarih, dönem ve koşul</strong> gibi ayrıntılarda yanılabiliyor. Uygulamada yalnız ilk belgeyi kullanmak yerine ilk birkaç belgeyi alıp bu ayrıntıyı ayrıca kontrol etmek mantıklı görünüyor. Bu ek adımın etkisini burada ölçmedik. Tarih ya da dönem geçen 11 query’nin 2’sinde, ötekilerin 37’sinden 3’ünde hata var; bu sayılarla “tarihte daha çok yanılıyor” diyemeyiz.</p></div>""")

# 7
sayfa("Görev 2 · Triplet (STS)", "Aynı anlamı tanıyabiliyor mu?",
      "Problem: Bir kaynak cümle ve iki aday var. Biri aynı şeyi başka sözlerle söylüyor, öteki başka bir şey söylüyor. Model doğru adayı seçmeli.",
      """<p>İki cümlenin anlamca ne kadar yakın olduğunu ölçmeye <strong>STS</strong> (semantic textual similarity) deniyor. Biz bunu üçlülerle sınadık. Kaynak cümle <strong>anchor</strong>, aynı anlamlı aday <strong>positive</strong>, farklı anlamlı aday <strong>negative</strong>. Üçüne birden <strong>triplet</strong> deniyor.</p>
<h2>Veri: 160 triplet, üç zorluk düzeyi</h2>
<p><b>Kolay</b> · 32 triplet. Negative başka bir konudan.</p>""" + uc(by("Türkiye'nin başkenti neresidir?"))
      + "<p><b>Orta</b> · 56 triplet. Konu yakın, olay farklı.</p>" + uc(by("BIST 100 endeksi düştü."))
      + "<p><b>Zor</b> · 72 triplet. Cümleler neredeyse aynı, anlamı küçük bir ayrıntı değiştiriyor.</p>" + uc(by("Sanık 5 yıl hapis cezasına çarptırıldı."))
      + """<p>Sağdaki sayılar, Bilge’nin adayı anchor’a ne kadar yakın bulduğunu gösteriyor. Zor örnekte iki puan birbirine çok yaklaşıyor, ama doğru aday hâlâ önde.</p>
<h2>Nasıl ölçtük?</h2>
<p>Positive’in puanı negative’inkinden yüksekse model o triplet’te doğru. Aradaki farka <strong>marj</strong> diyoruz; eksi marj hata demek. Rastgele seçen bir model ortalama 80/160 alırdı.</p>""", num="2")

# 8
kat = {"Sayı": "sayı", "Tarih": "tarih", "Zaman sırası": "zaman", "Niceleyici": "niceleyici", "Olumsuzluk": "olumsuzluk",
       "Zıt anlam": "zıtlık", "Ek": "ek", "Rol": "rol", "Çatı": "çatı"}
ne = {"Sayı": "miktar, birim", "Tarih": "yıl, ay, gün", "Zaman sırası": "önce / sonra", "Niceleyici": "hepsi / bir kısmı", "Olumsuzluk": "var / yok",
      "Zıt anlam": "karşıt sözcük", "Ek": "sözcüğün eki", "Rol": "kim, kime", "Çatı": "etken / edilgen"}
orn = [("Sayı", "Sanık 5 yıl hapis cezasına çarptırıldı."), ("Tarih", "Osmanlılar İstanbul'u 1453'te fethetti."), ("Zaman sırası", "İlacı yemekten önce alın."),
       ("Niceleyici", "Çalışmadaki 40 hastanın hepsi tedaviye yanıt verdi."), ("Olumsuzluk", "Bu fon anapara korumalı değil."),
       ("Zıt anlam", "Yargıtay, yerel mahkemenin kararını onadı."), ("Ek", "Hastaya şekerli serum takıldı."),
       ("Rol", "Anne oğluna böbreğini bağışladı."), ("Çatı", "Fon yönetim şirketi küçük yatırımcılar tarafından dava edildi.")]
assert all(by(a)["category"] == kat[k] and sum(t["category"] == kat[k] for t in zor) == 8 for k, a in orn)
sayfa("Görev 2 · Zor örnekler", "Zor örnekleri zor yapan ne?",
      "72 zor triplet dokuz türe ayrılıyor. Her türde sekiz örnek var ve her tür anlamı başka bir yoldan değiştiriyor.",
      tablo(["Tür", "Anchor", "Positive", "Negative"],
            [[f"<b>{k}</b><br><small>{ne[k]}</small>", e(by(a)["anchor"]), e(by(a)["positive"]), e(by(a)["negative"])] for k, a in orn], "sol turler")
      + """<p>Son iki tür özellikle önemli. “Rol” türünde kişiler aynı, ama işi yapan ile işten etkilenen yer değiştiriyor. “Çatı” türünde cümle etkenden edilgene ya da edilgenden etkene çevriliyor. “Dava edildi” ile “dava açtı” arasında kimin davacı olduğu tersine dönebiliyor.</p>
<p>Bir okur için bu cümleleri ayırmak kolay. Model için zor, çünkü sözcüklerin çoğu ortak.</p>""")

# 9
duz = {d: [i for i, t in uclu.items() if t["difficulty"] == d] for d in ("kolay", "orta", "zor")}
(tx, ty, _), (bx, by2, _), (qx, qy, _) = (esli(1, m) for m in MS[1:])
sayfa("Görev 2 · Sonuç", "Triplet’lerde ne kadar başarılı?",
      "Bilge 160 triplet’in 151’inde doğru adayı seçti. Kolay ve orta düzeyde tek hatası var. Asıl sınav zor örneklerde.",
      tablo(["Model", "Kolay /32", "Orta /56", "Zor /72", "Toplam /160"], modeller(lambda m: [say(D1[m], duz[d]) for d in duz] + [sum(D1[m].values())]), "ilk")
      + """<p>Kolay ve orta örnekler modelleri birbirinden ayırmıyor; dördü de neredeyse hepsini biliyor. Zor örneklerde sonuçlar 50 ile 64 arasında açılıyor.</p>
<h2>Zor örnekler, tür tür</h2>"""
      + tablo(["Doğru /8"] + list(MODEL.values()), [[k] + [sum(D1[m][t["id"]] for t in zor if t["category"] == kat[k]) for m in MS]
              for k in ("Olumsuzluk", "Niceleyici", "Zıt anlam", "Sayı", "Tarih", "Zaman sırası", "Rol", "Ek", "Çatı")])
      + f"""<p>Olumsuzluk, niceleyici ve zıt anlamda dört model de tam puan aldı. Bilge’nin hataları en çok <strong>rol, ek ve çatı</strong> türlerinde toplanıyor.</p>
<p>Toplamda Bilge önde, ama YTÜ E5 ile yalnız {tx + ty} triplet’te ayrışıyorlar ({tx}’ye karşı {ty}). BGE-M3 ile durum benzer ({bx}’e karşı {by2}). Bu farklar kesin bir sıralama için küçük. Qwen3’e karşı fark bu sette belirgin ({qx}’ya karşı {qy}).</p>""")

# 10
sirali = ["tf65", "tf71", "tf78", "tf79", "tf97", "tf100", "tf90", "tf59", "tf10"]
assert sorted(i for i in uclu if not D1[B][i]) == sorted(sirali) and all(i in kim for i in sirali[:6])
sayfa("Görev 2 · Bütün hatalar", "Triplet’lerde nerede yanılıyor?",
      "Dokuz hatanın hepsi burada. İlk altısı aynı soruya dayanıyor: kim, kime, ne yaptı?",
      "<h2>Kim, kime, ne yaptı?</h2><p>Sağ üstteki eksi sayı marj. Üç hatada fark 0,003’ten küçük; en büyük fark zaman sırasında.</p>" + "".join(uc(uclu[i], True) for i in sirali[:6])
      + "<h2>Ötekiler: zaman sırası, ay ve eş anlam, konu</h2>" + "".join(uc(uclu[i], True) for i in sirali[6:]), "hatalar")

# 11
CZ = {m: capraz(m) for m in MS}


def hucre(m, k):
    return "{}/{}".format(*CZ[m][k])


sayfa("Görev 2 · Ders", "Bu hatalar bize ne söylüyor?",
      "Hataların çoğu, rolün değiştiği ve yanlış cümlenin kaynağa daha çok benzediği örneklerde. İkisi ayrı ayrı görüldüğünde hata çok az.",
      "<p>Hataları görünce zor örnekleri iki ayrı soruya göre yeniden böldük. <strong>Rol:</strong> cevap işi kimin yaptığına mı bağlı? Bu grupta rol ve çatı türlerinin 16 örneği ile “ödetti, pişirtti” gibi işi başkasına yaptıran 4 ek örneği var. <strong>Yazılış:</strong> yanlış cümle, kaynağa doğru cümleden daha mı çok benziyor? Bunu ortak üç harflik parçaların oranıyla ölçtük.</p>"
      + tablo(["Zor örnekler", "Örnek"] + list(MODEL.values()), [
          ["Rol aynı, yanlış cümle daha benzer değil", 27] + [hucre(m, (False, False)) for m in MS], ["Rol aynı, yanlış cümle daha benzer", 25] + [hucre(m, (False, True)) for m in MS],
          ["Rol değişmiş, yanlış cümle daha benzer değil", 11] + [hucre(m, (True, False)) for m in MS], ["<b>Rol değişmiş, yanlış cümle daha benzer</b>", "<b>9</b>"] + [f"<b>{hucre(m, (True, True))}</b>" for m in MS]])
      + """<p>Tablonun asıl haberi son satırda. Bilge rol değişimini, yazılış yanıltmıyorsa 11’de 11 biliyor. Yazılış yanıltıyorsa ama rol aynıysa 25’te 24. İkisi birleşince <strong>9’da 3</strong>. Öteki modellerde de en düşük satır bu.</p>
<h2>Nasıl bir araya geliyorlar?</h2>
<p>Etken bir cümleyi edilgene çevirince sözcüklerin sırası da değişir. Doğru cümle kaynaktan uzaklaşır, yanlış cümle ona benzer kalır:</p>""" + uc(uclu["tf78"])
      + """<p>Yanlış aday da kaynak gibi “Hasta, ameliyatı yapan doktor…” diye başlıyor.</p>
<div class="keep"><h2>Buradan çıkan soru</h2>
<p>Bu bölmeyi hataları gördükten sonra yaptık ve son satırda yalnız dokuz örnek var. Bu yüzden sonucu kanıt değil, <strong>sınanacak bir açıklama</strong> saydık. Benzerlik de birçok şey olabilir: ortak harfler, aynı sözcükler, aynı sıra. Sonraki sayfada bunlardan birini, adların sırasını, yeni cümlelerle ayrıca sınıyoruz.</p></div>""")

# 11b rol deneyi
a0 = HAK[B]["rol"][0]
assert a0["kaynak"] == "Emre dün Ayşe'yi telefonla aradı."


def kosul(ad, x, y, vurgu=False):
    k = [f"<b>{ad}</b>", f'<span class="s">{e(a0[x])}</span>', f'<span class="x">{e(a0[y])}</span>'] + [rol(m, x, y) for m in MS]
    return [f"<b>{v}</b>" if vurgu and i > 2 else v for i, v in enumerate(k)]


sayfa("Görev 2 · Kontrollü deney", "Bilge role mi bakıyor, adların sırasına mı?",
      "Yanlış cümle aynı kalırken doğru cümlede yalnız adların yerini değiştirdik. Bilge’nin doğrusu 47’den 14’e indi.",
      f"<p>12 fiil ve 24 adla 48 cümle ailesi kurduk. Bu örneklerde eylemden etkilenen kişi belirtme ekiyle işaretli (Ayşe’yi); bu yüzden rolü ve sırayı ayrı ayrı değiştirebiliyoruz. Örneğin kaynak cümle “{e(a0['kaynak'])}” olsun. Sayılar, doğru cümlenin kaç ailede daha yakın bulunduğunu gösteriyor.</p>"
      + tablo(["Adların sırası", "Doğru: Emre aradı", "Yanlış: Ayşe aradı"] + list(MODEL.values()), [
          kosul("Doğruyu destekliyor", "A", "D"), kosul("İkisinde de kaynaktaki gibi", "A", "C"), kosul("İkisinde de ters", "B", "D"), kosul("Yanlışı destekliyor", "B", "C", True)], "kosullar")
      + """<p>İkinci satır önemli bir kontrol: iki cümlenin yalnız ekleri farklıyken Bilge 48’de 47 doğru, yani rolü <strong>ayırt edebiliyor</strong>. “Ayşe’yi” biçimi kaynakta da geçtiği için bunda biçim benzerliğinin payı olabilir.</p>
<h2>Yanlış cümle aynı, yalnız doğru cümlenin sırası değişiyor</h2>
<p>İkinci ve son satırda yanlış cümle aynı. Doğru cümlenin sözcükleri ve ekleri de aynı; değişen yalnız adların yeri. En doğrudan karşılaştırma bu:</p>"""
      + tablo(["48 ailede karar"] + list(MODEL.values()), [["Doğruyken yanlışa döndü"] + [f"<b>{gecis(m)[0]}</b>" for m in MS], ["Yanlışken doğruya döndü"] + [gecis(m)[1] for m in MS]])
      + f"<p>Dönen 33 aile 12 fiilin hepsine yayılıyor: <strong>düzenli bir yanılma</strong>. Sırayı değiştirmek vurguyu da değiştirir; modelin içeride neye baktığını bu ölçüm söylemez.</p>"
      + f"<p><b>Zaman yanlış olunca aynı şey olmuyor.</b> Doğru cümle “{e(a0['B'])}”, yanlış cümle “{e(a0['Z'])}” iken Bilge 48’de {rol(B, 'B', 'Z')} doğru. Ama burada yanlış cümlenin sözcükleri de farklı.</p>"
      + """<div class="keep"><h2>Ne öğrendik?</h2>
<p>Bilge, ad sırası ile ekler çatıştığında çoğu kez sıraya uyan cümleyi seçiyor. Harf benzerliği bunu açıklamıyor: son satırda doğru cümle 48 ailenin 47’sinde harfçe <strong>daha</strong> benzer. Dört modelin de en çok 24 alacağını bekliyorduk; YTÜ E5 ve BGE-M3’te yanıldık.</p>
<p><b>Sınır.</b> 24 adın 12’si kaynakta hep ilk, 12’si hep ikinci sırada. Üçüncü satırdaki 26 da ikiye ayrılıyor: kaynak yapanla başlıyorsa 24’te 23, etkilenenle başlıyorsa 24’te 3. Nedenini ayırmak için aynı kişileri iki kaynak sırasında da görmek gerekir.</p>
<p><b>Bir eğitim fikri.</b> Adların yeri değişip rolün aynı kaldığı positive’ler ile yeri aynı kalıp rolün değiştiği <strong>hard negative</strong>’leri birlikte eklemek işe yarayabilir. Henüz denemedik.</p></div>""", "siki")

# dağılım
def dagilim(g):
    X = lambda v: 190 + (v - 0.1) / 0.9 * 400
    h, y = "", 22
    for ad, v in g.items():
        renk = "#0b6b74" if ad == "Aynı anlam" else "#b01e5b"
        h += f'<path d="M190 {y + 17}H590" stroke="#c3cdd3"/><text x="0" y="{y + 4}" font-size="13">{ad}</text><text x="178" y="{y + 4}" text-anchor="end" fill="#566672">{len(v)}</text>'
        for k, z in enumerate(sorted(v)):
            h += f'<circle cx="{X(z):.1f}" cy="{y + (k * 7 % 17) - 8}" r="2.4" fill="{renk}" fill-opacity=".42"/>'
        o = sum(v) / len(v)
        h += f'<path d="M{X(o):.1f} {y - 13}V{y + 13}" stroke="#15232d" stroke-width="2.5"/><text x="604" y="{y + 5}" style="font-weight:600;font-size:15px">{f(o, 2)}</text>'
        y += 30
    for t in (0.2, 0.4, 0.6, 0.8, 1.0):
        h += f'<text x="{X(t):.1f}" y="{y}" text-anchor="middle" fill="#566672">{f(t, 1)}</text>'
    return f'<svg viewBox="0 0 640 {y + 6}" role="img" aria-label="Altı anlam ilişkisinde Bilge benzerliklerinin dağılımı">{h}</svg><small>Her nokta bir cümle çifti, dikey çizgi ortalama. Soldaki gri sayı çift sayısı.</small>'


ort = {m: {g: sum(v) / len(v) for g, v in d.items()} for m, d in ILISKI.items()}
o = ort[B]
assert o["Aynı anlam"] > o["Kim yaptı değişmiş"] > o["Başka bir ayrıntı değişmiş"] > o["Karşıt anlam"] > o["Aynı konu, başka olay"] > o["Başka konu"]
assert all(ort[m]["Kim yaptı değişmiş"] > ort[m]["Aynı anlam"] for m in MS[1:])
_sec = {"Aynı anlam": ("tf42", "tf66"), "Kim yaptı değişmiş": ("tf65", "tf77"), "Başka bir ayrıntı değişmiş": ("tf88", "tf62"),
        "Karşıt anlam": ("n17/A", "n2/A"), "Aynı konu, başka olay": ("tf17", "tf13"), "Başka konu": ("tf0", "tf12")}
_ad = ornek_adaylari()
ORNEK = []
for g, kimlikler in _sec.items():
    for k, i in enumerate(kimlikler):
        x = next(t for t in _ad[g] if t[3] == i)
        ORNEK.append([f"<b>{g}</b>" if k == 0 else "", e(x[0]), e(x[1]), f(x[2], 2)])
sayfa("Görev 2 ve 3 · Dağılım", "Yakın anlamlar gerçekten yakın mı?",
      f"Genel sıra doğru: aynı anlam en yakında, başka konu en uzakta. Yalnız bir grup yerinde değil: işi yapan değiştiğinde ortalama {f(o['Kim yaptı değişmiş'], 2)}, aynı anlamda {f(o['Aynı anlam'], 2)}.",
      "<p>Şimdiye kadar hangi adayın öne geçtiğine baktık. Burada puanların kendisine bakıyoruz. Triplet ve karşıtlık testlerindeki cümle çiftlerini, aralarındaki anlam ilişkisine göre altı gruba ayırdık.</p>"
      "<figure>" + dagilim(ILISKI[B]) + "</figure><h2>Bu gruplarda ne tür cümleler var?</h2>"
      + tablo(["Grup", "Bir cümle", "Öteki cümle", "Puan"], ORNEK, "sol son ornek"), "dagilim")

sayfa("Görev 2 ve 3 · Dağılım", "Bu dağılım ne anlatıyor?",
      "Karşıt anlam uzak anlam değildir. Asıl sorun, işi yapan değiştiğinde puanın neredeyse hiç düşmemesi.",
      "<h2>Dört modelde ortalamalar</h2>"
      + tablo(["Çiftin ilişkisi"] + list(MODEL.values()), [[g] + [f(ort[m][g], 2) for m in MS] for g in o])
      + f"""<h2>Karşıt anlam neden uzakta değil?</h2>
<p>“Kütüphane açık” ile “kütüphane hizmet vermiyor” birbirinin tersi, ama ikisi de aynı kütüphanenin aynı gününden söz ediyor. Konu ortak olduğu için puan yüksek kalıyor. Bu beklenen bir davranış. Önemli olan, aynı anlamı taşıyan cümlenin daha da yakın olması. Bilge’de aradaki fark açık: {f(o['Aynı anlam'], 2)} ve {f(o['Karşıt anlam'], 2)}.</p>
<h2>“Kim yaptı” grubu neden sorunlu?</h2>
<p>0,75’i “benzer” eşiği yapsaydık, bu gruptaki 20 yanlış cümlenin 20’si de kabul edilirdi. “Murat, Eren’e borç verdi” ile “Murat, Eren’den ödünç aldı” aynı kişileri ve aynı parayı anlatıyor; yalnız taraflar ters. Bu gruptaki {len(kim)} örnekte doğru adayın ortalaması {f(kim_pos, 3)}, yanlış adayınki {f(kim_neg, 3)}. Bilge’nin bu gruptaki ortanca marjı {f(medyan(marjlar(B, kim)), 3)}, öteki zor örneklerde {f(medyan(marjlar(B, diger)), 3)}. Fark var, ama çok dar. Öteki üç modelde bu grubun ortalaması, aynı anlamlı çiftlerin ortalamasını bile geçiyor.</p>
<h2>Neden tek bir eşik konamaz?</h2>
<p>Her modelin ölçeği farklı. Qwen3, birbiriyle ilgisiz iki cümleye ortalama {f(ort[MS[3]]['Başka konu'], 2)} veriyor; Bilge’de aynı değer {f(o['Başka konu'], 2)}. “0,75’in üstü benzerdir” gibi bir kural her modelde başka sonuç verir.</p>
<div class="keep"><h2>Ne öğrendik?</h2>
<p>Bilge’nin uzayı konuya ve karşıtlığa göre düzenli. Düzen, cümlede aynı kişiler kalıp rolleri değişince bozuluyor. Gruplardaki cümleler farklı olduğu için ortalamalar genel eğilimi gösterir; kararı, aynı kaynağın iki adayını karşılaştıran marj verir.</p></div>""")

# 12
m6, n22, t3 = morf["m22"], karsit["n22"], next(t for t in LR["typo"] if t["id"] == "t3")
sayfa("Görev 3 · Dilsel dayanıklılık", "Küçük değişiklikleri doğru tartıyor mu?",
      "Problem: Bazı küçük değişiklikler anlamı bozmaz, bazıları tersine çevirir. Model ikisini ayırmalı.",
      """<p>Türkçede tek bir ek anlamı değiştirebilir. Bir harf hatası ise çoğu zaman değiştirmez. Bu görev üç alt testten oluşuyor, her birinde 40 örnek var.</p>
<h2>Morfoloji: ek değişince</h2>
<p>İki aday var. Birinde yazılış değişiyor ama anlam korunuyor, ötekinde anlam değişiyor. <b>Ölçüm:</b> anlamı koruyan aday daha yakın bulunmalı.</p>"""
      + tablo(["Kaynak", "Anlam aynı", "Anlam farklı"], [[e(m6["original"]), f'<span class="s">{e(m6["modified"])}</span>', f'<span class="x">{e(m6["contrast"])}</span>']], "sol uc3")
      + """<h2>Karşıtlık: cümle tersine dönünce</h2>
<p>Birbirinin karşıtı iki cümle ve her birinin başka sözlerle yazılmış eşi var. <b>Ölçüm:</b> model iki cümleyi de kendi eşiyle eşlemeli. Yalnız biri doğruysa başarılı saymıyoruz.</p>"""
      + tablo(["Cümle", "Doğru eşi"], [[e(n22["sentence1"]), e(n22["rewrite1"])], [e(n22["sentence2"]), e(n22["rewrite2"])]], "sol")
      + """<h2>Yazım: hata yapılınca</h2>
<p>Aynı cümlenin doğru ve hatalı yazılmış hâli var. Burada rakip cümle yok. <b>Ölçüm:</b> iki yazılışın benzerliği en az 0,75 olmalı. Bu eşiği biz seçtik; bu yüzden yazım testi ötekilerden daha kaba.</p>"""
      + tablo(["Doğru yazım", "Hatalı yazım"], [[e(t3["correct"]), e(t3["typo"])]], "sol")
      + "<p>Yazım hataları dokuz türden: eksik, fazla veya yer değiştirmiş harf, klavyede yanlış tuş, Türkçe karakter kullanmama, bitişik yazma ve benzerleri.</p>", num="3")

# 13
TUR = {"türkçe_karakter": "Türkçe karakter yok", "türkçe_ses": "Ses hatası", "harf_takası": "Harf yer değiştirmiş", "ı_i": "ı / i karışmış", "klavye": "Yanlış tuş",
       "fazla_harf": "Fazla harf", "eksik_harf": "Eksik harf", "bitişik_ayrı": "Bitişik / ayrı", "büyük_küçük": "Büyük / küçük harf"}
tb = YAZIM[B]["type_breakdown"]
assert set(tb) == set(TUR) and round(tb["türkçe_karakter"]["success_rate"] * 5) == 4
pz = P[2][B]
sayfa("Görev 3 · Sonuç", "Küçük değişikliklerde ne kadar başarılı?",
      "Karşıtlıkta 40 örneğin 40’ını, yazımda 39’unu, morfolojide 35’ini bildi. Üç testin kuralı farklı olduğu için bu sayılar birbiriyle yarıştırılmaz.",
      tablo(["Model", "Morfoloji /40", "Karşıtlık /40", "Yazım /40"],
            modeller(lambda m: [sum(D2[m].values()), sum(K[m].values()), round(YAZIM[m]["success_rate"] * 40)]), "ilk")
      + "<h2>Karşıtlığa yakından bakalım</h2><p>Aşağıda iki karşıt cümlenin iki adaya benzerliği var. Örnek, “Akşamki Ankara treninde…” diye başlıyor.</p>"
      + tablo(["Kaynak", "… boş koltuk mevcut", "… boş koltuk bulunmuyor"], [
          ["… boş koltuk var", f'<b>{f(pz["n22/A"]["pos_sim"])}</b>', f(pz["n22/A"]["neg_sim"])],
          ["… boş koltuk yok", f(pz["n22/B"]["neg_sim"]), f'<b>{f(pz["n22/B"]["pos_sim"])}</b>']])
      + f"""<p>Her satırda doğru eş açıkça önde. Öteki modeller de bu testte iyi. Üçünün birden kaçırdığı tek örnek, yazılı bildirimin “zorunlu” mu yoksa “isteğe bağlı” mı olduğuyla ilgili. Bilge onu da bildi.</p>
<div class="keep"><h2>Ne öğrendik?</h2>
<p>Bilge “var / yok” ve “arttı / azaldı” gibi açık karşıtlıkları bu örneklerde hiç kaçırmadı.</p>
<p>Yine de bir noktaya dikkat etmek gerekiyor. “Boş koltuk var” ile “boş koltuk yok” birbirine zıt, ama benzerlikleri düşük değil. Bilge’de karşıt cümlelerin ortalama puanı {f(KARSIT_ORT, 2)}. İkisi de aynı konudan söz ettiği için bu beklenir. Yani yüksek benzerlik tek başına “aynı şeyi söylüyor” demek değildir. Daha güvenilir olan, iki adaydan hangisinin daha yakın çıktığıdır. 40’ta 40 da kusursuzluk demek değil: 40 soruda %95 güven aralığı %91’e kadar iniyor.</p></div>""")

# 14
assert sorted(i for i in morf if not D2[B][i]) == ["m14", "m16", "m25", "m39", "m9"]
sayfa("Görev 3 · Morfoloji hataları", "Hangi ekte yanılıyor?",
      "Morfolojideki beş hatanın dördü aynı yerde: Bilge, bir sözcüğü çoğul yapılmış yanlış adayı seçiyor.",
      "<p>Bilge’nin morfoloji hatalarının hepsi bunlar. Beşincisi iyelik eki: “dosyamı” yerine “dosyanı”. Bilge, 4. görevde göreceğimiz tek sözcüklük testte “ev” ile “evler”i kusursuz eşliyor.</p>"
      + "".join(
          f'<div class="uc"><p><span>kaynak</span><b>{e(morf[i]["original"])}</b><i>{i}</i></p>'
          f'<p class="s"><span>doğru</span><b>{e(morf[i]["modified"])}</b><i>{f(P[2][B][i]["pos_sim"])}</i></p>'
          f'<p class="x"><span>{d}</span><b>{e(morf[i]["contrast"])}</b><i>{f(P[2][B][i]["neg_sim"])}</i></p></div>'
          for i, d in (("m9", "çoğul"), ("m25", "çoğul"), ("m39", "çoğul"), ("m16", "çoğul"), ("m14", "senin")))
      + "<h2>Bütün tekil–çoğul örneklerine bakınca</h2><p>Yanlış adayın tekil bir sözcüğü çoğul yaptığı yedi örnek var. Çoğuldan tekile yönü sınamadık:</p>"
      + tablo(["Morfoloji", "Örnek"] + list(MODEL.values()), [["Tekil / çoğul", 7] + [say(D2[m], COGUL) for m in MS],
                                                            ["Öteki ayrımlar", 33] + [say(D2[m], [i for i in morf if i not in COGUL]) for m in MS]])
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>Bilge öteki ayrımlarda 33’te 32 doğru. YTÜ E5 ve BGE-M3’ün gerisinde kalması tekil–çoğul örneklerinden geliyor. “Karar” ile “kararlar” arasındaki fark, bu cümlelerde Bilge’nin vektöründe küçük kalıyor.</p>
<p>Yedi örnek az: %95 aralığı %16 ile %75 arasında. Üstelik doğru adaylarda tamlama biçimi de değişiyor, yani ölçtüğümüz yalnız çoğul eki değil. Yine de hangi konuda yeni soru yazmamız gerektiğini gösteriyor.</p></div>""", "sikuc")

# 15
yo = {t["type"]: t for t in reversed(LR["typo"])}
sayfa("Görev 3 · Yazım hataları", "Hangi yazım hatası daha çok etkiliyor?",
      "Türkçe karakter kullanmamak, aynı sayıda rastgele harf hatasından daha az zarar veriyor: aramada 43 doğru sonucun 3’ü ilk sırayı kaybetti, ötekinde ortalama 12’si.",
      "<p>Testte dokuz hata türünden toplam 40 örnek var. Benzerlik sütunu, doğru ve hatalı yazılışın Bilge’deki ortalama yakınlığını gösteriyor. 1, hata hiç fark yaratmadı demek. Başarı eşiği 0,75.</p>"
      + tablo(["Hata türü", "Hatalı yazılmış bir örnek", "Adet", "Benzerlik"],
              [[f"<b>{TUR[k]}</b>", e(yo[k]["typo"]), tb[k]["count"], f(tb[k]["avg_similarity"], 3)] for k in sorted(tb, key=lambda k: tb[k]["avg_similarity"])], "sol son yazim")
      + """<p>Türkçe karaktersiz cümlelerin benzerliği en düşük, ama orada birçok harf birden değişiyor. Eşiğin altında kalan tek örnek de bu türde.</p>
<h2>Asıl soru: arama bozuluyor mu?</h2>
<p>48 query’yi iki biçimde bozduk ve aynı arşivde yeniden aradık. Birinde Türkçe karakterleri sadeleştirdik (ş yerine s). Ötekinde aynı sayıda harfi, query başına ortalama 6 harf, alfabeden rastgele bir harfle değiştirdik ve bunu 20 kez tekrarladık. İlk iki satır, temiz yazımda ilk sırada olan doğru belgelerden kaçının ilk sırayı kaybettiğini gösteriyor.</p>"""
      + tablo(["İlk sırayı kaybeden"] + list(MODEL.values()), [["Türkçe karaktersiz query"] + ["{0}/{2}".format(*query_kayip(m, "karaktersiz")) for m in MS],
              ["Rastgele harf hatası, 20 denemenin ortalaması"] + [f"{f(sum(RAST[m]) / 20, 1)}/{query_kayip(m, 'karaktersiz')[2]}" for m in MS],
              ["Rastgele harfte kalan toplam doğru /48"] + [f(rast_dogru(m), 1) for m in MS]])
      + """<p>Rastgele hatada Bilge 20 denemede 8 ile 18 arası, ortalama 12 doğruyu kaybetti. Ortalama 1,9 yeni doğru geldiği için toplamı 43’ten 32,9’a iniyor. Karaktersiz yazımda toplam 40.</p>
<div class="keep"><h2>Ne öğrendik?</h2><p>Bilge, Türkçe karaktersiz aramalara bu sette dayanıklı. Cümle benzerliğinin düşmesi ile aramanın bozulması aynı şey değil; kullanım için ikincisine bakmak gerekir.</p></div>""", "sikuc")

# 4. görev girişi
LOO = disarida(Uzay(B), "Ülke → başkent")
assert LOO == (5, 18)
EU, EI, EM = EB["uclu"], EB["iliski"], EB["mat"]


def dsay(ad, m=B):
    return sum(t["dogru"] for t in EKM[m]["uclu"][ad])


def uce(ad, no):
    t = EU[ad][no - 1]
    return (f'<div class="uc"><p><span>anchor</span><b>{e(t["anchor"])}</b><i></i></p>'
            f'<p class="s"><span>positive</span><b>{e(t["positive"])}</b><i>{f(t["p"])}</i></p>'
            f'<p class="x"><span>negative</span><b>{e(t["negative"])}</b><i>{f(t["n"])}</i></p></div>')


assert [dsay(a) for a in EU] == [12, 15, 15, 1, 9, 11] and EM["ilk"] == 0 and EM["kendi"] == 81
sayfa("Görev 4 · Bilgi ve ilişki", "Dilden fazlasını taşıyor mu?",
      "Problem: Bir metnin anlamı sözcüklerin toplamından fazlası olabilir. Model ilişkileri, deyimleri, mantığı ve sayıları ne kadar taşıyor?",
      """<p>Bir embedding modelinden hesap yapması ya da mantık yürütmesi beklenmez. Onun işi, metinler arasındaki ilişkiyi vektörlerde yansıtmak. Yine de eğitim sırasında bu bilgilerin izi vektörlere yerleşmiş olabilir. Bu görevde <strong>modelin eksiğini değil, taşıdığı izi arıyoruz</strong>.</p>
<h2>Dört alt test</h2>"""
      + tablo(["Alt test", "Örnek", "Ölçüm"], [
          ["<b>İlişki ve analogy</b><br><small>79 soru, 8 ilişki × 12 çift</small>", "Türkiye → Ankara ise Japonya → ?", "Beklenen sözcük ilk sırada mı?"],
          ["<b>Deyim ve mecaz</b><br><small>24 + 20 triplet</small>", "“Etekleri zil çaldı” hangisine yakın: “çok sevindi” mi, “okulun zili çaldı” mı?", "Deyimsel anlam, aynı sözcükleri taşıyan başka cümleden yakın mı?"],
          ["<b>Mantık ve çıkarım</b><br><small>42 triplet</small>", "“Ali Veli’den önce geldi” ile “Veli Ali’den sonra geldi” aynı mı?", "Aynı bilgiyi veren cümle daha yakın mı?"],
          ["<b>Sayılar</b><br><small>20 triplet, 81 toplama, 0–100</small>", "“3 + 5” hangi sayıya yakın? “kırk yedi” ile “47” eşleşiyor mu?", "Doğru sayı ilk sırada mı?"]], "sol genis")
      + f"""<h2>Yanlış adaylar bilerek benzer</h2>
<p>Bu sorularda yanlış aday, yazılışça kaynağa çoğu kez daha yakın. Örneğin mantık sorularında yalnız harf benzerliğine bakan bir kural {YUZEY["Mantık"][1]} sorunun {YUZEY["Mantık"][0]}’ünü, deyimlerde {YUZEY["Deyim"][1]} sorunun {YUZEY["Deyim"][0]}’ünü bilirdi. Bunun tersi de bir ipucu: “hep daha az benzeyeni seç” diyen bir kural bu iki testte 15 ve 20 doğru alırdı. O yüzden her sonucu iki kuralla birlikte okumak gerekir.</p>
<div class="keep"><p>Yeni soruları ve beklentilerimizi modelleri çalıştırmadan önce yazdık. Beklentiler bölümün sonunda. Bir modelin doğru sonucu, gerçekten o bilgiyi kullandığını kanıtlamaz.</p></div>""", num="4")

# 16
sayfa("Görev 4 · Analogy", "Analogy testi nasıl çalışıyor?",
      "Problem: “Erkek” için “ağabey” neyse, “kadın” için o nedir? Model bu ilişkiyi vektörlerle hesaplayabilmeli.",
      """<p>Bu testin en bilinen örneği <b>kral − erkek + kadın ≈ kraliçe</b>. Vektörler iyi düzenlenmişse “erkekten kadına geçiş” farklı sözcüklerde benzer bir yöne karşılık gelir. O yönü başka bir sözcüğe ekleyince aranan sözcüğe yaklaşılır.</p>
<div class="formula"><b>ağabey − erkek + kadın = ?</b></div>
<h2>Veri</h2>
<p>79 soru var. 40’ı genel Türkçe, 39’u finans alanından. Birkaç örnek:</p>"""
      + tablo(["İlişki", "Soru", "Beklenen"], [[g, f'{e(ana[i]["a"])} − {e(ana[i]["b"])} + {e(ana[i]["c"])}', e(ana[i]["d"])] for g, i in
              (("Aile ve cinsiyet", "a23"), ("Ülke ve şehir", "a4"), ("Ekler", "a38"), ("Ekler", "a48"), ("Ülke ve para birimi", "a13"), ("Finans kurumları", "a61"))], "sol")
      + """<h2>Nasıl ölçtük?</h2>
<p>Elimizde 379 sözcüklük bir liste var. Soruda geçen üç sözcüğü listeden çıkarıyoruz. Kalan 376 sözcük, hesaplanan vektöre yakınlığına göre sıralanıyor.</p>
<p><strong>Top-1:</strong> Beklenen sözcük kaç soruda birinci? <strong>Top-5:</strong> Kaç soruda ilk beşte?</p>
<p><strong>MRR:</strong> Beklenen sözcüğün sırasına göre verilen not. Birinciyse 1, ikinciyse 1/2, onuncuysa 1/10. Sonra bütün soruların ortalaması alınıyor. Sözcük vektörleri birim uzunlukta toplanıp çıkarılıyor.</p>
<p>Listeye bilerek yakın biçimler de kondu. “Vadeli” aranırken “vadesi”, “vadede” ve “vadesiz” de adaylar arasında. Her soruda tek bir sözcük doğru kabul ediliyor; mantıklı başka bir cevap varsa onu saymıyoruz.</p>""")

# 17
ks = sorted(gruplar, key=lambda g: (-gp[g] / len(gruplar[g]), -len(gruplar[g])))
(yx, yy, _), (ax, ay, _) = esli(4, MS[1]), esli(4, MS[2])
sayfa("Görev 4 · Sonuç", "Analogy’de ne kadar başarılı?",
      "Bilge 79 sorunun 44’ünde beklenen sözcüğü ilk sıraya, 69’unda ilk beşe koydu.",
      tablo(["Model", "Top-1 /79", "Yalnız son sözcükle", "Top-5 /79", "MRR"],
            modeller(lambda m: [sum(r == 1 for r in R[m].values()), yalniz(m), sum(r <= 5 for r in R[m].values()), f(sum(1 / r for r in R[m].values()) / 79)]), "ilk")
      + "<p>İkinci sütun bir kontrol: ilişkiyi hiç kullanmadan, yalnız son sözcüğe en yakın olanı seçsek kaç soru bilirdik? Bilge’de 20. Bunların 18’i 44 doğrunun içinde; 26 doğru ilişki vektörüyle geldi. Vektör 2 soruyu da bozdu; net kazanç 24.</p>"
      + f"<p>BGE-M3 ile {ax + ay} soruda ayrışıyorlar: {ax}’sinde Bilge, {ay}’inde BGE-M3 doğru. Bu farkı şansla açıklamak zor. YTÜ E5’e karşı fark ({yx}’ye karşı {yy}) daha belirsiz.</p><h2>İlişki türüne göre Bilge, top-1</h2>"
      + cubuk([(g, gp[g] / len(gruplar[g]), f"{gp[g]}/{len(gruplar[g])}") for g in ks], "Beklenen sözcüğün ilk sırada olduğu sorular. Küçük gruplara dikkat: “Ülke ve dil”de yalnız iki soru var.")
      + "<p>Bilge 20 ek sorusunun 15’ini, dörder soruluk hayvan ve aile gruplarında da toplam 7’sini bildi. Para birimi sorularının onda ikisini bildi, borsa endeksi sorularının hiçbirini bilemedi.</p>")

sayfa("Görev 4 · Hatalar", "Analogy’de nerede yanılıyor?",
      "35 yanlışın 18’inde Bilge, sorudaki son sözcükle aynı kökten ya da ilk üç harfi ortak bir sözcük getirdi.",
      "<h2>Bir akrabada kalanlar</h2><p>Bu sorularda hesap, son sözcüğün yakınındaki başka bir biçimde durdu.</p>"
      + tablo(["Soru", "Beklenen", "Bilge’nin ilki", "Beklenenin sırası"],
              [[f'{e(ana[i]["a"])} − {e(ana[i]["b"])} + {e(ana[i]["c"])}', e(ana[i]["d"]), f'<span class="x">{e(P[3][B][i]["top1"])}</span>', R[B][i]] for i in ("a79", "a46", "a75", "a2", "a11", "a58")], "sol son")
      + "<h2>Aynı türden başka bir sözcüğe gidenler</h2><p>Burada cevap doğru türden: bir para birimi, bir kurum. Ama istenen o değil.</p>"
      + tablo(["Soru", "Beklenen", "Bilge’nin ilki", "Beklenenin sırası"],
              [[f'{e(ana[i]["a"])} − {e(ana[i]["b"])} + {e(ana[i]["c"])}', e(ana[i]["d"]), f'<span class="x">{e(P[3][B][i]["top1"])}</span>', R[B][i]] for i in ("a10", "a12", "a54", "a53", "a62")], "sol son")
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>35 yanlışın 25’inde beklenen sözcük yine ilk beşteydi. Yani Bilge çoğu kez doğru bölgeye varıyor, son adımı kaçırıyor.</p>
<p>Para birimi ve borsa endeksi soruları ise dilden çok dünya bilgisi istiyor: Azerbaycan’ın parasının manat olduğunu bilmek gerekiyor. Düşük sonucun dilden mi, bilgiden mi, aday listesinden mi geldiğini bu test ayırmıyor.</p></div>""")

# 4b ilişki yönü
def ikili(sat, enb, a, b):
    h = f'<div class="key"><span><i style="background:#15232d"></i>{a}</span><span><i style="background:#8496a1"></i>{b}</span></div>'
    for ad, x, y in sat:
        h += f'<div class="y"><span>{ad}</span><div>' + "".join(
            f'<p><i style="width:{z / enb * 84:.2f}%;background:{c}"></i><b>{z}</b></p>' for z, c in ((x, "#15232d"), (y, "#8496a1"))) + "</div></div>"
    return h


sayfa("Görev 4 · İlişkinin yönü", "İlişki vektörü ne katıyor?",
      "Sekiz ilişkinin altısında sonucu iyileştiriyor. Çoğulda iyileştirecek yer kalmamış, neden–sonuçta zarar veriyor.",
      """<p>Bir analogy sorusunu bilmek iki şekilde mümkün. Model ilişkiyi gerçekten taşıyor olabilir. Ya da “Japonya”ya en yakın sözcük zaten “Tokyo” olduğu için cevap kendiliğinden gelmiş olabilir. Bunu ayırmak için sekiz ilişkinin her birinde 12 çiftten 132 soru ürettik ve her soruyu iki kez sorduk: ilişki vektörüyle ve yalnız son sözcükle.</p><figure>"""
      + ikili([(k, v["vektor"], v["yalniz"]) for k, v in sorted(EI.items(), key=lambda t: t[1]["yalniz"] - t[1]["vektor"])], 132, "İlişki vektörüyle", "Yalnız son sözcükle") + "<small>132 sorudan kaçında beklenen sözcük ilk sırada.</small></figure>"
      + f"""<p>Koyu çubuk açık çubuktan uzunsa ilişki vektörü gerçekten işe yarıyor. Başkentte {EI["Ülke → başkent"]["yalniz"]}’dan {EI["Ülke → başkent"]["vektor"]}’ya, para biriminde {EI["Ülke → para birimi"]["yalniz"]}’ten {EI["Ülke → para birimi"]["vektor"]}’e çıkıyor. Çoğulda iki yol da tam puan alıyor; “ev”e en yakın sözcük zaten “evler”.</p>
<div class="keep"><h2>Ne öğrendik?</h2><p>Başkent, para birimi, geçmiş zaman, meslek–yer ve eril–dişil ilişkilerinde vektör gerçekten bilgi ekliyor. Neden–sonuçta tersine zarar veriyor: “yağmur → sel” ile “virüs → hastalık” bu vektör işlemiyle ortak bir yönde buluşmuyor. Bu, başka bir yöntemin de başarısız olacağını göstermez. Zıt anlamda ise iki yol da neredeyse hiç çalışmıyor.</p><p>132 soru 12 çiftin birleşimi olduğu için 132 bağımsız gözlem değil. Her çifti sırayla dışarıda bırakıp yeniden saydık: net kazancın yönü altı ilişkide de değişmedi, ama büyüklüğü tek bir çifte bağlı olabiliyor. Başkentte {LOO[0]} ile {LOO[1]} arasında oynuyor.</p></div>""", "iliski")

sayfa("Görev 4 · İlişkinin yönü", "Aynı ilişkinin okları aynı yöne mi bakıyor?",
      "Çoğul ve geçmiş zamanda evet. Başkentte de belirgin bir ortak yön var. Zıt anlam ve neden–sonuçta fark çok küçük.",
      """<p>“Türkiye”den “Ankara”ya ve “Fransa”dan “Paris”e birer ok çizdiğimizi düşünelim. Oklar paralelse ilişki uzayda bir düzen oluşturmuş demektir. 1 tam paralel, 0 dik, yani ortak yönü yok. Karşılaştırma için eşleri kaydırdık (“Türkiye”den “Roma”ya gibi) ve on bir olası kaydırmanın ortalamasını aldık.</p>"""
      + tablo(["Bilge", "Doğru eşler", "Karıştırılmış, ortalama", "Karıştırılmış, en yüksek"], [[k, f(v["paralel"]), f(v["karisik"]), f(v["karisik_en"])] for k, v in sorted(EI.items(), key=lambda t: -(t[1]["paralel"] - t[1]["karisik"]))])
      + "<h2>Öteki modellerde</h2><p>Aşağıdaki sayılar doğru eşlerin paralelliğinden karıştırılmış eşlerinkini çıkarıyor. Büyük sayı, daha düzenli ilişki demek. Farkları yuvarlamadan hesapladık.</p>"
      + tablo(["Fark"] + list(MODEL.values()), [[k] + [f(EKM[m]["iliski"][k]["paralel"] - EKM[m]["iliski"][k]["karisik"]) for m in MS] for k in sorted(EI, key=lambda k: -(EI[k]["paralel"] - EI[k]["karisik"]))])
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>Çoğul, geçmiş zaman ve başkent ilişkilerinin her biri kendi içinde ortak bir yön taşıyor. Bu, eğitimde ezberlenmediklerini kanıtlamaz; yalnız bilginin düzenli yerleştiğini gösterir. Zıt anlamda doğru eşlerin ortalaması karıştırılmışların yalnız 0,005 üstünde ve en iyi kaydırma doğru eşleri geçiyor; bunu ortak bir yön saymıyoruz. “Büyük–küçük” ile “sıcak–soğuk” başka özelliklerde karşıt, bu yüzden şaşırtıcı değil. Neden–sonuçta da oklar birbirine neredeyse dik.</p></div>""")

# 4c deyim ve mecaz
sayfa("Görev 4 · Deyim ve mecaz", "Deyimsel anlamı seçebiliyor mu?",
      "Mecazda kısmen, deyimde belirsiz. 20 mecazın 15’inde, 24 deyimin 12’sinde kastedilen anlamı seçti.",
      tablo(["Model", "Deyim /24", "Mecaz /20"], modeller(lambda m: [dsay("Deyim", m), dsay("Mecaz", m)]) + [["<i>Daha çok benzeyeni seçen kural</i>", YUZEY["Deyim"][0], YUZEY["Mecaz"][0]], ["<i>Daha az benzeyeni seçen kural</i>", 24 - YUZEY["Deyim"][0], 20 - YUZEY["Mecaz"][0]]], "ilk")
      + "<p>Bilge öteki üç modelden daha çok deyim bildi. Yazı-tura da ortalama 12 deyim bilirdi; bu yüzden toplam sayı tek başına “deyimlerin yarısını biliyor” anlamına gelmez.</p><h2>Bildikleri</h2>"
      + uce("Deyim", 5) + uce("Mecaz", 3) + "<h2>Bilemedikleri</h2>" + uce("Deyim", 2) + uce("Deyim", 15)
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>Bilge bazı deyimlerde deyimsel anlamı, bazılarında aynı sözcükleri taşıyan cümleyi öne alıyor. Hangi deyimi neden bildiğini 24 örnek göstermiyor. “Eli uzun” gibi sözcük sözcük de okunabilen ifadelerde düz anlam baskın çıkıyor. Bu ifadelerin iki okuması da mümkün. Bağlam vermeden sorduğumuz için düz anlamı seçmek her zaman hata sayılmaz. Daha iyi test, aynı ifadeyi iki ayrı bağlamda sormak olur.</p></div>""", "sikuc")

# 4d mantık
sayfa("Görev 4 · Mantık", "Aynı bilgiyi tersinden tanıyor mu?",
      "Bu örneklerde çoğunlukla hayır. 12 ters ilişkinin 11’inde aynı bilgiyi veren cümle geride kaldı.",
      tablo(["Model", "Ters ilişki /12", "Çıkarım /12", "Mantık /18"], modeller(lambda m: [dsay(a, m) for a in ("Ters ilişki", "Çıkarım", "Mantık")])
            + [["<i>Daha çok benzeyeni seçen kural</i>"] + [YUZEY[a][0] for a in ("Ters ilişki", "Çıkarım", "Mantık")], ["<i>Daha az benzeyeni seçen kural</i>", 12, 2, 15]], "ilk")
      + "<h2>Ters ilişki: aynı bilgi, yer değiştirmiş</h2>" + uce("Ters ilişki", 4)
      + """<p>Acaba yine adların sırası mı yanıltıyor? Sınamak için 48 yeni örnekte sırayı eşitledik: doğru cümle “Veli Ali’den sonra geldi”, yanlış cümle “Veli Ali’den önce geldi”. Bilge yine <strong>48’de 0</strong>, öteki üç model de öyle. Denediğimiz sekiz ilişkinin hepsinde, kaynaktaki ilişki sözcüğünü (“önce”, “uzun” gibi) koruyan cümle öne geçti. Bu cümlenin ortak sözcüğü de daha çok; ikisini burada ayıramıyoruz.</p>
<h2>Çıkarım: iki cümleden üçüncüsü</h2>""" + uce("Çıkarım", 1)
      + "<p>Bilge 12’de 9 doğru. Ama harf benzerliği de bunların 8’ini biliyor; sonucu “çıkarım yapıyor” diye okuyamayız.</p><h2>Mantık: koşul cümlesi</h2>" + uce("Mantık", 15) + "<p>Kaynak ile yanlış aday çelişmiyor, ama aynı şeyi de söylemiyor: üyelik gerekli, yeterli olmayabilir.</p>"
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>Bilge cümlelerin neden söz ettiğini iyi yakalıyor, aralarındaki mantıksal ilişkide güvenilir değil. “Yalnız üyeler” ile “bütün üyeler” gibi bir ayrım önemliyse embedding’in üstüne başka bir kontrol gerekir.</p></div>""", "sikuc")


# 4e sayılar
def _toplam():
    u, sn = Uzay(B), [str(n) for n in range(1, 21)]
    v = []
    for x in range(1, 10):
        for y in range(1, 10):
            v.append(u.sirala(u.v[f"{x} + {y}"], [n for n in sn if n not in (str(x), str(y))]).index(str(x + y)) + 1)
    return sum(t == 1 for t in v), medyan(v)


def _yakin(ad):
    u = Uzay(B)
    return sum(u(ad(x), ad(x + d)) > u(ad(x), ad(x + o)) for x in range(11, 90) for d in (1, -1) for o in (10, -10) if 0 <= x % 10 + d <= 9)


TOPLAM, YAKIN = _toplam(), (_yakin(str), _yakin(yaziyla))
assert TOPLAM == (5, 9) and YAKIN == (186, 121)

ONLUK = EB["onluk"]
assert [sum(x[3] for x in ONLUK[k, d]) for k in ("rakam", "yazi") for d in (2, 3, 4, 5)] == [81, 83, 68, 60, 36, 72, 32, 38]
assert [len(ONLUK["rakam", d]) for d in (2, 3, 4, 5)] == [112, 96, 80, 64]
assert all(EKM[m]["mat"]["ben"]["rakam"] for m in MS) and Uzay(B)("47", "57") > Uzay(B)("47", "46") and Uzay(B)(yaziyla(47), yaziyla(57)) > Uzay(B)(yaziyla(47), yaziyla(46))
_ij = [(i, j) for i in range(1, 101) for j in range(i + 1, 101)]


def _fark(kosul):
    v = [x for (i, j), x in zip(_ij, EM["ben"]["rakam"]) if kosul(j - i)]
    return sum(v) / len(v)


ONKAT, KUCUK, OTEKI = _fark(lambda u: u % 10 == 0), _fark(lambda u: u < 10), _fark(lambda u: u > 10 and u % 10)
assert ONKAT > KUCUK > OTEKI


def egri():
    ij = [(i, j) for i in range(1, 101) for j in range(i + 1, 101)]
    seri = {}
    for k, d in EM["ben"].items():
        t = {}
        for (i, j), v in zip(ij, d):
            t.setdefault(j - i, []).append(v)
        seri[k] = [(u, sum(v) / len(v)) for u, v in sorted(t.items()) if u <= 90]
    hep = [y for v in seri.values() for _, y in v]
    alt, ust = min(hep) - 0.02, max(hep) + 0.02
    def X(u):
        return 46 + u * 6
    def Y(v):
        return 14 + (ust - v) / (ust - alt) * 120
    h = ""
    for t in (0.4, 0.5, 0.6, 0.7, 0.8):
        if alt < t < ust:
            h += f'<path d="M46 {Y(t):.1f}H590" stroke="#c3cdd3"/><text x="38" y="{Y(t) + 4:.1f}" text-anchor="end" fill="#566672">{f(t, 1)}</text>'
    for k, renk, ad in (("rakam", "#15232d", "rakamla"), ("yazi", "#8496a1", "yazıyla")):
        h += f'<path d="M' + "L".join(f"{X(u):.1f} {Y(v):.1f}" for u, v in seri[k]) + f'" fill="none" stroke="{renk}" stroke-width="2"/>'
        h += f'<text x="596" y="{Y(seri[k][-1][1]) + (8 if k == "rakam" else 0):.1f}" fill="{"#15232d" if k == "rakam" else "#566672"}" style="font-weight:600">{ad}</text>'
    for u in (1, 10, 20, 30, 40, 50, 60, 70, 80, 90):
        h += f'<text x="{X(u)}" y="152" text-anchor="middle" fill="#566672">{u}</text>'
    return f'<svg viewBox="0 0 660 158" role="img" aria-label="İki sayı arasındaki farka göre ortalama benzerlik">{h}</svg><small>Yatay eksen iki sayının farkı, dikey eksen Bilge’de ortalama benzerlik. 1–100 arasındaki çiftler, farkı 90’a kadar olanlar. En soldaki nokta 99 çifte, en sağdaki 10 çifte dayanıyor. Dikey eksen sıfırdan başlamıyor.</small>'


sayfa("Görev 4 · Sayılar", "3 + 5’in 8 olduğunu biliyor mu?",
      "Bu testte bulamadık. Dört model de 81 işlemin hepsinde sonucu değil, işlemdeki rakamlardan birini en yakın saydı.",
      "<p>Bu soruyu sormamızın nedeni modeli hesapta sınamak değil. Vektörün bir işlemi nasıl temsil ettiğini görmek istiyoruz: sonucunu mu, yoksa yazılışını mı?</p>"
      + tablo(["1’den 9’a kadar 81 toplama"] + list(MODEL.values()), [
          ["Doğru sonuç ilk sırada"] + [EKM[m]["mat"]["ilk"] for m in MS], ["Doğru sonuç ilk üçte"] + [EKM[m]["mat"]["ilk3"] for m in MS],
          ["İşlemdeki rakamlardan biri ilk sırada"] + [EKM[m]["mat"]["kendi"] for m in MS]])
      + f"""<h2>Sonucu değil, rakamları görüyor</h2>
<p>“3 + 5” ifadesine 1’den 20’ye kadar sayılar arasından en yakın olanı aradık. Dört model de 81 işlemin hiçbirinde sonucu ilk sıraya koyamadı. Her seferinde işlemdeki rakamlardan birini seçtiler: “3 + 5” için Bilge “3” dedi. Tablonun ilk ve son satırı bu yüzden aynı bulgunun iki yüzü. Toplamı aynı olan işlemler de birbirine yaklaşmıyor: aynı toplamda ortalama {f(EM["ayni_toplam"], 3)}, farklı toplamda {f(EM["baska_toplam"], 3)}. İki grupta da ortak rakam taşıyan işlemleri karşılaştırmadık.</p>
<h2>İşlemdeki rakamları listeden çıkarınca</h2>
<p>“3” ile “5”i adaylardan çıkarıp yeniden sıraladık. Doğru sonuç Bilge’de 81 işlemin {TOPLAM[0]}’inde birinci oldu, ortanca sırası {TOPLAM[1]}. Rastgele bir sıralamada da yaklaşık 4–5 birincilik beklenirdi.</p>
<h2>Yer değiştirince ne oluyor?</h2>"""
      + tablo(["Yer değiştirince", "Sonuç", "Bilge’de benzerlik"], [["5 + 3 ile 3 + 5", "Aynı", f(EM["topla_yer"], 2)], ["5 − 3 ile 3 − 5", "Farklı", f(EM["cikar_yer"], 2)], ["5 + 3 ile 5 + 4", "Farklı", f(EM["topla_komsu"], 2)]])
      + f"""<p>Tablo, 1’den 9’a iki farklı rakamın 36 çiftinin ortalaması; büyük rakam önde. Yukarıdaki 81 toplama ise ikizleri ve iki sırayı da içeriyor. “5 + 3” ile “3 + 5” çok benzer ({f(EM["topla_yer"], 2)}). Ama “5 − 3” ile “3 − 5” de benzer ({f(EM["cikar_yer"], 2)}), oysa sonuçları farklı. Sayılar, modelin işlemin sonucundan çok içindeki rakamları izlediğini düşündürüyor.</p>
<div class="keep"><h2>Ne öğrendik?</h2><p>Embedding bir hesap makinesi değil ve olması da beklenmez. Bu test yalnız “en yakın sayı” kuralını sınıyor; bilginin vektörde başka bir biçimde durmadığını kanıtlamaz. Hesap gerektiren bir soruyu vektör yakınlığıyla çözemeyiz; böyle soruları bir hesap aracına yönlendirmek gerekir.</p></div>""", "")

sayfa("Görev 4 · Sayılar", "Sayının kendisini tanıyor mu?",
      "Yazılışını evet: rakamdan yazıya 101’de 100, yazıdan rakama 101’de 90 doğru.",
      tablo(["Model", "Rakam → yazı /101", "Yazı → rakam /101", "Ölçü ve oran /20"],
            modeller(lambda m: [EKM[m]["mat"]["rakamdan_yazi"], EKM[m]["mat"]["yazidan_rakam"], dsay("Ölçü ve oran", m)]), "ilk")
      + f"""<p>İlk iki testte 0’dan 100’e kadar 101 sayı var. “47” verip 101 yazılış arasından “kırk yedi”yi, sonra “kırk yedi” verip 101 rakam arasından “47”yi arıyoruz. Bilge bu eşlemede öteki modellerden çok önde.</p><h2>Ölçü ve oran</h2><p>Burada sayıyı tanımak yetmiyor; birimi, saati ya da oranı çevirmek gerekiyor.</p>""" + uce("Ölçü ve oran", 1) + uce("Ölçü ve oran", 15)
      + f"""<p>İkincisinde 14.00 ile “öğleden sonra iki” aynı saat, ama Bilge yanlış adaydaki “dörtte”yi öne aldı. Hep daha çok benzeyeni seçen kural 20 sorunun hiçbirini, hep daha az benzeyeni seçen kural 11’ini bilirdi. Bilge 15 bildi.</p>
<div class="keep"><h2>Ne öğrendik?</h2><p>Bilge bir sayının iki yazılışını yakın tutuyor. Ölçü ve oranda sonuç dağınık; saat ya da birim çevirmek gereken yerde ayrı bir hesap adımı daha güvenli.</p></div>""")

sayfa("Görev 4 · Sayılar", "Yakın sayılar yakın mı duruyor?",
      "Rakamla yazınca bir ölçüde: aynı onluktaki iki sayıdan yakın olanı 352 denemenin 292’sinde seçti. Yazıyla yazınca düzenli bir iz yok.",
      f"""<p>50’nin 49’a 10’dan daha yakın olduğunu biliyor mu? Bakmak için bütün sayı çiftlerini aralarındaki farka göre sıraladık:</p><figure>""" + egri() + f"</figure><p>10’un katlarındaki uçlar dikkat çekici: 23 ile 33 gibi son rakamı ortak sayılar yaklaşıyor. Büyüklüğün izini ayırmak için önce her sayıyı bir komşusuyla ve on uzağıyla yarıştırdık: rakamla 286 denemenin {YAKIN[0]}’sı, yazıyla {YAKIN[1]}’i doğru. Ama bu denemelerde doğru aday hep aynı onlukta; yalnız onlar basamağına bakan bir kural hepsini bilirdi. Üstelik tek tek örnekler yanıltabiliyor: 47’ye Bilge iki yazımda da 46’yı değil 57’yi yakın buldu.</p><h2>İki aday da aynı onlukta olunca</h2>" + tablo(["Adayların uzaklığı", "Örnek: 47’ye hangisi yakın?", "Rakamla", "Yazıyla"], [[f"1 ve {d}", f"46 mı, {47 - d} mi?"] + [f"{sum(x[3] for x in ONLUK[k, d])}/{len(ONLUK[k, d])}" for k in ("rakam", "yazi")] for d in (2, 3, 4, 5)]) + "<p>Yazı-tura yarısını bilirdi. Rakamla dört uzaklıkta da yakın sayı çoğunlukla önde. Yazıyla sonuç uzaklığa göre düzensiz. Aynı sayılar tekrar kullanıldığı için denemeler bağımsız değil.</p>"
      + """<div class="keep"><h2>Ne öğrendik?</h2><p>Sayılar rakamla yazılınca yakın olanlar vektör uzayında da çoğunlukla daha yakın. Yazıyla yazınca bu düzen görünmüyor. İkisi de bir hesap yeteneği anlamına gelmez. “En fazla 500 lira” gibi bir koşulu embedding’e bırakmak yerine ayrı bir filtreyle denetlemek gerekir.</p></div>""", "sikuc")

# 4f özet
sayfa("Görev 4 · Özet", "Bilge neyi taşıyor, neyi taşımıyor?",
      "Bazı sözcük ilişkilerinde ve sayıların adında güçlü. Deyim ve mantıkta sonuç belirsiz. Ters ilişkide zayıf.",
      tablo(["Bilgi", "Bilge", "Karşılaştırma", "Okuma"], [
          ["Sayının yazılışı", "100/101 ve 90/101", "Öteki modellerin en iyisi: 40 ve 32", "<b>Güçlü</b>"],
          ["Sayı yakınlığı, aynı onluk", "Rakam 292, yazı 178 /352", "Yazı-tura: 176", "Rakamla kısmen"],
          ["Geçmiş zaman", f'{EI["Mastar → geçmiş"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Mastar → geçmiş"]["yalniz"]}', "<b>Güçlü</b>"],
          ["Çoğul", "132/132", "Yalnız son sözcük: 132", "<b>Güçlü</b>"],
          ["Ülke → başkent", f'{EI["Ülke → başkent"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Ülke → başkent"]["yalniz"]}', "<b>Güçlü</b>"],
          ["Meslek → yer", f'{EI["Meslek → yer"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Meslek → yer"]["yalniz"]}', "<b>Güçlü</b>"],
          ["Ülke → para birimi", f'{EI["Ülke → para birimi"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Ülke → para birimi"]["yalniz"]}', "Kısmen"],
          ["Eril → dişil", f'{EI["Eril → dişil"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Eril → dişil"]["yalniz"]}', "Kısmen"],
          ["Mecaz", "15/20", "Benzerlik kuralları: 7 ve 13", "Kısmen"], ["Ölçü ve oran", "15/20", "Benzerlik kuralları: 0 ve 11", "Kısmen"],
          ["Deyim", "12/24", "Benzerlik kuralları: 4 ve 20", "Belirsiz"], ["Çıkarım", "9/12", "Benzerlik kuralları: 8 ve 2", "Belirsiz"],
          ["Mantık", "11/18", "Benzerlik kuralları: 3 ve 15", "Belirsiz"],
          ["Zıt anlam", f'{EI["Zıt anlam"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Zıt anlam"]["yalniz"]}', "Zayıf"],
          ["Neden → sonuç", f'{EI["Neden → sonuç"]["vektor"]}/132', f'Yalnız son sözcük: {EI["Neden → sonuç"]["yalniz"]}', "Vektör zarar veriyor"],
          ["Ters ilişki", "1/12 ve 0/48", "Benzerlik kuralları: 0 ve 12", "Zayıf"], ["Toplama, en yakın sayı", "0/81", "Rastgele beklenti: 4", "Bu testte yok"]], "sol sik")
      + """<p>“Benzerlik kuralları” iki basit kuralın doğru sayısı: hep daha çok benzeyen adayı seçen ve hep daha az benzeyeni seçen. Toplamları tutmuyorsa kalan sorularda iki aday eşit benzer. “Okuma” sütunu bizim yorumumuz; testler birbirinden farklı olduğu için satırlar birbiriyle yarıştırılmaz.</p>
<h2>Bu ne işe yarar?</h2>
<p>Bu tablo bir embedding modelini <strong>nerede kullanabileceğimizi</strong> de söylüyor. Semantic routing buna iyi bir örnek: gelen mesaj, anlamına göre doğru bölüme yönlendirilir. Yönlendirme yalnız konuya bakıyorsa bu yeterli olabilir; Bilge konuyu iyi ayırıyor. Her mesajı büyük bir dil modeline sormaktan ucuz olması beklenir, ama maliyeti ölçmedik.</p>
<p>Ama “iptal et” ile “iptal etme”yi, “ben ödedim” ile “bana ödendi”yi ayırmak gerekiyorsa, yönlendirmeden sonra ikinci bir kontrol gerekir. Routing başarısını burada ölçmedik; bu, sonuçlardan çıkardığımız bir öneri.</p>""")

# 17
# beklentiler
T_, H_ = '<span class="s">Tuttu</span>', '<span class="x">Tutmadı</span>'
BEK1 = [["İlişki vektörünün katkısı", "Çoğul ve geçmişte açık", "Geçmişte +22, çoğulda 0", H_], ["Aynı ilişkinin okları", "Her ilişkide daha paralel", "Sekizinde de. Zıt anlamda yalnız +0,005", T_],
        ["Deyim /24", "En az 18", "12", H_], ["Mecaz /20", "En az 16", "15", H_], ["Ölçü ve oran /20", "10–14", "15", H_],
        ["Ters ilişki /12", "En çok 6", "1", T_], ["Çıkarım /12", "6–9", "9", T_], ["Mantık /18", "9–13", "11", T_], ["Toplama /81", "En çok 24", "0", T_],
        ["3 + 5 ~ 5 + 3 ile 5 − 3 ~ 3 − 5", "Birbirine yakın", "0,92 ve 0,85", T_], ["Yazı → rakam /101", "En az %80", "90", T_], ["Sayı büyüklüğü", "Yazılış da etkiler", "Etkiliyor", T_]]
BEK2 = [["Ad sırası doğruyu destekliyor /48", "En az 46", rol(B, "A", "D"), T_], ["Aynı sıra, farklı rol /48", "En az 40", rol(B, "A", "C"), T_], ["İki aday da ters sırada /48", "En az 34", rol(B, "B", "D"), H_],
        ["Ad sırası yanlışı destekliyor /48", "En çok 24", rol(B, "B", "C"), T_],
        ["Aynı sıra puanı yükseltiyor, aile /48", "En az 43", sum((a["skor"]["A"] - a["skor"]["D"]) - (a["skor"]["B"] - a["skor"]["C"]) > 0 for a in HAK[B]["rol"]), T_],
        ["Rol yerine zaman yanlış, aynı çatışma", "En az 12 aile fazla", f'{rol(B, "B", "Z") - rol(B, "B", "C")} aile fazla', T_],
        ["Öteki üç model, sıra yanlışı destekliyor", "Hepsi en çok 24", ", ".join(str(rol(m, "B", "C")) for m in MS[1:]), H_],
        ["Türkçe karaktersiz query’de kayıp /43", "En çok 5", query_kayip(B, "karaktersiz")[0], T_], ["Rastgele harf hatasında kayıp, tek deneme /43", "Karaktersizden çok", query_kayip(B, "rastgele")[0], T_], ["Aynısı, yeni 20 deneme", "En az 18’inde çok", "20’sinde çok", T_],
        ["Ters ilişki, sıra yanlışı destekliyor /48", "En çok 12", ters2(B, "D", "Y1"), T_], ["Ters ilişki, sıra eşit /48", "16–32", ters2(B, "D", "Y2"), H_],
        ["Analogy, yalnız son sözcük /79", "En çok 30", yalniz(B), T_], ["float32 ile değişen karar /7", "En çok 1", "0", T_]]
TUTAN = sum(x[3] == T_ for x in BEK1 + BEK2)
assert (TUTAN, len(BEK1 + BEK2)) == (19, 26) and all(v["paralel"] > v["karisik"] for v in EI.values())
sayfa("Beklentiler", "Beklentilerimiz tuttu mu?",
      f"Ölçümden önce yazdığımız {len(BEK1 + BEK2)} beklentinin {TUTAN}’u tuttu, {len(BEK1 + BEK2) - TUTAN}’si tutmadı.",
      "<p>Yeni testlerin beklentilerini modelleri çalıştırmadan önce, 17 Aralık 2026’da yazdık. Aksi yazmıyorsa Bilge için. İlk üç görevde önceden yazılmış beklenti yok.</p><h2>4. görevin ekleri</h2>"
      + tablo(["Ölçüm", "Beklenti", "Çıkan", ""], BEK1, "sol sik bek") + "<h2>Hakem incelemesinden sonra eklenenler</h2>" + tablo(["Ölçüm", "Beklenti", "Çıkan", ""], BEK2, "sol sik bek")
      + "<p>Ters ilişki ve 20 deneme, hakemden sonraki ilk turun sonuçlarını gördükten sonra eklendi.</p><p><b>Bir düzeltme.</b> Okların paralelliğini 6.1’de “tutmadı” saymıştık. Önceden yalnız “daha paralel” yazdığımız, en az fark koymadığımız için kurala göre tuttu; farkın anlamı ayrı soru (s. 26). “Birbirine yakın” ve “yazılış da etkiler” için de sayı yazmamıştık, oradaki karar bizim yorumumuz.</p>", "siki")

adlar = ["Retrieval, top-1", "Triplet", "Morfoloji", "Karşıtlık", "Analogy, top-1"]


def fark(g, m):
    x, y, _ = esli(g, m)
    return f"{x} – {y}" + (" <b>●</b>" if HOLM[g, m] < 0.05 else ' <b class="bos">●</b>')


assert [k for k, v in HOLM.items() if v < 0.05] == [(4, MS[3]), (0, MS[3]), (1, MS[3]), (4, MS[2])]
sayfa("Bölüm sonu", "Bilge ne kadar başarılı?",
      "Konuyu ve açık karşıtlıkları çok iyi yakalıyor. İki belirgin zayıflığı var: cümlenin kuruluşu değişince işi kimin yaptığı ve aynı bilginin tersinden söylenmesi.",
      tablo(["Görev", "Soru", "Bilge", "Nerede yanılıyor?"], [
          ["Retrieval, top-1", 48, "43", "Tarih, dönem, koşul"], ["Triplet", 160, "151", "Kim, kime, ne yaptı?"], ["Morfoloji", 40, "35", "Tekil / çoğul"],
          ["Karşıtlık", 40, "40", "Bu örneklerde hatası yok"], ["Yazım", 40, "39", "Çok sayıda harf birden değişince"], ["Analogy, top-1", 79, "44", "Para birimi, borsa endeksi"], ["Deyim", 24, "12", "Aynı sözcükleri taşıyan cümle"], ["Mecaz", 20, "15", "Aynı sözcükleri taşıyan cümle"],
          ["Ters ilişki", 12, "1", "İlişki sözcüğü tersine dönünce"], ["Çıkarım", 12, "9", "Eleme, saat ve çıkarma isteyenler"], ["Mantık", 18, "11", "Koşul cümleleri"], ["Ölçü ve oran", 20, "15", "Birim, saat ve oranda dağınık"]], "ozet")
      + """<h2>Bu sayılar nereye kadar geçerli?</h2>
<p>Bu bir analiz çalışması: modelin güçlü ve zayıf yanlarını gösteriyor. Bir benchmark sıralaması ya da gerçek bir uygulamadaki başarı oranı olarak okunmamalı. Her testin kuralı ve zorluğu farklı; satırlar birbiriyle yarıştırılmaz.</p>
<div class="keep"><h2>Bir cümleyle</h2><p>Bilge bu sette konuyu, açık karşıtlığı ve sayıların yazılışını güçlü biçimde ayırıyor. Aynı kişilerin geçtiği iki cümlede kimin ne yaptığını ise, cümlenin kuruluşu değiştiğinde güvenilir biçimde ayıramıyor. “Ali Veli’den önce geldi” ile “Veli Ali’den sonra geldi” gibi tersinden söylenen aynı bilgiyi de tanımıyor.</p></div>""")

sayfa("Bölüm sonu", "Öteki modellerle nerede ayrışıyor?",
      "Ana sorularda analogy’de BGE-M3’ten, üç testte Qwen3’ten ayrışıyor. Rol deneyinde ise Bilge 14, YTÜ E5 34, BGE-M3 36 doğru bildi.",
      "<p>Her hücrede iki sayı var: önce yalnız Bilge’nin bildiği, sonra yalnız öteki modelin bildiği soru sayısı. Nokta (●), bu farkı şansla açıklamanın zor olduğunu gösteriyor.</p>"
      + tablo(["Yalnız Bilge – yalnız öteki", "YTÜ E5", "BGE-M3", "Qwen3"], [[a] + [fark(g, m) for m in MS[1:]] for g, a in enumerate(adlar)])
      + """<p>Bu sette Bilge, Qwen3’ten retrieval, triplet ve analogy’de, BGE-M3’ten analogy’de ayrışıyor. Nokta için iki yönlü tam McNemar testi kullandık ve on beş karşılaştırmayı Holm yöntemiyle birlikte düzelttik (p &lt; 0,05). Bu düzeltmeyi hakem önerisiyle sonradan ekledik. Qwen3’e karşı karşıtlık farkı (7 – 0) düzeltmeden sonra kalmıyor. Nokta olmaması modellerin eşit olduğu anlamına gelmez.</p>
<h2>Ters yönde bir fark: rol deneyi</h2>
<p>Yukarıdaki tablo ana soruları kapsıyor; bu deney on beş karşılaştırmanın dışında. Ad sırasının yanlış cümleyi desteklediği kontrollü deneyde tablo tersine dönüyor: Bilge, YTÜ E5 ve BGE-M3’ün gerisinde. Yani genelde önde görünen model her yerde önde değil.</p>""")

# 18
sayfa("Bölüm sonu", "Buradan nereye?",
      "Bu bölüm Bilge’nin nerede yanıldığını gösterdi. İkinci bölüm hangi dilsel değişikliklerin zorladığını, üçüncü bölüm modelin içinde ne olduğunu araştırıyor.",
      """<h2>Birinci bölümden çıkan üç soru</h2>
<p><b>1.</b> “Pişirdi” ile “pişirtti” arasındaki fark neden bu kadar küçük kalıyor? İkinci bölüm bu eki başka eklerle yan yana sınıyor.</p>
<p><b>2.</b> Yanlış aday kaynağa daha çok benzediğinde model neden ona kayabiliyor? İkinci bölüm aynı olayın farklı yazılışlarını karşılaştırıyor.</p>
<p><b>3.</b> Ad sırası ile rolü ayrı ayrı değiştiren positive ve hard negative’lerle eğitim bu hataları azaltır mı? Retrieval bundan zarar görür mü? Henüz denemedik.</p>
<h2>Bu bölümde geçen terimler</h2>"""
      + tablo(["Terim", "Anlamı"], [
          ["Embedding", "Metni temsil eden sayı dizisi, yani vektör"], ["Token", "Modelin metni böldüğü parça: sözcük, ek ya da harf öbeği"], ["Prompt", "Metnin başına eklenen kısa yönerge"], ["RAG", "Bulunan belgeleri dil modeline verip cevap yazdırma"], ["Cosine similarity", "İki vektörün yakınlığı. 1’e yaklaştıkça daha benzer"],
          ["Query, corpus", "Arama sorusu ve içinde aranan belge arşivi"], ["Retrieval", "Query’ye uyan belgeleri corpus’tan bulup sıralama"],
          ["STS", "İki cümlenin anlamca ne kadar yakın olduğunu ölçme"], ["Triplet", "Anchor (kaynak), positive (aynı anlam), negative (farklı anlam)"],
          ["Hard negative", "Doğruya çok benzeyen ama yanlış olan aday"], ["Top-1, top-5", "Doğru cevabın ilk sırada ya da ilk beşte olması"],
          ["nDCG@10, MRR", "Doğru cevabın sırasını da hesaba katan notlar. En iyisi 1"], ["BM25", "Ortak sözcüklere göre çalışan klasik arama yöntemi"], ["Marj", "Doğru adayın puanı eksi yanlış adayın puanı"]], "sol terim"))

sayfa("Kaynaklar", "Bu çalışma neye dayanıyor?",
      "Veri, kod ve notebook açık. Buradaki sayılar kayıtlı model puanlarından yeniden hesaplanabiliyor.",
      """<h2>Kod, veri ve tekrarlanabilirlik</h2>
<p>Bu çalışmada kullanılan veri setleri, deney kodları, model çıktıları ve Jupyter notebook açık erişime sunulmuştur. Raporlanan sonuçlar, kayıtlı model çıktılarından yeniden hesaplanabilir. Deneyleri sıfırdan çalıştırmak için gerekli kurulum ve kullanım adımları README dosyasında açıklanmıştır.</p>
<p><a href="https://github.com/omrylcn/semeval/tree/bilge-1b-part1-v6.2/experiments/bilge-1b/part1"><b style="font-size:13.4px">github.com/omrylcn/semeval/tree/bilge-1b-part1-v6.2/experiments/bilge-1b/part1</b></a></p>
<p>Bağlantı bu sürüme sabitlenmiştir; depo sonradan değişse de aynı dosyaları gösterir. Kod MIT, veri seti ve rapor CC BY 4.0 lisanslı.</p>
<h2>İlgili çalışmalar</h2>
<p>Burada gördüğümüz davranışların bir bölümü başka dillerde de incelendi. <a href="https://aclanthology.org/2023.eacl-main.268/"><b>Nikolaev ve Padó (2023)</b></a>, cümle modellerinde, iki cümlede ortak geçen adların benzerliği güçlü biçimde belirlediğini, rollerin etkisinin daha düşük kaldığını gösterdi. <a href="https://aclanthology.org/N19-1131/"><b>PAWS (2019)</b></a>, sözcükleri çok benzeyen ama anlamı farklı olabilen cümle çiftlerinden oluşuyor. <a href="https://aclanthology.org/W16-2503/"><b>Linzen (2016)</b></a>, analogy testlerinde son sözcüğün komşuluğunu denetlemenin neden gerekli olduğunu anlatıyor; biz de bu kontrolü uyguladık. <a href="https://aclanthology.org/2020.acl-main.442/"><b>CheckList (2020)</b></a>, modelleri tek puan yerine davranış testleriyle incelemeyi öneriyor. <a href="https://aclanthology.org/2024.eacl-long.139/"><b>NevIR (2024)</b></a>, aramada olumsuzluğu ölçüyor. Ölçülerin tanımları için <a href="https://en.wikipedia.org/wiki/Discounted_cumulative_gain"><b>nDCG</b></a>, <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html"><b>McNemar</b></a> ve <a href="https://www.statsmodels.org/stable/generated/statsmodels.stats.multitest.multipletests.html"><b>Holm</b></a> sayfalarına bakılabilir. Türkçede geniş bir başarı karşılaştırması için <a href="https://aclanthology.org/2025.findings-emnlp.471/"><b style="white-space:nowrap">TR-MTEB (2025)</b></a> var.</p>
<h2>Modeller</h2>
<p><a href="https://huggingface.co/BILGEM-AI/Bilge-embedding-1B"><b>Bilge-embedding-1B</b></a> · <a href="https://huggingface.co/ytu-ce-cosmos/turkish-e5-large"><b>turkish-e5-large</b></a> · <a href="https://huggingface.co/BAAI/bge-m3"><b>bge-m3</b></a> · <a href="https://huggingface.co/Qwen/Qwen3-Embedding-0.6B"><b>Qwen3-Embedding-0.6B</b></a></p>
<h2>Bu çalışmanın sınırları</h2>
<p>Soruları ve cevapları aynı ekip hazırladı. Alt gruplar küçük, bazı sorular aynı kalıbı paylaşıyor. Deyim ve mantık sorularında birden çok okuma mümkün. Dört model farklı boyutta ve farklı eğitilmiş; farkların nedenini bu çalışma söylemez. Sonuçlar gerçek kullanıcı sorguları için bir başarı oranı değildir.</p>
<h2>Rapor sürümleri</h2>
<p><b>1–2</b> · 16 Aralık 2026, ilk raporlar. <b>3</b> · 17 Aralık, baştan yazılan birinci bölüm. <b>4</b> · 17 Aralık, 4. görev genişletildi. <b>5</b> · 17 Aralık, hakem incelemesinden sonra: iddialar daraltıldı, rol deneyi, bozuk yazılmış arama ve ek kontroller eklendi. <b>6</b> · 17 Aralık, girişteki embedding tanımı hakem önerisiyle düzeltildi. <b>6.1</b> · 17 Aralık, depo bağlantısı sürüme sabitlendi. <b>6.2</b> · 17 Aralık, ikinci hakem incelemesinden sonra: aynı yanlış cümleye karşı rol sonucu, aynı onlukta sayı kontrolü ve bir beklentinin sayımı düzeltildi.</p>""")

# Birleştirme
SIKI = {"Modeli hangi sorularla sınadık?", "Modellere tam olarak ne gönderdik?", "Doğru belgeyi bulabiliyor mu?", "Retrieval’da nerede yanılıyor?", "Yakın anlamlar gerçekten yakın mı?", "Bu dağılım ne anlatıyor?",
        "Hangi yazım hatası daha çok etkiliyor?", "Aynı ilişkinin okları aynı yöne mi bakıyor?", "İlişki vektörü ne katıyor?", "Aynı bilgiyi tersinden tanıyor mu?", "3 + 5’in 8 olduğunu biliyor mu?",
        "Yakın sayılar yakın mı duruyor?", "Bilge neyi taşıyor, neyi taşımıyor?", "Bu hatalar bize ne söylüyor?"}
assert SIKI <= {x[1] for x in S}, SIKI - {x[1] for x in S}
S = [(a, b, c, d, f"{x} siki" if b in SIKI else x, y) for a, b, c, d, x, y in S]
N = len(S) + 1
kapak = f'''<section class="sheet cover" id="p01"><header><span>Bilge V1 araştırması · Birinci bölüm</span><span>Sürüm 6.2 · 17 Aralık 2026</span></header>
<div class="words" aria-hidden="true"><span>borç verdi</span><span>borç <em>aldı</em></span></div>
<p class="marka">Bilge-embedding-1B</p>
<h1>Türkçeyi ne kadar iyi anlıyor?</h1>
<p class="sub">TÜBİTAK BİLGEM’in Türkçe embedding modeli, dört görevde</p>
<div class="dort">
<a href="#p06"><b>1</b><span><strong>Retrieval</strong>Soruyu cevaplayan belgeyi bulabiliyor mu?</span></a>
<a href="#p09"><b>2</b><span><strong>Triplet (STS)</strong>Aynı anlamı başka sözlerle tanıyabiliyor mu?</span></a>
<a href="#p17"><b>3</b><span><strong>Dilsel dayanıklılık</strong>Ekleri, karşıtlığı ve yazım hatasını doğru tartıyor mu?</span></a>
<a href="#p21"><b>4</b><span><strong>Bilgi ve ilişki</strong>Analogy, deyim, mantık ve sayıların izini taşıyor mu?</span></a></div>
<div class="ozetk"><h2>Özet</h2><p>Bir embedding modeli, metinleri vektörlere dönüştürerek aralarındaki ilişkileri vektör uzayında temsil etmeyi amaçlar. Hangi metinlerin yakın olması gerektiği, modelin eğitim hedefine ve kullanım amacına bağlıdır. Bu çalışmada Bilge-embedding-1B’nin Türkçede anlam benzerliğini, dilsel farkları ve sözcükler arasındaki ilişkileri ne ölçüde temsil ettiğini dört görevde inceledik. Amacımız sıralamak değil, davranışı analiz etmek. Bilge 48 query’nin 43’ünde doğru belgeyi ilk sıraya, 160 triplet’in 151’inde aynı anlamlı cümleyi öne koydu. Triplet hataları, işi kimin yaptığı değişince yoğunlaşıyor. 48 cümle ailelik kontrollü deneyde, yanlış cümle aynı kalırken doğru cümlede yalnız kişi adlarının yerini değiştirmek doğru sayısını 47’den 14’e indirdi. 0’dan 100’e sayılarda rakamdan yazıya 101’de 100, yazıdan rakama 90 doğru eşledi; ama 81 toplamanın hiçbirinde sonucu en yakın sayı bulmadı. Sonuçlar bu soru setini betimler.</p></div>
<div class="kaynakk"><b>Kod, veri ve tekrarlanabilirlik</b><a href="https://github.com/omrylcn/semeval/tree/bilge-1b-part1-v6.2/experiments/bilge-1b/part1">github.com/omrylcn/semeval/tree/bilge-1b-part1-v6.2/experiments/bilge-1b/part1</a><span>Veri setleri, deney kodları, model çıktıları ve notebook açık. Raporlanan sonuçlar kayıtlı çıktılardan yeniden hesaplanabilir.</span></div>
<footer><span>Veri seti: TR-EmbedEval · 4 görev</span><b>1 / {N}</b></footer></section>'''
govde = [kapak]
for n, (ust, h1, cevap, g, sinif, num) in enumerate(S, 2):
    govde.append(f'<section class="sheet {sinif}" id="p{n:02}"><header><span>{ust}</span><span>Bilge V1 · Birinci bölüm · Sürüm 6.2</span></header><main>'
                 + (f'<div class="num" aria-hidden="true">{num}</div>' if num else "")
                 + f'<h1>{h1}</h1><p class="cevap">{cevap}</p>{g}</main><footer><span>TR-EmbedEval</span><b>{n} / {N}</b></footer></section>')
fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&'
         'family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&display=swap">')
css = (here / "stil.css").read_text()
(here / "index.html").write_text(
    '<!DOCTYPE html>\n<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    "<title>Bilge ne kadar başarılı? · Birinci bölüm</title>\n" + fonts + "<style>" + css + "</style></head><body>\n" + "\n".join(govde) + "\n</body></html>\n")
out = KOK / "output/pdf/Bilge-V1-Bolum-1-Surum-6.2.pdf"
out.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                f"--print-to-pdf={out}", (here / "index.html").as_uri()], check=True, capture_output=True)
print(out, N, "sayfa", gp)
