# Saras Global technology stack — handover guide

Read this first when starting any new Saras project. It describes the brand, the two live
codebases (the saras-global.com website and the Saras-Prism app), every third-party service,
and how to reuse them. Last updated 5 December 2026.

The same file lives in both repositories:
`mohanw/saras-global-site/README.md` and `mohanw/tradefxlogs/docs/SARAS-STACK.md`.

---

## 1. Brand and companies

| Name | What it is | Notes |
|---|---|---|
| **Saras Global** | Group brand (website saras-global.com) | Tagline on site: "A Quantitative Research and Proprietary Trading Company" |
| **Saras Global Ventures LTD** | Proprietary quant research and trading company, Ras Al Khaimah, UAE | Write "LTD", not "Limited". Email info@saras-global.com |
| **Saras Fintech LLP** | Algorithmic/ML technology and services, Pune, India | Operates Saras-Prism. Email contact@sarasfintech.com |
| **Saras-Trader** | TradingView brand publishing open indicators (RADIX, Momentify, MSC, TPPQ, GJH, Saras-Q, ...) | https://in.tradingview.com/u/Saras-Trader/ |
| **Saras-Prism** (formerly TradeFXLounge) | Trading journal, MT5 sync, backtesting and AI review app | https://app.saras-global.com · tagline "See every side of your trading" |

Writing style used across sites: plain, factual English; sentence case for labels (not all
capitals); no investment advice; no promises of returns.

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
(numbers, code). Logo: the Saras crane on the website; the Saras-Prism triangle with
candlesticks for the app (`public/images/saras-prism-mark.png`, icons in `public/`).

---

## 2. Accounts and third-party services

| Service | Used for | Plan / notes |
|---|---|---|
| **GitHub** (user `mohanw`) | Both repos; GitHub Pages hosts the website; Actions runs the DB backup | Commit author `mohanw <w.mohanrao@gmail.com>` |
| **GoDaddy** | Domain saras-global.com and DNS | `@` → GitHub Pages; `app` CNAME → Vercel. Do not touch MX/TXT (Google Workspace) |
| **Google Workspace** | info@saras-global.com mailbox; SMTP for app email (app password) | |
| **Vercel** | Hosts the Saras-Prism app, region `sin1` | **Hobby (non-commercial)** — move to Pro before charging |
| **Supabase** | PostgreSQL for the app (region ap-south-1, Mumbai) | Free plan: 500 MB, no downloadable backups, pauses after inactivity (daily cron keeps it alive) |
| **Google reCAPTCHA v2** | Sign-in, sign-up, forgot password, website contact form | One key pair registered for both domains |
| **Google Gemini** (`@google/genai`) | AI Trade Doctor, AI backtest reports | `GEMINI_API_KEY`; models gemini-2.x/3.x flash |
| **TradingView** | Website widgets (ticker tape, market overview, charts); app uses the open-source **Lightweight Charts** library | App also has an *unofficial* TradingView data feed and calendar — see section 6 |
| **Dukascopy** (`dukascopy-node`) | Historical candles for the Strategy Simulator (default source) | Check their terms for commercial use |
| **Binance, Yahoo Finance** | Fallback candle sources (crypto; FX/indices) | Yahoo endpoint is unofficial |
| **MetaTrader 5** | Traders run the `SarasPrism_Sync` EA that posts trades to the app | |
| **Claude scheduled task** "Saras Today refresh" | Refreshes the website Market page twice daily (08:42 and 16:42 IST) | Edits the `today-data` JSON in index.html and pushes |

Never paste passwords, API keys or connection strings into a chat. They live only in Vercel,
GitHub Secrets, Supabase and Google.

---

## 3. Website — saras-global.com (`mohanw/saras-global-site`)

**Hosting:** GitHub Pages from `main`, custom domain via `CNAME` (`saras-global.com`),
`.nojekyll` present. Push to `main` = live in about a minute.

**Structure:** one self-contained `index.html` (~1.5 MB, includes base64 images). No build step.
- Pages are `<section class="pg" id="...">` blocks; a small hash router (`route()`) shows one at a
  time (`#home`, `#about`, `#research`, `#investing` (Approach), `#technology`, `#fintech`,
  `#culture`, `#observatory`, `#frameworks` (Saras-Trader library), `#markets` (Instrument),
  `#prism` (Saras-Prism; old `#tradefx` redirects), `#faq`, `#privacy`, `#contact`, `#risk`,
  `#today` (Market)).
- Main menu: Market, Technology, Research, Saras-Trader, Saras-Prism, Approach, Culture, Contact,
  About us, Saras Fintech. Saras-Trader has a sub-menu (`#sub`, list `ST` in the script).
- Each page gets a dark "band" header automatically; its eyebrow text comes from the `labels`
  map in the script.
