<div align="center">

<img src="banner.svg" alt="Action Buttons" width="900"/>

# Action Buttons

**Link buttons used in the main README**


<p align="center">
<img src="https://img.shields.io/badge/buttons-23-c52237?style=for-the-badge" alt="buttons"/>
<img src="https://img.shields.io/badge/sizes-128_%7C_156_px-252532?style=for-the-badge" alt="sizes"/>
</p>


<p align="center">
<a href="https://github.com/phishdestroy/destroylist"><img src="https://img.shields.io/badge/destroylist-source-c52237?style=flat-square&logo=github" alt="Destroylist"/></a>
<a href="../"><img src="https://img.shields.io/badge/assets-252532?style=flat-square" alt="Assets"/></a>
</p>

</div>

---

## Overview

Plain SVG buttons, 36 px high, with a light label. They render the same everywhere, with no webfonts and no external
requests. They come in two widths: **128 px** for short labels and **156 px** for long ones.

- **Primary**, red `#a91e31`: the one main action of a row (`quick-start`, `live-api`, `primary-json`,
  `appeals-form`, `star-destroylist`).
- **Secondary**, dark `#202430`: everything else.

## Gallery

**Navigation and services, 128 px**

<p>
<img src="quick-start.svg" alt="Quick Start"/>
<img src="data-feeds.svg" alt="Data Feeds"/>
<img src="api.svg" alt="API"/>
<img src="live-api.svg" alt="Live API"/>
<img src="stats.svg" alt="Stats"/>
<img src="appeals.svg" alt="Appeals"/>
<img src="website.svg" alt="Website"/>
<img src="ban-service.svg" alt="Ban Service"/>
</p>

**Community and contact, 128 px**

<p>
<img src="bot.svg" alt="Bot"/>
<img src="telegram.svg" alt="Telegram"/>
<img src="twitter.svg" alt="Twitter"/>
<img src="mastodon.svg" alt="Mastodon"/>
<img src="medium.svg" alt="Medium"/>
<img src="contact.svg" alt="Contact"/>
</p>

**Feeds and contribution, 156 px**

<p>
<img src="primary-json.svg" alt="Primary JSON"/>
<img src="primary-txt.svg" alt="Primary TXT"/>
<img src="community-json.svg" alt="Community JSON"/>
<img src="community-txt.svg" alt="Community TXT"/>
</p>
<p>
<img src="appeals-form.svg" alt="Appeals Form"/>
<img src="github-issue.svg" alt="GitHub Issue"/>
<img src="open-issue.svg" alt="Open Issue"/>
<img src="submit-pr.svg" alt="Submit PR"/>
<img src="star-destroylist.svg" alt="Star Destroylist"/>
</p>

## Use it

Always set `width` and `height`, so the README layout does not jump while images load:

```html
<a href="https://api.destroy.tools"><img src="assets/actions/api.svg" alt="API" width="128" height="36"/></a>
```

## Add a button

1. Copy a button of the right width and role: `api.svg` / `quick-start.svg` for 128 px, `primary-txt.svg` /
   `primary-json.svg` for 156 px.
2. Change the `aria-label` and the label text, and keep the text centred at `x` = half the width.
3. Name the file after the action in kebab-case.
