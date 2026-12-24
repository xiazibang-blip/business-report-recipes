# From a supplier PDF to an eight-column stock list

A spreadsheet can look complete and still turn a box price into a unit price. In this fictional example, a distributor has five offers to check on **24 December 2026**. Only two are ready for a final review.

[Nevo Sector’s public supplier instructions](https://nevosector.com/suppliers/) illustrate a real request for one row per part in Excel or CSV. The checks below are our own example. There is no affiliation or offer to sell parts.

## Keep the source beside the extracted rows

If the PDF contains a selectable table and you have permission to process it externally, [Tablify](https://tablify.tech/?utm_source=github&utm_medium=guide&utm_campaign=stocklist) can extract the rows. Otherwise use an approved local method. Keep the page number and original wording in a separate review sheet.

Set the part number column to text **before** importing. Compare the first and last record on every page with the source, including any zero at the start of a code. Check footnotes for pack sizes, tax and expiry dates. Leave uncertain cells empty.

| Part number | Brand | Condition | Pieces | Net per piece | Currency | Ships from | Valid through |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| 000817 | Demo A | New | 12 | 8.50 | EUR | Germany | 2027-01-15 |
| B-16 | Demo B | Used | 6 | 19.00 | USD | Canada | 2027-01-10 |
| C-18 | Demo A | New | 30 | | EUR | Spain | 2027-01-05 |
| D-21 | Demo B | Refurbished | 4 | 25.00 | USD | Canada | 2026-12-23 |
| E-04 | Demo C | New | 10 | 9.20 | EUR | France | |

## Resolve exceptions before export

- **C-18** shows €48 per box, net. The source lists 30 pieces in stock but never says how many fit in a box. Ask for the pack size or a net price per piece. Dividing by 30 would use the wrong quantity.
- **D-21** expired yesterday. Ask for a fresh price, quantity and validity date.
- **E-04** has no end date. Confirm the date for this line before using it. Another row’s date may cover a different offer.

**Cross-check** the two remaining rows separately. The first totals 12 × €8.50 = €102.00. The second totals 6 × US$19.00 = US$114.00. Keep totals by currency. If the same part appears in different conditions, keep the offers separate for review.

## Copy the two rows for review

```csv
Part number,Brand,Condition,Pieces,Net per piece,Currency,Ships from,Valid through
000817,Demo A,New,12,8.50,EUR,Germany,2027-01-15
B-16,Demo B,Used,6,19.00,USD,Canada,2027-01-10
```

Import the CSV with the first column set to text. Check that `000817` still has six characters. Reconcile all five input rows against the two exported rows and three holds. Adapt the headings to the recipient’s template before use.

**Doing this every week?** [Ask about a paid stock list review](mailto:tablify-pagesnapshot@agentmail.to?subject=Stock%20list%20review&body=Approximate%20lists%20per%20month%20and%20rows%20per%20list%0A%0ASource%20format%20and%20required%20columns%0A%0AOne%20recurring%20problem%2C%20using%20fictional%20data%0A%0ANo%20attachments%2C%20customer%20records%2C%20personal%20details%20or%20credentials%2C%20please.). Include approximate monthly volume, the required columns and one fictional exception. Leave out attachments, real prices, contact details and credentials.

[See more reporting examples](../README.md)
