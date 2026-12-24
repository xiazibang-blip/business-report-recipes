# How to compare two supplier PDF price lists by SKU

**Ten rows in each file. Only nine matches.** The first line of the revised quote belongs to a different product. Aligning the two price columns by row would make A-101 look cheaper, even though the supplier raised its price.

[Read in Chinese · 中文复算步骤](zh.md)

| Get the example | Previous quote | Revised quote |
| --- | --- | --- |
| Fictional PDFs | [Current prices](previous.pdf) | [New prices](revised.pdf) |
| Extracted data | [Price and monthly units](previous.csv) | [Price only](revised.csv) |

## Reproduce the monthly cost change

1. Open the two CSVs as plain text. When importing them into Excel, type the SKU column as text so `000817` keeps its leading zeros.
2. In the [browser-based price comparison](https://tablify.tech/static/supplier-price-review.html?utm_source=github&utm_medium=guide&utm_campaign=price_lists), **replace both** prefilled lists with these ten data rows per side. Omit both headers and select CNY. The comparison runs locally.
3. Check the export against [the expected rows](expected.csv). Keep the quantity constant for every matched SKU. Multiply the change in unit price by the previous monthly volume.

| Item | Old price | New price | Monthly units | Impact in CNY |
| --- | ---: | ---: | ---: | ---: |
| A-101 | 12.50 | 14.00 | 240 | +360 |
| C-308 | 8.00 | 8.30 | 500 | +150 |
| 000817 | 9.00 | 10.00 | 80 | +80 |
| B-202 | 36.00 | 33.00 | 80 | −240 |
| G-323 | 4.00 | 3.75 | 320 | −80 |
| Four unchanged items | | | | 0 |
| **Monthly change** | | | | **+270** |

The three increases cost 590 CNY. Two reductions save 320 CNY. A good first negotiation would be A-101. Halving its increase would save 180 CNY per month, bringing the net increase down to 90 CNY.

**Check exceptions before approving the quote.** D-404 has no new price. Counting the missing value as zero would invent 612.50 CNY of savings. F-612 has no old volume. Ask if it replaces D-404 and whether the pack size changed. Confirm currency, tax and freight terms before comparing.

## Start with your own PDF

Try one of the example PDFs in [Tablify](https://tablify.tech/?utm_source=github&utm_medium=guide&utm_campaign=price_lists) and choose CSV. The conversion uploads the PDF, so use an authorized, redacted document with selectable text. Review row counts and any wrapped descriptions or blank cells before using the result.

[Request a worked example](https://github.com/xiazibang-blip/business-report-recipes/issues/new?title=Supplier%20quote%20example&body=Approximate%20monthly%20PDFs%3A%20%0AOne%20step%20to%20check%3A%20%0AExpected%20result%3A%20). Share a rough volume and a fictional edge case only. Never post supplier files, identities or private prices.

Prepared by the Tablify team with fictional prices and volumes.
