<div align="center">

<img src="banner.svg" alt="Crosscheck" width="900"/>

# Crosscheck

**A second, independent liveness scan of every listed domain, plus the takedowns it can see**


<p align="center">
<img src="https://img.shields.io/badge/vantage-independent_hosts-c52237?style=for-the-badge" alt="vantage"/>
<img src="https://img.shields.io/badge/updated-daily-252532?style=for-the-badge" alt="updated"/>
</p>


<p align="center">
<img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fphishdestroy%2Fdestroylist%2Fmain%2Fcrosscheck%2Fbadge_live.json&style=flat-square" alt="live (2nd vantage)"/>
<img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fphishdestroy%2Fdestroylist%2Fmain%2Fcrosscheck%2Fbadge_takedowns.json&style=flat-square" alt="visible takedowns"/>
<img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fphishdestroy%2Fdestroylist%2Fmain%2Fcrosscheck%2Fbadge_cloaked.json&style=flat-square" alt="seen only outside Cloudflare"/>
</p>

</div>

---

## Overview

Phishing kits cloak. They show a blank page, a 403 or a parked page to scanners and datacenter IPs, and serve
the real thing to victims. One vantage point is not enough to call a domain dead.

Once a day (results land around 22:30 UTC), every domain in the primary and community lists is fetched again from independent
hosts, outside Cloudflare, with a direct DNS `A` lookup, then `GET https://` and a fallback to `http://` (redirects followed,
first 64 KB read). The result is compared with destroylist's own validation, which runs on Cloudflare Workers
(summaries in [`checks/`](../checks/)).

- **Live here, not there**: the site serves content to the second vantage but not to Cloudflare egress. Most often
  this means cloaking.
- **Live there, not here**: the reverse, often short-lived or region-bound hosting.
- **Takedowns**: states that only a real fetch reveals: suspended by the host, parked by the registrar, or behind a
  Cloudflare phishing warning.

A live domain is counted as dead only after two consecutive dead scans. A domain that comes back counts as live
again on the next scan. A run that covers less than half of the domains is not published.

## Contents

| File | Description |
|:-----|:------------|
| [`summary.json`](summary.json) | Daily totals: coverage, every observed state, agreement with the main checks, takedowns, died / revived |
| [`only_live_here.txt`](only_live_here.txt) | Live from the second vantage only (one hostname per line) |
| [`only_live_there.txt`](only_live_there.txt) | Live in the main checks only |
| [`takedowns.csv`](takedowns.csv) | `domain,state,since` for every visible takedown (`SUSPENDED`, `PARKED`, `CF_WARNING`) |
| `badge_live.json`, `badge_takedowns.json`, `badge_cloaked.json` | [Shields.io endpoint](https://shields.io/badges/endpoint-badge) badges shown above |

## States

| State | Meaning |
|:------|:--------|
| `LIVE` | Resolves and serves content |
| `BLOCKED` | 401 / 403 / 429 / 451 or a bot challenge: the site is up but refuses the fetch |
| `EMPTY` | 404 / 410 |
| `SERVER_ERROR` | 5xx from the origin |
| `ORIGIN_DOWN` | Cloudflare 52x / 530: the CDN answers, the origin behind it does not |
| `HTTP_ERROR` | No HTTP response at all (connection, TLS or timeout failure) |
| `NXDOMAIN` / `NO_DNS` | Name does not exist / has no `A` record |
| `PARKED` | Registrar or parking page: **takedown** |
| `SUSPENDED` | Hosting provider suspension page: **takedown** |
| `CF_WARNING` | Cloudflare suspected-phishing interstitial: **takedown** |

`NXDOMAIN`, `NO_DNS`, `HTTP_ERROR`, `ORIGIN_DOWN` and `SERVER_ERROR` count as dead.

`died` and `revived` in `summary.json` count domains that changed between live and dead since the previous day.

## Use it

```bash
# domains that are probably cloaking from the main checks
curl -s https://raw.githubusercontent.com/phishdestroy/destroylist/main/crosscheck/only_live_here.txt | head

# takedowns observed since a given day
curl -s https://raw.githubusercontent.com/phishdestroy/destroylist/main/crosscheck/takedowns.csv \
  | awk -F, '$3 >= "2026-12-01"'
```

> [!NOTE]
> These files are a measurement, not an extra blocklist. Every hostname in them is already in
> [`list.json`](../list.json) or [`community/`](../community/).
