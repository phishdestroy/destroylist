<div align="center">

<img src="banner.svg" alt="Liveness Checks" width="900"/>

# Liveness Checks

**Run summaries of the DNS and content probes behind the live lists**


<p align="center">
<img src="https://img.shields.io/badge/scope-run_summaries-c52237?style=for-the-badge" alt="scope"/>
<img src="https://img.shields.io/badge/policy-positive--only--v1-252532?style=for-the-badge" alt="policy"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="https://api.destroy.tools"><img src="https://img.shields.io/badge/API-live-252532?style=flat-square" alt="API"/></a>
<a href="../dns/"><img src="https://img.shields.io/badge/DNS-validation-c52237?style=flat-square" alt="DNS"/></a>
</p>

</div>

---

## Overview

destroylist validates its lists on Cloudflare Workers. Every probe run over a list ends with one small JSON summary here. The domains themselves are published in
[`dns/`](../dns/), [`community/`](../community/) and the root [`list.json`](../list.json). This folder only records
**when** a run happened, **which commit** it checked and **how many** hosts landed in each state.

Each probe overwrites its file in place, so the commit history of a file is the full run log for that probe.

## Contents

| File | Probe | List |
|:-----|:------|:-----|
| [`dns_main.json`](dns_main.json) | DNS resolution (A / AAAA / CNAME / MX / NS) | Primary `list.json` |
| [`dns_community.json`](dns_community.json) | DNS resolution (A / AAAA / CNAME / MX / NS) | `community/blocklist.json` |
| [`content_main.json`](content_main.json) | HTTP content: is a page actually served | Primary `list.json` |
| [`content_community.json`](content_community.json) | HTTP content: is a page actually served | `community/blocklist.json` |

## Fields

```json
{
  "checked_at": "2026-12-19T23:14:59.308029+00:00",
  "published_at": "2026-12-19T23:15:06.462672+00:00",
  "source_commit": "ab9970e815ec67e1642475d446c62eff7d408d84",
  "policy": "positive-only-v1",
  "live": 129406,
  "dead": 103647,
  "unknown": 10716,
  "checked": 243765,
  "oldest_observed_at": "2026-12-18T23:02:15.199020+00:00",
  "newest_observed_at": "2026-12-19T23:14:59.308029+00:00",
  "reused_hosts": 103430
}
```

| Field | Meaning |
|:------|:--------|
| `checked_at` / `published_at` | End of the run and the moment its results were pushed |
| `source_commit` | Commit of `main` whose list was checked |
| `policy` | Version of the classification policy used for the run |
| `live` / `dead` / `unknown` | Hosts in each state; together they add up to `checked` |
| `oldest_observed_at` / `newest_observed_at` | Age range of the observations in this summary; a run can span several hours |
| `reused_hosts` | Hosts whose state comes from an earlier observation in that range instead of a new probe |

> [!NOTE]
> `dead` means "no infrastructure seen right now", not "safe". Dead domains stay in the full lists and can be
> re-registered or reactivated at any time.

## Use it

- **Freshness monitoring:** alert when `checked_at` is older than you expect.
- **Dashboards:** `https://raw.githubusercontent.com/phishdestroy/destroylist/main/checks/dns_main.json`
- **Independent second opinion:** see [`crosscheck/`](../crosscheck/).
