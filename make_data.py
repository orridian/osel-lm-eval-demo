"""Made the two sample files. SIMULATED answers in the format of lm-evaluation-harness --log_samples. python make_data.py"""

import hashlib
import json
import random

rng = random.Random(5)
sha = lambda x: hashlib.sha256(x.encode()).hexdigest()  # noqa: E731
files = {"samples_sums_model_a.jsonl": [], "samples_sums_model_b.jsonl": []}
for i in range(250):
    a, b = rng.randint(12, 99), rng.randint(12, 99)
    doc, target = {"question": f"What is {a} + {b}?", "answer": str(a + b)}, str(a + b)
    first = rng.random() < 0.70
    second = first if rng.random() < 0.90 else not first
    for rows, ok in zip(files.values(), (first, second), strict=True):
        said = target if ok else str(a + b + 1)
        prompt = f"Q: {doc['question']}\nA:"
        rows.append({"doc_id": i, "doc": doc, "target": target, "arguments": [[prompt, {"until": ["\n"]}]], "resps": [[said]], "filtered_resps": [said],
                     "filter": "none", "metrics": ["exact_match"], "doc_hash": sha(json.dumps(doc)), "prompt_hash": sha(prompt), "target_hash": sha(target), "exact_match": float(ok)})
for name, rows in files.items():
    with open(name, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
