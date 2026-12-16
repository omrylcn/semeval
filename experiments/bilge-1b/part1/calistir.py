"""Modelleri çalıştırır ve ham puanları yanındaki sonuc/ klasörüne yazar.

Ana sorular (4 görev, 407 soru) semeval kütüphanesiyle, 4. görevin ekleri buradaki
metin listesiyle ölçülür. Örnek: python experiments/bilge-1b/part1/calistir.py --model bge-m3 --cihaz cpu
"""
import argparse
import gc
import json
import os
from pathlib import Path

import numpy as np
import torch

from semeval.core.config import load_settings
from semeval.core.model_profiles import load_encoder, load_profiles
from semeval.core.runner import TaskRunner, run_record

BURASI = Path(__file__).resolve().parent
KOK = BURASI.parents[2]
SORU = KOK / "data" / "test_data_v4_1.json"
EK = BURASI / "veri" / "bilgi_mantik_v1.json"
SONUC = BURASI / "sonuc"

BIR = "sıfır bir iki üç dört beş altı yedi sekiz dokuz".split()
ON = "_ on yirmi otuz kırk elli altmış yetmiş seksen doksan".split()


def yaziyla(n):
    if n == 100:
        return "yüz"
    if n < 10:
        return BIR[n]
    return ON[n // 10] + (" " + BIR[n % 10] if n % 10 else "")


def metinler(ek):
    """Ek ölçümlerde geçen bütün metinler, tekrarsız ve sabit sırada."""
    m = [t[k] for u in ek["uclu"].values() for t in u for k in ("anchor", "positive", "negative")]
    m += [w for ciftler in ek["iliski"].values() for c in ciftler for w in c]
    m += [f"{a} + {b}" for a in range(1, 10) for b in range(1, 10)]
    m += [f"{a} - {b}" for a in range(1, 10) for b in range(1, 10) if a != b]
    m += [str(n) for n in range(101)] + [yaziyla(n) for n in range(101)]
    return list(dict.fromkeys(m))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", nargs="*", default=list(load_profiles()))
    p.add_argument("--cihaz", default="auto")
    p.add_argument("--yigin", type=int, default=8)
    p.add_argument("--yalniz-ek", action="store_true", help="ana dört görevi atla")
    a = p.parse_args()
    SONUC.mkdir(exist_ok=True)
    ek = json.loads(EK.read_text())
    metin = metinler(ek)
    ayar = load_settings()
    ayar.model.batch_size = a.yigin
    for ad in a.model:
        enc = load_encoder(ad, device=a.cihaz)
        v = enc.encode(metin, role="sts", batch_size=a.yigin, convert_to_tensor=True).float().cpu().numpy()
        assert v.shape[0] == len(metin) and np.isfinite(v).all()
        np.savez_compressed(SONUC / f"{ad}_ek.npz", metin=np.array(metin), vektor=v)
        kayit = run_record(enc, os.path.relpath(EK), batch_size=a.yigin, role="sts")
        (SONUC / f"{ad}_ek.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=1) + "\n")
        if not a.yalniz_ek:
            r = TaskRunner(enc, settings=ayar).run(os.path.relpath(SORU))
            hata = [t.task_name for t in r.task_results if not t.is_success()]
            assert not hata, hata
            r.save(str(SONUC / f"{ad}.json"))
        print(ad, v.shape, "tamam", flush=True)
        del enc
        gc.collect()
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
