# Business report recipes

Six worked examples for recurring client reports. [Download any of the four offline tools](https://github.com/xiazibang-blip/business-report-recipes/releases/tag/v0.1.0) from **Assets** and open the HTML file in a browser. Each includes fictional data.

**Need a recurring report?** Ask privately about paid help with [supplier files](mailto:tablify-pagesnapshot@agentmail.to?subject=Recurring%20supplier%20report&body=Files%20per%20month%20and%20approximate%20row%20count%0A%0AInput%20format%0A%0ADesired%20report%20or%20checks%0A%0ANo%20attachments%2C%20customer%20records%2C%20personal%20details%20or%20credentials%2C%20please.) or [website screenshots](mailto:tablify-pagesnapshot@agentmail.to?subject=Recurring%20screenshot%20report&body=Approximate%20page%20count%20and%20screen%20widths%0A%0ARuns%20per%20month%0A%0AWhat%20a%20client%20needs%20to%20see%20in%20the%20report%0A%0ANo%20attachments%2C%20customer%20records%2C%20personal%20details%20or%20credentials%2C%20please.). Describe the volume, frequency and output you need. Please leave out files, customer details and keys.

| Task | Start here | Check the result |
| --- | --- | --- |
| Prepare a distributor stock list from a PDF | [Eight columns and a copyable CSV](stocklist/README.md) | Five offers, two for review and three on hold |
| Check a catalog for duplicate and invalid barcodes | [Download the offline SKU and GTIN checker](https://github.com/xiazibang-blip/business-report-recipes/raw/refs/heads/main/catalog-check.html) · [View source](catalog-check.html) | Paste two columns from Excel. Seven of eight example rows need review. |
| Detect a partial CSV import | [Python walkthrough](batch-gate/README.md) | Distinguish rejected rows from an incomplete write in three test runs |
| Compare two supplier PDFs | [Ten-row walkthrough](supplier-quotes/README.md) · [中文教程](supplier-quotes/zh.md) | Nine matches, two exceptions, 270 CNY more per month |
| Review a supplier statement | [Download the example](https://github.com/xiazibang-blip/business-report-recipes/raw/refs/heads/main/supplier-statement.html) · [View source](supplier-statement.html) | Four exceptions, a $45 net difference and two offsetting $80 discrepancies |
| Show a client what changed on a website | [Two screenshots to one HTML report](release-check/README.md) | Download the example or create a report from your own PNGs |

The two browser tools below also run locally. Open either HTML file from a local copy. Calculating a result sends no file data or API requests.

## Compare two supplier prices by SKU

[Open the price comparison](https://tablify.tech/static/supplier-price-review.html) or use [supplier-price-review.html](supplier-price-review.html).

1. Copy the data rows from [the original price list](previous.csv) and [the revised price list](revised.csv) into the matching boxes. Skip the column headings. The initial example is already filled in.
2. Select CNY for these fictional prices. Review the change for each item and download the CSV.
3. Check the figures below. A missing quote stays out of the total until you have a new price.

| Check | Expected |
| --- | ---: |
| Matched SKUs | 4 |
| New / missing | 1 / 1 |
| Increases | 510.00 |
| Savings | 240.00 |
| Change in monthly spend | +270.00 |

The calculation uses the previous volume for each item. Keep pack sizes, currencies, taxes and freight terms consistent. Codes are case sensitive. Duplicate codes are rejected. The calculator accepts up to 1,000 rows in each list, two price decimals, and whole quantities. Use plain comma-separated or tab-separated rows without thousands separators or embedded commas. Import the SKU column as text to preserve leading zeros.

For selectable PDF tables, [Tablify](https://tablify.tech/) can produce the initial spreadsheet. Only send a document to an external converter if you have permission. The price comparison itself runs locally.

## Estimate screenshot volume for client websites

[Open the screenshot planner](https://pagesnapshot.com/static/screenshot-planner.html) or use [screenshot-planner.html](screenshot-planner.html).

Set the number of sites, pages per site, viewport widths and monthly runs. A team checking three pages at two widths on 25 sites four times per month needs 600 captures. Changing to five sites gives 120. Test a workload above 10,000 and the planner flags the plan limit.

The planner can also prepare a Bash command. Review it before running. Executing the command calls [PageSnapshot](https://pagesnapshot.com/) and consumes API allowance. Use a fresh directory, supply the key locally as `PAGESNAPSHOT_API_KEY`, and only capture public URLs you have permission to use. Never put a key in a URL, repository or issue. Confirm current plan limits on the provider's website.

## Request a worked example

Which step still takes time every week? Pick a topic to open a **public GitHub issue**. Include an approximate monthly volume and the output you need. Use fictional data only. Leave out files, personal details, links, real prices and API keys.

- [Supplier price lists](https://github.com/xiazibang-blip/business-report-recipes/issues/new?title=Supplier%20price%20lists%20example%20request&body=This%20is%20a%20public%20request.%20Use%20fictional%20data%20only.%20Leave%20out%20names%2C%20contact%20details%2C%20links%2C%20files%2C%20prices%20and%20credentials.%0A%0AApproximate%20monthly%20PDFs%20(a%20range%20is%20fine)%3A%0A%0AWhat%20I%20check%20by%20hand%3A%0A%0AExample%20output%20I%20would%20like%20to%20see%3A%0A) for a table you need to compare or export.
- [Website screenshots](https://github.com/xiazibang-blip/business-report-recipes/issues/new?title=Website%20screenshots%20example%20request&body=This%20is%20a%20public%20request.%20Use%20fictional%20data%20only.%20Leave%20out%20names%2C%20contact%20details%2C%20links%2C%20files%2C%20prices%20and%20credentials.%0A%0AApproximate%20monthly%20screenshots%20(a%20range%20is%20fine)%3A%0A%0AWhat%20I%20check%20by%20hand%3A%0A%0AExample%20output%20I%20would%20like%20to%20see%3A%0A) for a recurring client report.

## Feedback

A useful issue includes a fictional input, expected output, browser and actual result. Leave out customer records, real pricing, screenshots of private sites and credentials.

These examples are maintained on behalf of Tablify and PageSnapshot.
