# Yugandhar Dhande · AI/ML engineering

[Portfolio](https://yugandhard007.github.io/) · [Sales Report Auditor](https://yugandhard007.github.io/#product)

The homepage presents three selected case studies, the Sales Report Auditor demo, experience and a filterable project library. The interactive example switches between two precomputed November 2011 totals from UCI Online Retail. No visitor data is uploaded.

## Update the site

1. Edit the profile in `data/site.json` and case studies in `data/projects.json`. Keep project slugs stable. The builder selects featured projects from `featured_order`. Adapt the visual in `showcase()` when changing that list.
2. Place static assets under `assets/`. Keep private files and credentials outside this repository.
3. Run `python3 build.py`, then `python3 -m http.server 8000 --bind 127.0.0.1` to review locally. Test the project filters, Search, detector threshold, customer ID switch, videos and contact links on narrow and wide screens.
4. Commit the content, templates, assets and regenerated HTML together. GitHub Pages publishes the repository root on the main branch. Check the Pages deployment and live URLs after pushing.

The Python builder uses the standard library. No JavaScript build pipeline is needed. The optional media sync utility is for the original local workspace.

## Data and media

The demonstration and sample sales report adapt [D. Chen, Online Retail (2015), UCI](https://doi.org/10.24432/C5BW33) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The example uses November 2011 invoice lines, signed quantities, positive prices and penny rounding per line. It compares storewide net sales with sales tied to a customer ID. The £329,348.51 difference reflects a filter. It does not measure revenue loss.


## Vision replay

The main interaction replays four previews and a separate 330-image EU/US OpenALPR benchmark. See [the recorded data and reproduction steps](https://github.com/yugandhard007/license-plate-privacy-blurring#what-two-fewer-misses-cost). The preview uses the project's original before/after montage and saved box coordinates. Extra boxes can be real unlabelled plates. The data does not support precision estimates. Run the detector audit before updating data/thresholds.json, then rebuild.