- CSS tokens on `:root` (section 1), dark mode via `prefers-color-scheme` and `data-theme`.
- Building blocks: `.panel`, `.two`, `.cols`, `.three`, `.btn` / `.btn.pri`, `.eyebrow`,
  `.lead`, `.note`, `ol.flow`, `.rs` (red first letter "S").
- **Market page:** data in `<script type="application/json" id="today-data">` (schema in the
  scheduled task's prompt); rendered by the script; TradingView widgets load lazily.
- **Contact form:** posts JSON to `https://app.saras-global.com/api/contact` (the app sends the
  mail to info@ and a copy to the visitor).

**Editing tips:** the file is large; change it with exact string replacement (Python
`str.replace` with an assertion on the count), never broad regexes. Check with Playwright at
1440 px and 390 px (no horizontal overflow, no page errors) before pushing.

**To add a page:** add a `<section class="pg" id="newid">`, add the menu link in `#nav` (and
footer), add `newid:"Label"` to `labels`, and if it belongs under Saras-Trader add it to `ST` and
`#sub`.

---

## 4. App — Saras-Prism (`mohanw/tradefxlogs`)

### Stack
Next.js **16.5** (App Router; read `node_modules/next/dist/docs/` — this version differs from
older Next.js), React 19.2, TypeScript, Tailwind CSS v4 + shadcn/base-ui, framer-motion, gsap,
lucide-react, zustand (client stores), Recharts (dashboard charts), TradingView Lightweight Charts
v5 (backtesting), Prisma **6.19** + PostgreSQL (Supabase), NextAuth v4 (credentials, JWT),
nodemailer 10, bcryptjs, hyparquet (parquet candle archive), jspdf / html-to-image (exports).
An Electron wrapper exists (`electron/`) but is not maintained.

### Folders
- `src/app/(dashboard)/` — signed-in pages: dashboard, trades, journal, analysis, market,
  ai-report, ai-analyst, backtesting, community, lounges, leaderboard, tools, settings,
  subscription, share-cards, help, economic-calendar, admin.
- `src/app/` public pages: landing, login, register, forgot/reset-password, about, contact,
  support, terms, privacy, refund, etc.
- `src/app/api/` — route handlers: auth, sync (MT5 webhook), trades, accounts, checkout,
  admin, ai-*, backtesting, market, contact, cron, user, support.
- `src/lib/` — `auth.ts` (NextAuth config), `access.ts` (admin/founder rules), `prisma.ts`
  (pooler-safe client with read retries), `security.ts` (rate limits, validation, pricing),
  `subscription.ts`, `syncToken.ts`, `mailer.ts`, `recaptcha.ts`, `planAccess.ts`,
  `adminAudit.ts`, `secureSignOut.ts`, `backtesting/*`.
- `src/components/` — `landing/`, `layout/` (Sidebar, Header), `ui/` (incl. `TradeFXLoungeLogo.tsx`
  which renders the Saras-Prism logo), `backtesting/`, `admin/`, `auth/`.
- `prisma/schema.prisma` — models: User, UserSettings, TradingAccount, Trade, JournalEntry,
  Screenshot, BacktestSession, BacktestTrade, CommunityPost, Comment, LeaderboardEntry, Account,
  Session, VerificationToken, WebhookState, Payment, SupportTicket, UserDeviceSession,
  SharedBacktestSession, SharedBacktestMember, TraderPovShare, AdminAuditLog, PasswordResetToken.
- `public/downloads/` — `SarasPrism_Sync.mq5/.ex5` (current EA, v4.50) and the old
  `TradeFXLounge_Sync` files kept for existing installs.
- `docs/SETUP.md` — install, deploy, MT5, email, admin and backup steps.

### How the main parts work
- **Sign-in:** NextAuth credentials, JWT session cookie (httpOnly, Secure, 30 days). Role and
  plan are re-read from the database at least every 30 s and never trusted from the browser.
  Roles: USER, PRO, ELITE, ADMIN. Admins = role ADMIN or an email in `ADMIN_EMAILS`.
  reCAPTCHA, failed-login lockout (10 in 15 min), password reset by email, disabled accounts.
- **MT5 sync:** the EA posts JSON to `/api/sync/webhook` with header `X-TFL-Token` (per-user
  token from Settings). Synced data is stored per user as JSON in `WebhookState` (`user_<email>`);
  the dashboard polls every 10 s with open trades.
- **Payments:** manual UPI / crypto (details from `NEXT_PUBLIC_*` env). Users submit a UTR;
  admins approve in `/admin`. Plans: Pro 30 days, Annual 365 days, Elite lifetime, counted from
  `approvedAt`. Daily cron `/api/cron/check-subscriptions` expires plans.
- **Admin (`/admin`):** user list, Disable/Enable, plan grants, payment approval, device
  sign-out, activity log.
- **AI:** Gemini calls on the server; only Pro, Annual, Elite and admins.
- **Strategy Simulator:** candles from the stored parquet archive first, then the user's chosen
  source (Dukascopy default, or TradingView); `TRADINGVIEW_FEED_ENABLED=false` disables TradingView.
- **Theme:** dark only. Saras palette is applied by remapping Tailwind's blue/sky/indigo/cyan to
  teal and slate/gray to Saras navy-grey in `src/app/globals.css`; hard-coded hex values were
  mapped to the palette. Fonts load via `next/font` in `src/app/layout.tsx`.
- **Security:** CSP and security headers in `next.config.ts`, rate limits in `security.ts`,
  bcrypt cost 12, browser storage cleared on sign-out.

### Environment variables (Vercel)
`DATABASE_URL` (Supabase pooler, port 6543), `DIRECT_URL` (port 5432), `NEXTAUTH_URL`,
`NEXTAUTH_SECRET`, `NEXT_PUBLIC_SITE_URL`, `CRON_SECRET`, `ADMIN_EMAILS`, `FOUNDER_EMAILS`,
`GEMINI_API_KEY`, `SMTP_USER`, `SMTP_PASS`, `RECAPTCHA_SITE_KEY`, `RECAPTCHA_SECRET_KEY`,
`NEXT_PUBLIC_UPI_ID`, `NEXT_PUBLIC_CRYPTO_TRC20_ADDRESS`, `NEXT_PUBLIC_CRYPTO_EVM_ADDRESS`,
`NEXT_PUBLIC_PAYMENT_MERCHANT_NAME`, `NEXT_PUBLIC_SUPPORT_EMAIL`, optional
`BACKTEST_DATA_SOURCE`, `TRADINGVIEW_FEED_ENABLED`, `CONTACT_*`. Full list with comments:
`.env.example`.

### Deploy
Push to `main` → Vercel builds with `prisma generate && prisma db push --skip-generate && next build`
(schema changes must be additive or they fail the build). Weekly DB backup:
`.github/workflows/db-backup.yml` (needs the `SUPABASE_DB_URL` GitHub secret).

---

## 5. Starting a new project on this stack

1. **New repository, not a branch of the live app.** Create `mohanw/<new-project>` and copy the
   Saras-Prism code into it (or use GitHub "Use this template" after marking tradefxlogs as a
   template). Keep the live app's repo for Saras-Prism only.
2. **Keep:** Next.js/Tailwind/Prisma/NextAuth setup, `src/lib/{auth,access,prisma,security,mailer,recaptcha,secureSignOut,adminAudit}.ts`,
   the admin page pattern, `globals.css` theme block, layout fonts, logo component pattern.
3. **Strip:** trading-specific pages, models and APIs you do not need; old root scripts
   (`fix_*.js`, `rewrite*.js`, `scripts_*.js`, `test*.js`, `AI_BRAIN.md`).
4. **New services:** its own Supabase project and Vercel project; a new subdomain CNAME at
   GoDaddy (e.g. `newapp.saras-global.com`) → Vercel. Reuse Google Workspace SMTP and the
   reCAPTCHA key (add the new domain in the reCAPTCHA console).
5. **Website:** add a menu tab and a `#newid` page on saras-global.com as in section 3.
6. **Testing without the live database:** run a local PostgreSQL, generate SQL with
   `prisma migrate diff --from-empty --to-schema-datamodel`, use the Prisma `driverAdapters` +
   `@prisma/adapter-pg` client in a throwaway copy, and `next dev --webpack`. Google Fonts are not
   reachable in the sandbox: stub `next/font` in a copy of `layout.tsx` for local builds only.

---

## 6. Known open items (Saras-Prism)

1. Move to Vercel Pro before charging customers (Hobby is non-commercial).
2. Add the `SUPABASE_DB_URL` GitHub secret so weekly backups run.
3. Synced journals are one JSON blob per user rewritten on every sync — move to per-trade rows
   before ~20 active traders.
4. The TradingView candle feed and economic calendar use unofficial endpoints (may break or
   breach TradingView's terms); Dukascopy is the default candle source.
5. Promo code `TWM` from the original developer still gives discounts.
6. Rate limits and lockout are per server instance (in memory).
7. Light mode not built (app is dark-only by choice).

## 7. Other documents

- `docs/SETUP.md` (this repo): setup, MT5, email, admin, backups.
- Word guide "TradeFXLounge Setup and Operations Guide" (sent in chat, 3 Dec 2026).
- Claude Docs: "TradeFXLounge robustness review" and the earlier code review; design canvas
  "Saras-Prism theme preview" (all in the owner's claude.ai account).
