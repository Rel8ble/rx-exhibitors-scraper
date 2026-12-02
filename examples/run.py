"""Run the RX Reed Exhibitions Exhibitor List Scraper on Apify and save the rows to rx-exhibitors-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "shows": [
        "wtm-london"
    ],
    "countries": [
        "IT",
        "ES"
    ],
    "withEmailOnly": True,
    "maxResultsPerShow": 0
}

run = client.actor("rel8ble/rx-exhibitors-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("rx-exhibitors-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("rx-exhibitors-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("show"), row.get("showKey"), row.get("edition"))
