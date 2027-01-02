# saras-global.com

Website of Saras Global (Saras Global Ventures LTD and Saras Fintech).

### Visual identity (shared by website and app)

| Token | Light (website default) | Dark (app, website dark mode) | Use |
|---|---|---|---|
| Background | `#f5f6f8` | `#0d1722` | page |
| Panel | `#ffffff` | `#132131` | cards |
| Soft | `#eaeef2` | `#1a2a3c` | chips, hover |
| Line | `#dde1e7` | `#243447` | borders |
| Ink | `#0f1b2a` | `#e9eef4` | text |
| Mute | `#566274` | `#9baabb` | secondary text |
| Red (brand) | `#d7261e` | `#ee4b42` | logo, brand marks only |
| Sage / teal (accent) | `#2b7a74` | `#6fc3ba` | buttons, links, highlights |
| Navy | `#0a1522`, `#12243a` | | website hero bands |

Rules: teal is the action colour; red is for the brand mark only (in a trading UI red means
loss). Profit green / loss red stay conventional in the app (`#5cc98b` / `#f07167` on dark).

Fonts (Google Fonts): **Newsreader** (headings), **IBM Plex Sans** (body), **IBM Plex Mono**
(numbers, code). Type rule, the same on the website and in the app: page and section titles
(h1, h2) in Newsreader weight 500 (600 for the small page titles inside the products); card
titles on public pages in Newsreader 500; text, labels and buttons in IBM Plex Sans; prices,
numbers and small eyebrow labels in IBM Plex Mono. In the app this is enforced in
`src/app/globals.css`, so page code should not set another font on headings.

Logos: the Saras crane on the website and for the Saras Trader Suite on the app's public
pages (`public/images/saras-crane.webp`, `SuiteLogo`); inside the app each product shows its
own mark (MagixPrism triangle `public/images/saras-prism-mark.png`, Magix hat
`public/images/saras-magix-mark.png`). Suite brand line: "Learn. Practise. Perform."

## Website — saras-global.com (`mohanw/saras-global-site`)

**Hosting:** GitHub Pages from `main`, custom domain via `CNAME` (`saras-global.com`),
`.nojekyll` present. Push to `main` = live in about a minute.

**Structure:** one `index.html` (page, styles and script) plus the pictures in `images/`. No build step.
- Pages are `<section class="pg" id="...">` blocks; a small hash router (`route()`) shows one at a
  time (`#home`, `#about`, `#research` (team photo hero, same `.co-hero` figure), `#investing` (Approach), `#technology`, `#fintech`,
  `#culture` (team photo hero, `.co-hero`), `#collaborations` (Better together: hero photo and the four-step Ideas → Presentation →
  Cooperation → Shared success flow, `.co-*` styles), `#observatory`, `#rank` (Asset Ranking description and sign-in button, under Saras-Trader), `#evaluation` (Trading Evaluation Test, under Saras-Trader), `#frameworks` (Saras-Trader library), `#markets` (Instrument),
  `#suite` (Saras Trader Suite overview, free trial and price line), `#simulator` (MagixSimulator), `#trader` (MagixTrader),
  `#prism` (MagixPrism, formerly Saras-Prism; old `#tradefx` redirects), `#portfolio` (MagixPortfolio, the fourth product since 13 Dec 2026), `#faq`, `#privacy`, `#contact`, `#risk`,
  `#today` (Market; world map hero with the caption below it, `.co-hero.co-map`)).
- Main menu: Market, Technology, Research, Saras-Trader, Trader Suite, Publications, Approach, Culture, Collaborations, Contact,
  About us, Saras Fintech. Saras-Trader has a sub-menu (`#sub`, list `ST` in the script); Trader Suite
  has one too (`#sub2`, list `SU`: suite, simulator, trader, prism, portfolio).
- **Prices (Mohan, 2 Jan 2027: one package with all four products; rupees at ₹94 per dollar):** the site shows one line only, "Free for 14 days, then from $22 a month (₹2,049 in India)", in the
  `.tryit` panel on `#suite` and each product page. Plan cards and all other prices are in the app, for signed-in members.
  Buttons that lead to the app are teal.
- Each page gets a dark "band" header automatically; its eyebrow text comes from the `labels`
  map in the script. The band runs the full width and its text starts on the same left line as the home page (`.phero`, 1 Jan 2027).
