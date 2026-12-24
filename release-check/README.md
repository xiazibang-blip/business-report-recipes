# Turn two screenshots into a client-ready release report

A quick-start command on our own homepage pointed at a placeholder. The page rendered normally. A customer copying the command still had to guess which host to call. The report puts the two versions side by side and explains the consequence in one sentence per image.

**[Download the finished example](https://raw.githubusercontent.com/xiazibang-blip/business-report-recipes/main/release-check/example.html)** using Save As, then open the HTML file in a browser. GitHub may show the HTML source. These two 1280 px screenshots were captured in a browser on our own public site. The report documents visible text. It cannot establish that authentication, billing or a live request works.

## Make a report for your own release

Download [report.py](report.py). Run it with Python 3.9 or newer in a folder with two trusted PNG screenshots at the same width. No package install, external API or account is needed. The original PNGs are embedded in the HTML. Remove any sensitive content and metadata **before** making or sharing the file.

```sh
python3 report.py before.png after.png \
  --title "The checkout now explains which field to fix" \
  --old "An invalid postcode only highlighted the form in red." \
  --new "The message names the postcode field and gives an example." \
  --output checkout.html
```

Open the result and scroll each panel. Use a separate pair for mobile. The script checks the PNG headers, size limits and widths, escapes captions, and refuses to overwrite an existing report. Use PNGs up to 8 MiB and 32 megapixels each. Only use images from a source you trust.

## Plan recurring checks

For 25 sites with three pages, two widths and a pair of before and after captures, each release cycle needs 300 images. Two cycles in a month require 600. Capture only affected pages when possible. A one-page change across the same 25 sites needs 100 images per cycle.

The [screenshot planner](https://pagesnapshot.com/static/screenshot-planner.html?utm_source=github&utm_medium=guide&utm_campaign=release_check) helps estimate this volume. Count a before-and-after pair as two runs. If you need scheduled captures, your own job can call [PageSnapshot](https://pagesnapshot.com/?utm_source=github&utm_medium=guide&utm_campaign=release_check) for each approved public URL. This optional API uses a key and has a monthly allowance. Keep the key outside the report and repository.

[Request a sample workflow](https://github.com/xiazibang-blip/business-report-recipes/issues/new?title=Release%20report%20example&body=Approximate%20sites%20per%20month%3A%0AWhat%20the%20client%20needs%20to%20see%3A%0A). Share only counts and a fictional situation. Leave out URLs, screenshots of private sites and credentials.

Maintained by the PageSnapshot team.
