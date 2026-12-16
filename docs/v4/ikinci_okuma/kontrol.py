"""Exploratory v4 sensitivity checks. Run once per local model profile."""

import csv
import hashlib
import json
import sys
from pathlib import Path

import torch
from sentence_transformers import util

from semeval.core.model_profiles import load_encoder

folder = Path(__file__).resolve().parent
source = folder.parents[2] / "data/test_data_v4.json"
assert (
    hashlib.sha256(source.read_bytes()).hexdigest()
    == "e3a35653e82df91d45aa2f5c629adb4cd4739d6fcb5c812db79f9f350e84dd5d"
)
tasks = json.loads(source.read_text())["tasks"]
name = sys.argv[1]
output = Path(sys.argv[2])
encoder = load_encoder(name, device="cuda")


def encode(items):
    return encoder.encode(
        items,
        batch_size=32,
        role="sts",
        convert_to_tensor=True,
        show_progress_bar=False,
    )


pairs = tasks["linguistic_robustness"]["negation"]
with (folder / "eslenik.tsv").open() as f:
    variants = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
assert len(variants) == len(pairs) == 40
a, b, p, q = [
    encode(group)
    for group in (
        [r["sentence1"] for r in pairs],
        [r["sentence2"] for r in pairs],
        [variants[r["id"]]["birinci_yeniden"] for r in pairs],
        [variants[r["id"]]["ikinci_yeniden"] for r in pairs],
    )
]
results = []
for i, r in enumerate(pairs):
    s = util.cos_sim(
        torch.stack([a[i], b[i]]), torch.stack([b[i], p[i], q[i]])
    ).tolist()
    results.append(
        {
            "id": r["id"],
            "zıt": s[0][0],
            "aa": s[0][1],
            "ab": s[0][2],
            "bb": s[1][2],
            "ba": s[1][1],
        }
    )
analogies = tasks["vector_arithmetic"]["analogies"]
vocab = sorted({x[k] for x in analogies for k in "abcd"})
e = encode(vocab)
for x in analogies:
    i, j, k = [vocab.index(x[c]) for c in "abc"]

    def rank(z, excluded=(i, j, k), target=x["d"]):
        scores = util.cos_sim(z, e)[0]
        return [
            vocab[idx]
            for idx in scores.argsort(descending=True).tolist()
            if idx not in excluded
        ].index(target) + 1

    results.append({"id": x["id"], "c": rank(e[k]), "abc": rank(e[i] - e[j] + e[k])})
output.mkdir(exist_ok=True)
(output / (name + ".json")).write_text(
    json.dumps(results, ensure_ascii=False, indent=1) + "\n"
)
print(name, "OK")
