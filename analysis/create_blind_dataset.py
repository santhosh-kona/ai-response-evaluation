import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with open(ROOT / "dataset/prompts.csv", encoding="utf-8") as f:
    prompts = {r["prompt_id"]: r["prompt"] for r in csv.DictReader(f)}

with open(ROOT / "dataset/responses.csv", encoding="utf-8") as f:
    responses = list(csv.DictReader(f))

random.SystemRandom().shuffle(responses)

blind_rows = []
mapping_rows = []

for i, row in enumerate(responses, start=1):
    blind_id = f"R{i:03d}"

    blind_rows.append({
        "blind_id": blind_id,
        "prompt_id": row["prompt_id"],
        "prompt": prompts[row["prompt_id"]],
        "response": row["response"]
    })

    mapping_rows.append({
        "blind_id": blind_id,
        "prompt_id": row["prompt_id"],
        "response_id": row["response_id"],
        "model": row["model"]
    })

output = ROOT / "evaluation"

with open(output / "blind_dataset.csv", "w",
          encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=blind_rows[0].keys())
    writer.writeheader()
    writer.writerows(blind_rows)

with open(output / "blind_mapping.csv", "w",
          encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=mapping_rows[0].keys())
    writer.writeheader()
    writer.writerows(mapping_rows)

print(f"Created {len(blind_rows)} anonymized responses.")
print("Blind dataset and mapping generated successfully.")


