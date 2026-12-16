"""Apply the item-level v4.1 revision to the frozen v4 source."""

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
source = ROOT / "data/test_data_v4.json"
assert (
    hashlib.sha256(source.read_bytes()).hexdigest()
    == "e3a35653e82df91d45aa2f5c629adb4cd4739d6fcb5c812db79f9f350e84dd5d"
)
data = json.loads(source.read_text())
data["metadata"].update(
    version="4.1",
    description="Synthetic Turkish embedding pilot. Fictional market bulletins. Matched contrasts and explicit analogy alternatives. No independent human validation.",
)
ir, ss, lr, va = data["tasks"].values()
ir["queries"].update(
    {
        "q0": "Merkez Bankası faizi yükseltince fiyatların artışı nasıl yavaşlıyor?",
        "q1": "17 Nisan 2024’te BIST 100 günü kaç puanda kapattı, yüzde kaç değişti?",
        "q2": "2024’ün ilk üç ayında ev kredisi faizleri kaç baz puan oynadı?",
        "q3": "17 Nisan 2024'te dolar/TL kuru nasıl hareket etti?",
        "q4": "17 Nisan 2024’te hangi banka hisse başına ne kadar kâr payı vereceğini açıkladı?",
        "q5": "17 Nisan 2024’te Hazine 10 yıl vadeli tahvil satışından ne kadar para topladı? Bileşik faiz kaçtı?",
        "q7": "eylül 2024 türkiye cari açık kaç dolar",
        "q8": "Hangi şirketin halka arzı için 22 Nisan 2024’te talep toplanması planlanmıştı?",
        "q9": "17 Nisan 2024’te altının gramı da onsu da önceki kapanışın üstüne çıktı mı?",
        "q10": "Temmuz–Eylül 2024 döneminde Türkiye ekonomisi geçen yılın aynı dönemine göre yüzde kaç büyüdü?",
        "q11": "Türkiye’de TÜFE, ÜFE veya Merkez Bankasının faiz kararları ve etkileriyle ilgili yazılar",
        "q12": "Eylül 2023’te bir yıllığına ev tuttum. Eylül 2024’te ilk kez sözleşme yenilerken ev sahibinin yapabileceği en yüksek zam neye bağlı?",
        "q13": "Ev sahibi, evlenecek oğlu oturacak diye bizi çıkarabilir mi? Bir yıllık kontratımız bitiyor.",
        "q14": "işe gireli bir yıl olmadı kendim ayrılırsam kıdem alabilir miyim",
        "q15": "Süresiz kontratla dört yıldır bizde çalışan birine işten çıkaracağımızı en az kaç hafta önceden söylemeliyiz?",
        "q17": "Kızım küçük, boşanınca velayeti bana verildi. Babasından masrafları için her ay para isteyebilir miyim?",
        "q18": "internetten mont aldım vazgeçtim kaç gün içinde satıcıya söylemem lazım",
        "q19": "Mağazadan aldığım çamaşır makinesi bozuk çıktı. Yenisini istemiyorum, satıcıdan başka ne isteyebilirim?",
        "q20": "tip 2 şeker hastası olduğunu insan başta nasıl fark eder",
        "q21": "HbA1c yüzde kaçtan itibaren diyabet sayılıyor?",
        "q22": "Yetişkin biri günde en fazla kaç gram tuz tüketmeli? Daha az tuz yemek yüksek tansiyonu nasıl etkiler?",
        "q23": "doktor tansiyonumu 14'e 9 ölçtü yetişkin için yüksek mi",
        "q25": "grip aşısında kimlere öncelik veriliyor",
        "q29": "Maaşa zam gelince iş hevesi neden bir süre sonra sönebiliyor?",
        "q31": "Marx’a göre fabrikada çalışan biri nasıl oluyor da hem işine hem ürettiği şeye yabancılaşıyor?",
        "q32": "d’hondt hesabıyla partilerin kaç vekil çıkaracağı nasıl bulunur",
        "q33": "2022’de Türkiye’de milletvekili seçimi için ülke barajını yüzde kaça düşürdüler?",
        "q35": "kendi fikrime uyan haberler neden bana daha doğru geliyor",
        "q44": "TL’yi vadeli hesaba yatırdım. Faiz hesabıma geçerken vergi kesiliyor mu?",
        "q46": "Bir yılda bankadaki param %45 arttı, fiyatlar da %60 yükseldi. Alım gücüm ne kadar değişti?",
        "q47": "son gün geçerse ve kartın asgarisini bile ödememişsem ne olur",
    }
)
# Explicit dates remain meaningful: same instruments, different days/periods.
for q, c, body in [
    (
        "q1",
        "c10",
        "Örnek piyasa bülteni, 16 Nisan 2024 — BIST 100 endeksi günü yüzde 0,6 düşüşle 8.220 puandan kapattı. Teknik analizde bir sonraki direnç 8.500 puanda görülüyor.",
    ),
    (
        "q2",
        "c17",
        "Örnek kredi bülteni — 2024’ün ikinci çeyreğinde konut kredilerinde ortalama yıllık faiz 100 baz puan gerileyerek yüzde 35 oldu. Tüketici kredilerine talep arttı.",
    ),
    (
        "q3",
        "c22",
        "Örnek piyasa bülteni, 18 Nisan 2024 — Dolar/TL kuru yüzde 0,3 düşüşle 32,40’a indi. Bankalardaki döviz mevduatı 280 milyar dolara yaklaştı.",
    ),
    (
        "q4",
        "c7",
        "Örnek şirket bülteni — Gediz Bankası 22 Nisan 2024’te hisse başına 2 TL temettü dağıtacağını duyurdu. Bankanın hisseleri günü yüzde 5,2 artışla kapattı.",
    ),
    (
        "q5",
        "c29",
        "Örnek ihale bülteni — Hazine 16 Nisan 2024’teki 10 yıllık tahvil ihalesinde 12 milyar TL borçlandı. Bileşik faiz yüzde 29 oldu.",
    ),
    (
        "q7",
        "c34",
        "Örnek ekonomi bülteni — Türkiye’nin Ağustos 2024’teki cari açığı 3,8 milyar dolar oldu. Aynı ay bütçe açığı da tahminleri aştı.",
    ),
    (
        "q8",
        "c27",
        "Örnek şirket bülteni — Yelken Lojistik’in halka arzında talep toplama 17 Nisan 2024’te başlayacak. Şirket, elde ettiği gelirle tahvil borcunun bir kısmını kapatmayı planlıyor.",
    ),
    (
        "q9",
        "c175",
        "Örnek piyasa bülteni, 18 Nisan 2024 — Ons altın önceki kapanıştaki 2.050 dolardan 2.043 dolara indi. Gram altın da 1.850 TL’den 1.840 TL’ye geriledi.",
    ),
    (
        "q10",
        "c177",
        "Örnek ekonomi bülteni — Türkiye ekonomisi 2024’ün ikinci çeyreğinde geçen yılın aynı dönemine göre yüzde 3,2 büyüdü. Sanayi üretimindeki artışta otomotiv sektörü öne çıktı.",
    ),
]:
    ir["corpus"][c] = body
    if c not in ir["hard_negatives"][q]:
        ir["hard_negatives"][q].append(c)
