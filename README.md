# Nova

**🌐 Live: [nova-finance-lake.vercel.app](https://nova-finance-lake.vercel.app)** · also at [nova-finance-flashper2012-9387.vercel.app](https://nova-finance-flashper2012-9387.vercel.app)

A fast, privacy-first personal finance manager that runs entirely in your browser — no build step. Open one HTML file, create your local account and start tracking your money, optionally backed by a bundled FastAPI server for REST access and server-side saves.

> **Deployment**: Vercel runs [`build.mjs`](build.mjs) on every deploy — it pulls the latest `index.html` from this repository's branch (raw.githubusercontent → jsDelivr fallback, payload-guarded) and **vendors React, Tailwind, Chart.js and the Google fonts into the build output**. The live site therefore loads entirely from Vercel's CDN: no GitHub, unpkg or Google reachability is needed in a visitor's browser, and there is no client-side `document.write` launcher layer. If the build cannot fetch the app, the build fails and Vercel keeps the previous deployment serving. Push to this branch, then trigger a Vercel redeploy to go live.

## Features

- **Login & accounts** — a creative, animated sign-in / sign-up screen (starfield, aurora glass card, password strength meter, account switcher chips). Accounts are **local-first**: usernames and salted SHA-256 password hashes live only in your browser, every account gets an **isolated data namespace** (`savewise.v2::<accountId>`), first sign-in migrates any pre-account data, and **Settings → Account** shows who you're signed in as with one-click logout. Add as many accounts on a device as you like — or tap **🚀 Try the demo account** on the login screen for one-tap access (the demo account is a normal, empty account — no sample data ships anywhere automatically).

- **Clean accounts — no demo savings, ever** — every account (demo included) starts with **zero fake data**. Accounts auto-seeded by older builds are detected by their *backdated* transactions (dated before the account existed) and **auto-wiped once on load** — settings survive, a confirmation toast appears ("Old sample data removed — your account is fresh now 🧹"), and the first-run tour is re-armed. Settings → **Load sample data** still adds the 6-month sample on demand; **Clear all data** wipes everything.
- **Tutorials** — three short, research-grounded coach-mark tours (**Getting started**, **Grow your money**, **Stay on track**, ≤4 steps each) with a spotlight overlay, benefit-first copy, "n of m" progress and an always-visible **Skip** button (ESC also exits). **Only brand-new accounts get the auto-playing first-run tour** (a per-account flag written at sign-up — logging in to an existing/old account never triggers it; accounts reset by the legacy cleanup get it re-armed); every tour is replayable any time from the **header 🎓 menu** or **Settings → Tutorials**.
- **Achievements** — eight private milestone badges that celebrate *firsts* (first transaction, budgets set, goals created, ₹25k saved, 7-day savings streak, a month earning more than you spent, subscriptions tracked, ₹1L logged). Unlocks fire a toast and fill a badge shelf on the dashboard — no leaderboards, progress over comparison.
- **Weekly Money Recap** — a dashboard card that leads with the win: this week's spend vs. the previous 7 days ("Nice — you spent 12% less than last week 🎉"), plus earned, saved and top-category stats. Empty accounts get a teaching empty-state instead of a blank card.
- **Real-world photography icons** — the 16 category symbols, the four login feature chips (FIRE / Runway / Money calendar / Safe-to-spend) and the Nova mark are **generated photographic images** (base64-embedded, ~160px JPEGs — no CDN, no emoji glyphs) with emoji kept as a fallback and in native `<select>` options.
- **Dashboard** — a **net-worth hero row** (net worth with 6-month trend, a **FIRE Forecast** using the 4% rule at 7% assumed returns, and **Runway**: how many months you could live without income), plus balance/income/expense/savings summary cards, 6-month income vs. expense chart, 30-day savings trend, financial health score, smart insights and recent activity.
- **Transactions** — full list with search (description, note, category, payment method **and amount**), category filter, sorting, pagination, inline edit/delete.
- **Daily Savings** — record daily savings, heatmap calendar, streak tracking, weekly/monthly stats, and "use savings" to move money back into expenses.
- **Budgets** — monthly per-category limits with live progress bars and over-budget warnings.
- **Savings Goals** — targets with deadlines, progress visualization and one-click "add money".
- **Reports** — expense breakdown by category (donut), monthly and daily spending charts, per-category statistics, period selector (week → year) with previous-period comparison.
- **Subscriptions** — recurring-bills tracker with monthly/per-year committed totals, per-bill due dates and "due soon" badges; **Mark paid** logs the expense and rolls the next due date forward; bills due within 3 days also surface in the header alerts.
- **1% Club corner (dashboard)** — the savings-habit trio:
  - **1% Challenge** — daily target of 1% of your trailing-30-day income, one-tap quick-save, progress ring and a target streak that won't break while today is still in progress.
  - **Spare Change** — round every expense up to the next ₹10/₹50/₹100 (Settings → Savings Rules), watch the monthly pot grow, and collect it into savings in one tap.
  - **No-Spend Days** — current/best/this-month streaks computed from your real transactions.
- **Smarter money math** — month-end spend forecast (linear regression on your monthly pace, checked against budgets) and z-score anomaly detection that flags expenses far outside each category's trailing baseline — surfaced as a dashboard insight and a ⚠️ badge on the transaction.
- **Loans & EMIs** — amortization-aware debt tracker (home, car, personal, credit): summary cards for total outstanding, monthly EMIs and a **debt-free ETA** (months + interest still to pay), per-loan payoff stats, and one-tap **Pay EMI** that logs the expense, reduces principal and rolls the due date forward. A dashboard **Money Calendar** lines up the next 30 days of bills, EMIs and expected salary (auto-detected from your recurring income), EMIs due within 3 days raise a header alert, and the add-transaction form warns when the amount looks like a duplicate.
- **Built from real-world money research** (what people actually struggle with):
  - **Net Worth** card — cash balance less outstanding debt, with a cash/debt breakdown (Mint/Monarch style).
  - **Safe to Spend** — remaining budget ÷ days left in the month, the number Rocket Money and YNAB users check daily, with a **"Try a purchase"** box that instantly shows what a purchase does to your daily allowance.
  - **Spending vs last month** — calendar-month delta with the top 3 category movers and ▲/▼ trend arrows (Mint-style).
  - **Budget rollover** — last month's unused limit carries forward with a "+X carried over" chip (Goodbudget/YNAB envelopes).
  - **Payoff Planner** — simulations of the **avalanche** (highest rate first) vs **snowball** (smallest balance first) debt strategies with an extra-payment dial; only ~13% of people know these methods.
  - **Emergency Fund gauge** — months of expenses your savings cushion covers, with a 3-month target (half of adults have no emergency fund).
  - **50/30/20 Rule analyzer** — needs/wants/savings split of this month's income against the 50/30/20 targets, with a verdict badge (only ~12% of people know the rule).
  - **Subscription Audit** — costliest recurring bills ranked by annual cost with a "cut these → ₹X/yr back" figure, plus a bills-to-income ratio badge (Rocket Money-style hunting ground for forgotten subscriptions).
  - **Net-worth trend** — every net-worth card shows the ▲/▼ change since six months ago.
  - **Spending Pulse** — this week's discretionary ("wants") spend vs your usual week with hot/steady/cool verdicts; impulse buying is the #1 habit people want to break.
  - **Goal pacing** — every savings goal projects its finish date at your current savings pace and flags **On pace** / **At risk** against the deadline.
  - **Ask AI knows the new numbers** — the offline assistant answers net worth, safe-to-spend, emergency-fund coverage, 50/30/20, subscription audit and debt-payoff questions in plain language (for the 53% who feel "financially frozen" and don't know where to start).
- **Settings** — light/dark/system theme, currency (INR / USD / EUR), JSON backup & restore, CSV export **and CSV import** (header-mapped, validated, duplicate-safe), demo-data reset, plus a **Server Backup** card for the FastAPI backend.
- **Alerts** — the header bell shows real notifications: budgets nearing or exceeding their limit, goals approaching or missing their deadline, subscriptions coming due, and loan EMIs approaching.
- **Keyboard shortcuts** — press `n` anywhere (outside of form fields) to open the Add Transaction modal; `Ctrl/Cmd+K` opens the **command palette** (navigate, quick actions, transaction search with jump-to-results); `Esc` closes either.
- **Undo** — deleting a transaction, budget, goal, saving, subscription or loan shows an undo toast; one click brings it back.
- **AI Assistant (Ask AI)** — a floating chat drawer that analyzes your spending and answers money questions:
  - **Offline quick-stats mode** (no key needed): spending/income/balance/savings answers, budget status, goal progress, top categories.
  - **AI mode**: bring your own API key (OpenAI-compatible or Google Gemini) in **Settings → AI Assistant** and the assistant gains full conversation — including **tool calling to record transactions, daily savings, and budgets** from chat, with every action validated and confirmed.
  - Your key is stored only in your browser (`flashfm.ai.config`, kept out of JSON backups) and requests go directly to the provider.

## Running it

Everything is contained in a single file:

```bash
# Option 1 — just open it
open index.html        # macOS
xdg-open index.html    # Linux

# Option 2 — serve it (recommended, works with any static host)
python3 -m http.server 8080
# then visit http://localhost:8080

# Option 3 — run the bundled FastAPI server (app + REST API + server backup)
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn server:app --host 0.0.0.0 --port 8080
# then visit http://localhost:8080
```

An internet connection is needed on first load for the CDN assets (React, Tailwind, Chart.js, fonts).

### FastAPI backend

`server.py` serves the app and exposes a small REST API (interactive docs at `/docs`):

| Endpoint | Description |
| --- | --- |
| `GET /api/health` | liveness, version, whether a backup exists |
| `GET /api/state` | fetch the saved state backup (404 if none) |
| `PUT /api/state` | save/replace the state backup (validated JSON) |
| `DELETE /api/state` | delete the state backup |
| `GET /api/stats` | income/expense/balance totals computed from the backup |
| `GET /api/transactions` | transactions from the backup |

The backup lives in a local SQLite file (`flashfm_state.db`, git-ignored) and is surfaced in **Settings → Server Backup**, which detects the server automatically and offers save / load-with-confirmation / delete.

## Data & privacy

- All data lives in your browser's `localStorage` (key `savewise.v2`) — nothing leaves your machine unless you enable the optional local FastAPI backup.
- First run seeds ~6 months of demo data so every chart is populated immediately; clear it any time from **Settings → Clear all data**.
- Use **Export JSON** for a full backup, **Import JSON** to restore it on another device, or **Import CSV** (Date/Type/Category/Description/Amount columns) to append transactions from a spreadsheet.

## Tech stack

- [React 18](https://reactjs.org) (UMD, `React.createElement` — no JSX compiler or bundler required)
- [Tailwind CSS](https://tailwindcss.com) (Play CDN, class-based dark mode)
- [Chart.js 4](https://www.chartjs.org)
- [FastAPI](https://fastapi.tiangolo.com) + SQLite (`server.py`, optional backend)
- Vanilla hash-based routing (`#/dashboard`, `#/transactions`, …)

## Project structure

The single HTML file is organized into isolated IIFE modules exposed on `window.SW`:

| Module | Responsibility |
| --- | --- |
| `utils` | currency/date formatting, safe math, validation, round-ups, streaks, forecast, anomaly detection |
| `data` | category definitions, demo-data generator |
| `storage` | async storage abstraction (`localStorage` ↔ `window.storage`) |
| `hooks` | `useFinancials`, `useThemeControl`, `useHashRoute` |
| `ui` | icons, cards, modals, toasts, error boundary, chart hook |
| `assistant` | AI chat dock, OpenAI/Gemini adapters, tool calling, offline quick-stats |
| `pages` | dashboard, transactions, budgets, goals, savings, reports, subscriptions, settings |
| `app` | sidebar, header (alerts), command palette, app shell, root |
| `server.py` | FastAPI: serves the app, REST API, SQLite state backup |

Theming is handled by a single theme-aware stylesheet: Tailwind `text-*` / `dark:text-*` utilities color ordinary text, while CSS custom properties (`--ff-field-*`) keep native form controls readable in both light and dark modes.
