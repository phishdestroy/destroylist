<div align="center">

<img src="banner.svg" alt="Source Logos" width="900"/>

# Source Logos

**Logos of the upstream projects credited on the community site**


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

One image per credited source project. [`build.py`](../../build.py) inlines them into the community page as data
URIs, so visitors make no requests to third-party image hosts.

- The `.img` extension is deliberate. The real type (`image/png`, `image/jpeg` …) is recorded in
  [`logo-manifest.json`](../logo-manifest.json) together with the original URL and the size in bytes.
- Attribution for every image is in [`IMAGE-CREDITS.json`](../IMAGE-CREDITS.json).
- The build reads only the paths listed in the manifest. Other files in this folder, this README and the banner
  included, are ignored.

> [!NOTE]
> Logos remain the property of their owners and are used only to credit their projects.

## Add a logo

1. Save the image here as `<project-slug>.img`.
2. Add its entry (`path`, `type`, `source`, `bytes`) to `logo-manifest.json` and its credit to `IMAGE-CREDITS.json`.
3. Rebuild with `python scripts/_source/build.py`.
