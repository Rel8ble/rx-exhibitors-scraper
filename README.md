# RX Reed Exhibitions Exhibitor List Scraper: WTM, IBTM, FIBO

**RX (Reed Exhibitions) exhibitor list scraper** for RX trade shows: sales teams, travel and MICE suppliers, machine builders, fitness brands, publishers and B2B lead-gen agencies get a show's **exhibitor list** as clean JSON, CSV or Excel. Pick **World Travel Market (WTM) London**, **IBTM World**, **IFTM Top Resa**, **Arabian Travel Market**, **EuroBLECH**, **ALUMINIUM**, **FIBO**, **PSI**, **in-cosmetics Global**, **The London Book Fair** or **Infosecurity Europe**, or paste the exhibitor directory URL of any other RX show. Each row is one exhibitor with **company name, website, phone, company e-mail (info@ / sales@ only), country, stand**, brands, products and the show's **product categories**. Use it as a **WTM exhibitor list** download, an **IBTM World exhibitor database**, a **FIBO / EuroBLECH exhibitor export**, or an unofficial **RX exhibitor directory API** from your own code, Make, Zapier or n8n.

It works over plain HTTP, with **no browser and no login**. It reads the same public exhibitor search that powers each show's online directory, 1,000 exhibitors per request, so even the whole WTM London list (about 4,100 exhibitors) takes a few seconds. All twelve built-in shows (about 14,300 exhibitors) took 36 seconds in a local test on 15 Nov 2026.

> **Store page:** [RX Reed Exhibitions Exhibitor List Scraper: WTM, IBTM, FIBO](https://apify.com/rel8ble/rx-exhibitors-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## What it extracts

- **Company**: company name and display name, **website**, **phone**, **company e-mail** (role mailboxes such as `info@`, `sales@`, `reservations@` only), **country** and ISO code, logo.
- **At the show**: show name, edition id, **stand** (`S10-200`, `4.2A52`), co-exhibitor flag and the **main stand holder** (e.g. a national tourism board pavilion), "new exhibitor" flag.
- **Profile**: company description, what the exhibitor wants to achieve at the show, **brands**, product names, the most specific **product categories**, every directory filter by heading (`Products & Services`, `Operating Regions`, `Target Market - Buyer Industries`, `Hotel Capacity` ...), and brochure / PDF links.
- **IDs and links**: RX exhibitor id, organisation id (stable across editions) and the public exhibitor profile URL.

Personal e-mail addresses (first.last@...), free-mail addresses and contact-person names are **never** returned.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| companyName | displayName | website | country | stand | mainStandHolder |
|---|---|---|---|---|---|
| SOF Connect EAD | Vasil Levski Sofia Airport | https://sofia-airport.eu/ | Bulgaria | N4-210 | Ministry of Tourism of The Republic of B... |
| 11-Infotech system Co. Ltd | 11-Infotech system Co. Ltd | https://www.11infotech.com/ | Thailand | S17-230 |  |
| 3 Zinnen AG | 3 Zinnen Dolomites | https://www.dreizinnen.com/en/skiing | Italy | N2-240 | ENIT SPA |
| 33 Seconds | 33 Seconds |  | United Kingdom | N7-410 | Barbados Tourism Marketing Inc |
| 360 Travel Design | 360 Travel Design | https://www.360traveldesign.ie | Ireland | S5-210 | Tourism Ireland |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install "apify-client>=3"
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/rx-exhibitors-scraper").call(run_input={
    "shows": [
        "wtm-london"
    ],
    "countries": [
        "IT",
        "ES"
    ],
    "withEmailOnly": True,
    "maxResultsPerShow": 0
})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/rx-exhibitors-scraper').call({
    "shows": [
        "wtm-london"
    ],
    "countries": [
        "IT",
        "ES"
    ],
    "withEmailOnly": true,
    "maxResultsPerShow": 0
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~rx-exhibitors-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"shows":["wtm-london"],"countries":["IT","ES"],"withEmailOnly":true,"maxResultsPerShow":0}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/rx-exhibitors-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/rx-exhibitors-scraper).

## Pricing

Pay per result: **$1.50 per 1,000 exhibitors** ($0.0015 per row; raised from $0.90 on 1 Dec 2026), charged as the `result` event. Filtered rows and failed requests are never charged.

## Use cases

- **Travel and MICE sales**: every WTM, IBTM, IFTM or ATM exhibitor from your target countries, with website, phone and company mailbox.
- **Industrial prospecting**: EuroBLECH and ALUMINIUM exhibitors by hall and country before you walk the show.
- **Brand and distributor search**: FIBO, PSI or in-cosmetics exhibitors by product category and brand.
- **Market maps**: count exhibitors per country, category or pavilion across shows.
- **Scheduled exhibitor monitoring**: schedule a weekly run on the shows you sell into and diff the exhibitor ids to see who signed up since last week, while there is still time to book meetings.
- **CRM enrichment**: match exhibitor websites and organisation ids to your accounts.

## FAQ

### Which e-mails do I get?

Only company role mailboxes (`info@`, `sales@`, `contact@`, `reservations@` and similar) on the company's own domain. Personal addresses (`jane.doe@...`), free-mail addresses (Gmail, Yahoo, Outlook ...) and contact-person names are dropped by design.

### Which edition do I get?

The edition the show's directory lists today (`eventEditionId`). Directories switch to the next edition when its exhibitor sales open.

### Can I get the directory in another language?

Yes: set `language` to the site locale, e.g. `de-de` for EuroBLECH or `fr-fr` for IFTM. Default is the language of the page you pass, else English.

### How do keywords work?

Each keyword runs the directory's own full-text search (company, description, brands, products), the same as the search box on the site. Hits are deduplicated across keywords.

### My RX show is not in the list. Will its URL work?

If the show's site runs the RX exhibitor directory (most RX sites with an "Exhibitor directory" or "Exhibitor list" page do), yes. The actor reports a clear error in `RUN_SUMMARY` if the page has no RX directory.

### Is this an official RX product?

No. This actor is not affiliated with or endorsed by RX Global / RELX or any show organiser. It reads publicly available exhibitor listings; you are responsible for using the data in line with applicable law (e.g. GDPR, anti-spam rules) and the sites' terms.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