ir["corpus"]["c35"] = ir["corpus"]["c35"].replace(
    "Politika faizindeki", "TCMB’nin politika faizindeki"
)
ir["corpus"]["c2"] = (
    "TCMB'nin faiz artırımı piyasalarda olumlu karşılandı. Analistler, enflasyon beklentileri gerilerse işletmelerin satış fiyatlarına daha düşük zam yapabileceğini belirtiyor."
)
ir["corpus"]["c41"] = (
    "Hesaptaki tutar artarken alım gücü düşebilir. Örneğin yıl başında 100 liraya aldığın ürünler yıl sonunda 160 lira tutuyor. Bankadaki 100 liran ise 145 liraya çıkmış. Başlangıçtaki sepetin ancak 145/160 kadarını alabiliyorsun. Bu da alım gücünde yaklaşık yüzde 9,4 kayıp demek."
)
ir["relevant_docs"]["q11"]["c146"] = 2
for q, cs in {
    "q30": ["c100"],
    "q35": ["c107", "c110"],
    "q19": ["c69"],
    "q29": ["c97"],
}.items():
    for c in cs:
        assert ir["relevant_docs"][q].pop(c) == 1
        ir["hard_negatives"][q].append(c)
# Make the indirect employment/reward example and warranty exception explicit near misses.
trip = {x["id"]: x for x in ss["triplets"]}


def triple(key, a, p, n):
    trip[key].update(anchor=a, positive=p, negative=n)


triple(
    "tf70",
    "İki aracı kurumdan daha büyük olanı diğerini satın aldı.",
    "İki aracı kurumdan büyüğü küçüğünü satın aldı.",
    "İki aracı kurumdan küçüğü büyüğünü satın aldı.",
)
triple(
    "tf72",
    "Sonradan anlaşıldı ki eski genel müdür şirketi 3 milyon lira dolandırmış.",
    "Şirketin eski genel müdür tarafından 3 milyon lira dolandırıldığı sonradan ortaya çıktı.",
    "Eski genel müdürün şirket tarafından 3 milyon lira dolandırıldığı sonradan ortaya çıktı.",
)
for k, p in {
    "tf9": "Firmanın payları halka sunuluyor.",
    "tg3": "Akşam yemekte pizza yedik.",
    "tg12": "Yapay zekâ teknolojisinde hızlı ilerlemeler oluyor.",
    "tf113": "Bahçemize sarkan ağaç dallarını budamasını komşumdan isteme hakkım var mı?",
    "tf119": "Gözaltı süresi bittiğinde şüpheli salıverildi.",
    "tf120": "Mahkeme, kanıtları yetersiz bulduğu için sanığın beraatine karar verdi.",
    "tf126": "Gribe yakalandım, iki gündür işe gidemiyorum.",
    "tf127": "Gebeliğimin başından bu yana doktorumun tavsiye ettiği folik asidi alıyorum.",
    "tf128": "Dişlerimi fırçaladığım sırada diş etlerimden kan geliyor.",
    "tf136": "Hastanede dolu yatakların oranı onda dokuzun üzerine çıktı.",
    "tf139": "Antropologlar Toroslardaki bir köyün düğün âdetlerini araştırdı.",
    "tf146": "Köyden kente göç büyük şehirlerde gecekonduların daha hızlı inşa edilmesine yol açtı.",
    "tf148": "Ekonomik kriz dönemlerinde daha çok çiftin evliliğini bitirdiği gözleniyor.",
    "tf152": "Sosyal medyanın etkisiyle siyasi kamplar arasındaki ayrışma keskinleşiyor.",
}.items():
    trip[k]["positive"] = p


