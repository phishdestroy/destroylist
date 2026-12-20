<div align="center">

<img src="banner.svg" alt="Tool Icons" width="900"/>

# Tool Icons

**Icons for the community tools directory on the site**


<p align="center">
<img src="https://img.shields.io/badge/use-attribution_only-c52237?style=for-the-badge" alt="use"/>
<img src="https://img.shields.io/badge/embedded-no_3rd--party_requests-252532?style=for-the-badge" alt="embedded"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="https://phishdestroy.github.io/destroylist/scripts/"><img src="https://img.shields.io/badge/community_site-252532?style=flat-square" alt="Site"/></a>
</p>

</div>

---

## Overview

One icon for each free check and reporting tool in the community directory (urlscan, Netcraft, Google Safe
Browsing, PolySwarm and others). [`community_tools.py`](../../community_tools.py) inlines them into the page, so
visitors make no requests to third-party image hosts.

- The `.img` extension is deliberate. The real type, the original URL and the size are recorded in
  [`tool-logo-manifest.json`](../tool-logo-manifest.json).
- Attribution is in [`TOOL-IMAGE-CREDITS.json`](../TOOL-IMAGE-CREDITS.json).
- Only the paths listed in the manifest are read. This README and the banner are ignored.

> [!NOTE]
> Icons remain the property of their owners and are used only to identify their tools.

## Add an icon

1. Save the icon here as `<tool-id>.img`, where `<tool-id>` is the tool's `id` in the directory.
2. Add its manifest entry and its credit.
3. Rebuild with `python scripts/_source/build.py`.
