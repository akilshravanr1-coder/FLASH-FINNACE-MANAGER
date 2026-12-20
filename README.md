# FLASH FINANCE MANAGER

A fast, privacy-first personal finance manager that runs entirely in your browser — no server, no account, no build step. Open one HTML file and start tracking your money.

## Features

- **Dashboard** — balance, income, expense and savings summary cards, 6-month income vs. expense chart, 30-day savings trend, financial health score, smart insights and recent activity.
- **Transactions** — full list with search (description, note, category, payment method **and amount**), category filter, sorting, pagination, inline edit/delete.
- **Daily Savings** — record daily savings, heatmap calendar, streak tracking, weekly/monthly stats, and "use savings" to move money back into expenses.
- **Budgets** — monthly per-category limits with live progress bars and over-budget warnings.
- **Savings Goals** — targets with deadlines, progress visualization and one-click "add money".
- **Reports** — expense breakdown by category (donut), monthly and daily spending charts, per-category statistics, period selector (week → year) with previous-period comparison.
- **Settings** — light/dark/system theme, currency (INR / USD / EUR), JSON backup & restore, CSV export, demo-data reset.
- **Alerts** — the header bell shows real notifications: budgets nearing or exceeding their limit, and goals approaching or missing their deadline.
- **Keyboard shortcut** — press `n` anywhere (outside of form fields) to open the Add Transaction modal; `Esc` closes it.
- **AI Assistant (Ask AI)** — a floating chat drawer that analyzes your spending and answers money questions:
  - **Offline quick-stats mode** (no key needed): spending/income/balance/savings answers, budget status, goal progress, top categories.
  - **AI mode**: bring your own API key (OpenAI-compatible or Google Gemini) in **Settings → AI Assistant** and the assistant gains full conversation — including **tool calling to record transactions, daily savings, and budgets** from chat, with every action validated and confirmed.
  - Your key is stored only in your browser (`flashfm.ai.config`, kept out of JSON backups) and requests go directly to the provider.

## Running it

Everything is contained in a single file:

```bash
# Option 1 — just open it
open FLASH_FINNACE_MANAGER_TEXT_THEME_FIXED.html   # macOS
xdg-open FLASH_FINNACE_MANAGER_TEXT_THEME_FIXED.html  # Linux

# Option 2 — serve it (recommended, works with any static host)
python3 -m http.server 8080
# then visit http://localhost:8080
```

An internet connection is needed on first load for the CDN assets (React, Tailwind, Chart.js, fonts).

## Data & privacy

- All data lives in your browser's `localStorage` (key `savewise.v2`) — nothing is ever sent anywhere.
- First run seeds ~6 months of demo data so every chart is populated immediately; clear it any time from **Settings → Clear all data**.
- Use **Export JSON** for a full backup and **Import JSON** to restore it on another device.

## Tech stack

- [React 18](https://reactjs.org) (UMD, `React.createElement` — no JSX compiler or bundler required)
- [Tailwind CSS](https://tailwindcss.com) (Play CDN, class-based dark mode)
- [Chart.js 4](https://www.chartjs.org)
- Vanilla hash-based routing (`#/dashboard`, `#/transactions`, …)

## Project structure

The single HTML file is organized into isolated IIFE modules exposed on `window.SW`:

| Module | Responsibility |
| --- | --- |
| `utils` | currency/date formatting, safe math, validation |
| `data` | category definitions, demo-data generator |
| `storage` | async storage abstraction (`localStorage` ↔ `window.storage`) |
| `hooks` | `useFinancials`, `useThemeControl`, `useHashRoute` |
| `ui` | icons, cards, modals, toasts, error boundary, chart hook |
| `assistant` | AI chat dock, OpenAI/Gemini adapters, tool calling, offline quick-stats |
| `pages` | dashboard, transactions, budgets, goals, savings, reports, settings |
| `app` | sidebar, header (alerts), app shell, root |

Theming is handled by a single theme-aware stylesheet: Tailwind `text-*` / `dark:text-*` utilities color ordinary text, while CSS custom properties (`--ff-field-*`) keep native form controls readable in both light and dark modes.
