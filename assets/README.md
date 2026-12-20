<div align="center">

<img src="banner.svg" alt="Assets" width="900"/>

# Assets

**Shared graphics for the repository documentation**


<p align="center">
<img src="https://img.shields.io/badge/format-SVG-c52237?style=for-the-badge" alt="format"/>
<img src="https://img.shields.io/badge/scope-docs_only-252532?style=for-the-badge" alt="scope"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="https://phishdestroy.io"><img src="https://img.shields.io/badge/website-252532?style=flat-square" alt="Website"/></a>
</p>

</div>

---

## Overview

Small self-contained SVGs used by the [main README](../README.md) and the folder READMEs. None of them is data,
and no workflow reads them. Everything uses the same palette: PhishDestroy red `#c52237` on dark slate.

## Contents

| Path | Preview | Description |
|:-----|:-------:|:------------|
| [`actions/`](actions/) | <img src="actions/quick-start.svg" height="24" alt="button"/> | Link buttons for the main README |
| [`readme-divider.svg`](readme-divider.svg) | <img src="readme-divider.svg" width="160" alt="divider"/> | Animated section divider: a signal dot travels along the red line |
| [`severity-critical.svg`](severity-critical.svg) | <img src="severity-critical.svg" alt="critical"/> | Severity marker: critical |
| [`severity-high.svg`](severity-high.svg) | <img src="severity-high.svg" alt="high"/> | Severity marker: high |
| [`severity-medium.svg`](severity-medium.svg) | <img src="severity-medium.svg" alt="medium"/> | Severity marker: medium |
| [`severity-low.svg`](severity-low.svg) | <img src="severity-low.svg" alt="low"/> | Severity marker: low |

Folder banners (`banner.svg` next to each README) share one animated template: grid, scanline, pulsing markers,
drawing arcs and a blinking cursor. Copy any existing `banner.svg` and change the title and subtitle to add a new
one.

## Use it

```html
<img src="assets/readme-divider.svg" width="100%" alt=""/>
```

Reference the files by relative path, so forks and mirrors keep working. GitHub serves SVGs from the repository
as images, and CSS and SMIL animations inside them play. Scripts and external resources do not load.
