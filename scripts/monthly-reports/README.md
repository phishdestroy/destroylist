<div align="center">

<img src="banner.svg" alt="Monthly reports page" width="900"/>

# Monthly reports page

**Interactive archive of the monthly threat reports**


<p align="center">
<img src="https://img.shields.io/badge/data-rootlist%2FYYYY%2FMM-c52237?style=for-the-badge" alt="data"/>
<img src="https://img.shields.io/badge/rebuilt-every_3_hours-252532?style=for-the-badge" alt="rebuilt"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="https://phishdestroy.github.io/destroylist/scripts/"><img src="https://img.shields.io/badge/community_site-252532?style=flat-square" alt="Site"/></a>
</p>

</div>

---

## Overview

Interactive archive of the monthly threat reports in [`rootlist/`](../../rootlist/):
monthly and cumulative charts, daily activity, top registrars and domain zones,
VirusTotal coverage, a CSV export and searchable records for every month.

Live page: https://phishdestroy.github.io/destroylist/scripts/monthly-reports/

## How it updates

`build_data.py` reads every `rootlist/YYYY/MM/YYYY-MM-threats.json` and writes
`data/index.json`, `data/YYYY.json` and `data/YYYY-MM-indicators.json`.
The Pages workflow runs it before every deploy (every 3 hours and on changes
under `scripts/`), so new monthly reports appear on the page without any manual
step. The `data/` directory is generated and not committed.

Links: `?year=2026&month=07` opens a specific month.