def read_tsv(filename):
    with (HERE / filename).open(encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))
        assert len({r[0] for r in rows}) == len(rows) == 40
        return {r[0]: r[1:] for r in rows}


morph = read_tsv("morphology.tsv")
neg = read_tsv("negation.tsv")
for row in lr["morphology"]:
    cat, a, p, n = morph[row["id"]]
    row.update(original=a, modified=p, category=cat, contrast=n)
for row in lr["negation"]:
    a, b, p, q = neg[row["id"]]
    row.update(sentence1=a, sentence2=b, rewrite1=p, rewrite2=q)
    row["type"] = {
        "n12": "değil",
        "n13": "zıt_kelime",
        "n15": "zıt_kelime",
        "n16": "zıt_kelime",
        "n17": "zıt_kelime",
        "n18": "olumsuzluk_eki",
        "n21": "olumsuzluk_eki",
        "n23": "olumsuzluk_eki",
        "n29": "yok",
        "n39": "zıt_kelime",
        "n0": "zıt_kelime",
        "n3": "zıt_kelime",
        "n20": "olumsuzluk_eki",
        "n38": "gereklilik",
    }.get(row["id"], row["type"])
for r in lr["typo"]:
    for before, after in {
        "bıldu": "buldu",
        "oynıyor": "oynuyor",
        "hazırka": "hazırla",
        "vedi.": "verdi.",
        "ambülans": "ambulans",
        "yanlız yaşamaktan": "yalnız yaşamaktan",
        "heralde": "herhalde",
        "banada": "bana da",
        "ertelendimi": "ertelendi mi",
    }.items():
        r["typo"] = r["typo"].replace(before, after)
    if r["id"] == "t28":
        r["correct"] = "Ambulans kazadan on dakika sonra geldi."
        r["typo"] = "Ambulans kazadan on dakka sonra geldi."
    r["type"] = {"harf_değişimi": "harf_takası"}.get(r["type"], r["type"])
    if r["id"] == "t29":
        r["type"] = "harf_takası"
    r["scope"] = (
        "toplu"
        if r["type"] == "türkçe_karakter" or r["id"] in ("t38", "t39")
        else "tek"
    )
for x in va["analogies"]:
    if x["id"] in ("a5", "a6", "a9", "a33"):
        x["category"] = "sıfat_karşıtlığı"
    if x["id"] == "a17":
        x.update(
            b="alıcı",
            a="satıcı",
            c="borçlu",
            d="alacaklı",
            category="karşılıklı_roller",
        )
    if x["id"] == "a44":
        x["category"] = "morfoloji_lik_nesne"
    if x["id"] == "a45":
        x["category"] = "morfoloji_lik_soyut"
extra = """gelen gelmiş gelir gelse gelsin gelmek gider gidiyor gitmese gittin gidecek gitmiş koştu koşuyor koşar koşmalı koşmak koşacaklar baktı bakar bakacak bakmış bakmak bakıyordu evim evi evden evin evde evlerim arabası arabalar arabaya arabamı araban arabada okulun okulu okulda okuldan okulum okullar okuyan okudu okuyor okuma bekliyor bekledi bekleme beklesin bekler bekleyen gözler gözcü gözü gözle gözün gözlü iyiye iyice iyisi iyiler iyiyim iyileş balıklar balığı balıklı balıktan balıkçılık balıksız şekersiz şekere şekeri şekerler şekerden şekerlik işler işi işçi işte işten işli Almanlar Almanya Almanlara Almancadan Almanlarla Almanların tahvili tahvilin tahvile tahvillerde tahvilden tahvillerim düşer düşüyor düşmüş düşmediği düşecek düşse borsalar borsada borsaya borsanın borsayı borsacılık ihracata ihracatın ihracatı ihracatta ihracattan ihracatçılar faize faizler faizden faizin faizi vadeler vadeye vadesi vadesiz vadede vadenin"""
base = {x[k] for x in va["analogies"] for k in "abcd"}
va["config"].update(
    vocabulary_sources=["analogies", "extra_candidates"],
    extra_candidates=sorted(set(extra.split()) - base),
)
with Path(sys.argv[1]).open("x", encoding="utf-8") as output:
    output.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