- **Pictures:** separate files in `images/`, never base64 inside the page (26 Dec 2026). Below the first screen use `loading="lazy"`
  (written before `src`) with `width` and `height`; big ones also get a 900 px wide copy (`<name>-900.webp`) in `srcset`. Indicator screenshots
  are in `images/indicators/` and listed in `IMG` in the script as `[name, width, height]`.
- CSS tokens on `:root` (section 1), dark mode via `prefers-color-scheme` and `data-theme`.
- Building blocks: `.panel`, `.two`, `.cols`, `.three`, `.btn` / `.btn.pri`, `.eyebrow`,
  `.lead`, `.note`, `ol.flow`, `.rs` (red first letter "S").
- **Market page:** data in `<script type="application/json" id="today-data">` (schema in the
  scheduled task's prompt); rendered by the script; TradingView widgets load lazily.
  Any `<` inside the block must be written as `\u003c` (so a headline can't end the block early);
  the "Market data check" workflow (`.github/workflows/today-data.yml`, `.github/scripts/today_data.py`)
  checks pull requests and escapes it automatically on every push to `main`.
- **Analytics:** Google Analytics 4 (`G-XQ0J9GGQZE`) with Consent Mode; default denied, banner `#sgck` stores the choice in `localStorage` `sg_consent`; `route()` sends one `page_view` per section as `/<id>` (`sgPV`). Keep "Page changes based on browser history events" off in the GA stream's enhanced measurement.
- **Visit counter:** footer `#vc`; POSTs once per session (`sessionStorage` `sg_v`) to `https://app.saras-trader.com/api/visits`, otherwise GETs; hidden if the call fails.
- **Trading Evaluation Test (`#evaluation`):** 64 questions in four parts (about you, knowledge, temperament,
  scenarios), scored in the browser by the test script (search `Trading Evaluation Test (#evaluation)`) for an instant
  on-screen report. With the person's consent the raw answers are posted to `https://app.saras-trader.com/api/evaluation`
  (`EV_API`), which scores them again on the server (`src/lib/evaluation/scoring.ts` in `mohanw/saras-magix`), stores an
  `EvaluationResult` row and emails the report if an email was given. Keep both scoring copies in step; the rules live in
  the "Trading Evaluation Test – 64Q question bank" sheet.
- **Asset Ranking (`#rank`):** since 15 Dec 2026 a login-only supporting tool of the Saras Trader Suite at
  `https://app.saras-trader.com/asset-ranking` (Stock Rank, Consolidation, Smart Trigger, Zone Reclaim; India 200, US 200, AI 100, World Indices 50, Global 200, Commodities,
  Crypto 50). This site shows a short description with "Sign in to view"; old `#consolidation` and `#trigger` links open
  `#rank`. The section is copied from `scripts/asset-ranking-teaser.html` in `mohanw/saras-trader` by its
  `scripts/build_rank_page.py --site saras-global` (edit it there, not here). Nothing is loaded from saras-trader.com any more.
- **Contact form:** posts to the Saras-Prism app's contact endpoint, which emails the team and
  sends the visitor a short confirmation (not the message text).

**Publications (`#publications`, 31 Dec 2026):** articles, research papers and videos. The list and the articles are kept in `mohanw/saras-trader`
(`publications/list.json`, see its README) and loaded from `https://saras-trader.com`; nothing is added here. The section is copied from that repository's
`scripts/publications-section.html` with `scripts/build_publications_page.py --site saras-global` (edit it there, not here).

**Security tags:** the `<head>` starts with a Content-Security-Policy meta tag, a referrer policy and a
small script that hides the page when another site puts it in a frame (GitHub Pages can't send headers).
A new outside script, font, frame or API host must be added to that policy, or the browser blocks it.

**Editing tips:** the file is large; change it with exact string replacement (Python
`str.replace` with an assertion on the count), never broad regexes. Check with Playwright at
1440 px and 390 px (no horizontal overflow, no page errors) before pushing.

**To add a page:** add a `<section class="pg" id="newid">`, add the menu link in `#nav` (and
footer), add `newid:"Label"` to `labels`, and if it belongs under Saras-Trader add it to `ST` and
`#sub`.

---


The full technology handover guide (app, services, environment) is kept privately in the
Saras-Prism repository at `docs/SARAS-STACK.md`.
