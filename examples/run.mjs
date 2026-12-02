// Run the RX Reed Exhibitions Exhibitor List Scraper on Apify from Node.js.
// npm install apify-client   then   APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN ?? '<YOUR_APIFY_TOKEN>' });

const input = {
    "shows": [
        "wtm-london"
    ],
    "countries": [
        "IT",
        "ES"
    ],
    "withEmailOnly": true,
    "maxResultsPerShow": 0
};

const run = await client.actor('rel8ble/rx-exhibitors-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
writeFileSync('rx-exhibitors-scraper.json', JSON.stringify(items, null, 2));
for (const row of items.slice(0, 5)) console.log(row.show, row.showKey, row.edition);
