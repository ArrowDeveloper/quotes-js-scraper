import json
import csv

def StoreJson(OUTPUT_DIR, data):
    print("Storing Json...")
    with open(OUTPUT_DIR, "w", encoding="utf-8") as f:
        json.dump(data,f, indent=2, ensure_ascii=False)

def StoreCsv(OUTPUT_DIR, data):
    print("Storing CSV...")
    for value in data:
        value["tags"] = ",".join(value["tags"])
    with open(OUTPUT_DIR, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["author", "quote","tags"])
        writer.writeheader()
        writer.writerows(data)

def StoreError(OUTPUT_DIR, data):
    with open(OUTPUT_DIR, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
