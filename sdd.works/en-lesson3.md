[vc_row][vc_column][vc_column_text css="" el_id="page-top"]

Back to Home
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]

Explore Your SDD Tools



[/vc_column_text][vc_column_text css=""]

Step 1 - Form groups by class project

Agree with your teammates on which product to build
The ideas below are for reference only
Form groups by product; 3–4 people per group works best
[/vc_column_text][vc_tta_tabs title_tag="h4" active_section="1" el_id="tools-prep" el_class="sdd-lesson-tabs"][vc_tta_section title="PokeTrade" tab_id="1783170715372-f8ee5c6b-8348"][vc_column_text css=""]

PokeTrade

[terminal markdown]

# PokeTrade — Business Requirements

## What it is

PokeTrade is an AI-assisted Pokémon Trading Card Game (TCG) collection and trade helper. It helps collectors look up cards, track owned and wanted lists, compare market prices, and judge whether a trade or purchase is reasonable. It combines LLMs, agents, MCP services, and catalog/price data (e.g. TCGdex). It does not execute trades, process payments, or replace official Pokémon Company rules, store policies, or marketplace terms.

## Who it’s for

Primarily Pokémon TCG collectors and casual traders who want clearer card identity and price context before buying, selling, or swapping. Parents helping kids manage collections and local shop regulars may also use it.

## How it fits together

- **Web app** — account, collection, want list, card cards, trade scratchpad, and analysis views. The browser talks only to the app backend.
- **poke-catalog-mcp** — searches cards and retrieves set, rarity, images, and market price snapshots from approved catalog providers (primary: TCGdex).
- **poke-trade-agent** — analyzes value and trade fairness using MCP data plus RAG knowledge; separates catalog facts, assessments, and price predictions.
- **poke-rules-rag** — set releases, legality notes, grading basics, and common trade pitfalls for the agent.

## Features

### User Account

- Register a new user (name, email, optional photo, collector experience level, password)
- Log in with email and password
- Reset password via email
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout

### Collection Cards

- Show owned cards in a responsive grid, filterable by set, rarity, and language
- Each card shows name, set, number, condition (user-entered), quantity, latest price snapshot, thumbnail (user photo or catalog image), and clear placeholders when data is missing
- Click a card to open Card Details; click a set to open Set Overview

### Want List

- Add cards the user is looking for; show quantity wanted and max willing price (optional)
- Highlight when a want-list card appears in another user’s public trade offer (if sharing is enabled later)
- Block duplicate want entries for the same card identity unless condition variants differ

### Add / Search Cards

- Search by card name, set code, or card number (via poke-catalog-mcp)
- Choose the correct printing when multiple matches appear (language, set, variant)
- Add to Collection or Want List; record condition and quantity
- Manually upload a card picture (camera or file) when adding or editing an owned card; store the photo with that collection entry
- Prefer the user photo as the card thumbnail when present; fall back to the catalog image; show a placeholder if neither is available
- Validate file type and size; allow replace or remove of the uploaded picture with confirmation

### Card Details

- Pop-up or screen with full catalog details, images (user photo and/or catalog art), and price history summary; close via Close, Escape, or outside click
- Upload, replace, or remove the card picture from details
- Link to Trade Analysis; show price sources and last update
- Remove from Collection / Want List with confirmation

### Price Status Classification

- Price signal: Green (stable / near recent average), Yellow (volatile or incomplete data), Red (outlier / unreliable / conflicting sources) — with text label and description
- Trade fairness: Green (balanced), Yellow (skewed), Red (strongly one-sided) — with text label and description
- Color alone is never enough

### Catalog / Price MCP — poke-catalog-mcp

- Built-in MCP that searches cards and retrieves catalog metadata and market prices (TCGPlayer USD, Cardmarket EUR where available)
- Normalizes provider data; flags stale, missing, or conflicting prices
- Returns standardized card identity, price snapshots, sources, last update, and confidence

### Collection Alerts

- Show price moves and data-quality warnings on Collection Cards and Card Details
- Cover large price swings, missing price, set reprints, and condition-sensitive caveats
- Clearly highlight when a tracked card’s price signal becomes more severe

### Trade Scratchpad

- Select cards offered and cards requested; show side totals and gap
- Support multi-card packages; show currency and source per line
- Save drafts; clear with confirmation

### Trade Analytics Agent — poke-trade-agent

- Analyzes proposed trades using poke-catalog-mcp and poke-rules-rag
- Considers print rarity, condition assumptions, language, recent averages (avg1/7/30 when available), and data gaps
- Distinguishes catalog facts, assessments, and predictions; never presents market estimates as guaranteed sale prices

### Trade Analysis

- Screen for the selected trade draft: side values, gap, volatility notes, collector impact, sources, last update, and confidence
- Chat about the selected trade (trade draft stays in conversation context)
- Agent prompt stored in a separate, version-controlled file

### Set Overview

- Screen for the selected set: identity, card count, owned vs missing, price coverage, sources, last update, and confidence
- Chat about the selected set (set stays in conversation context)
- Agent prompt stored in a separate, version-controlled file

### Rules / Market RAG — poke-rules-rag

- Knowledge base of common TCG trade practices, grading basics, reprint awareness, and marketplace caveats
- Load generic knowledge at app launch; load set-specific notes on demand when a new set is accessed
- Prefer authoritative or well-sourced references; each item includes source and dates when available

### Data Quality

- Always show when price and catalog information was last updated
- Flag stale, incomplete, unavailable, or conflicting data; distinguish list price, last sale, and average
- AI value judgments must not be presented as official Pokémon Company, shop, or marketplace valuations
- One provider failure must not take down the whole app

### Performance

- Show stored collection info immediately while price updates load
- Meet latency targets for dashboard, search, details, set overview, and AI responses
- Cache with last-updated time; never label cached prices as live market
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls

## Success looks like

A collector can manage collection and want lists in one place, quickly see which cards or trades need attention, understand the main price reasons with sources and confidence, ask follow-up questions in natural language, and leave better prepared for a fair swap—while still treating shops, marketplaces, and personal inspection as the final authority.

[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="What2Eat" tab_id="1778205591113-0e89b903-497d"][vc_column_text css=""]

What2Eat

[terminal markdown]

# What2Eat — Business Requirements

## What it is

What2Eat is an AI-assisted meal decision helper for people who cannot decide what to eat. It helps users pick a dish or nearby place from preferences, constraints, location, weather, and time of day. It combines LLMs, agents, MCP services, maps/places data, and optional review enrichment. It does not place orders, process payments, or replace restaurant menus, allergen labels, or medical dietary advice.

## Who it’s for

Primarily individuals and small groups who want a fast, constrained recommendation (“what should we eat tonight?”). Office lunch groups, travelers in a new city, and households with mixed diets may also use it.

## How it fits together

- **Web app** — account, preference profile, “decide now” flow, saved places, and explanation views. The browser talks only to the app backend.
- **eat-places-mcp** — geocodes the user area and retrieves nearby restaurants / POIs, hours, and basic place details from approved map and places providers (Google Maps / AMap / Maps MCP; optional Tripadvisor Terra enrichment).
- **what2eat-agent** — ranks options using MCP data plus RAG knowledge; separates place facts, assessments, and suggestions.
- **food-pref-rag** — cuisine patterns, common dietary constraints, and meal-timing heuristics for the agent.

## Features

### User Account

- Register a new user (name, email, optional photo, default city/area, password)
- Log in with email and password
- Reset password via email
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout

### Preference Profile

- Capture cuisines liked / disliked, spice tolerance, budget band, party size default, and hard constraints (e.g. vegetarian, no pork, nut allergy flag as user-stated only)
- Save meal contexts: weekday lunch, weekend dinner, quick bite, celebration
- Edit preferences anytime; show last-updated time on the profile

### Decide Now

- Start from current location (or pinned area) + meal context + optional “I’m craving…” text
- Apply time-of-day and open-now filters when hours are available
- Return a short ranked list (not an endless feed); allow reshuffle with the same constraints
- Block empty results with a clear reason (too narrow filters, no places nearby, provider failure)

### Option Cards

- Show recommended places/dishes in a responsive list or grid
- Each card shows name, cuisine tags, distance/ETA when available, price band, open status, match reasons, and clear placeholders when data is missing
- Click a card to open Place Details; click a map pin to open Map Focus

### Place Details

- Pop-up or screen with address, hours, contact when available, review snippets (if enrichment configured), and match explanation; close via Close, Escape, or outside click
- Link to Why This Pick analysis; show sources and last update
- Save to Favorites or Dismiss with confirmation

### Match Classification

- Fit score: Green (strong match), Yellow (partial / trade-offs), Red (weak / conflicts with hard constraints) — with text label and description
- Place readiness: Green (likely open / reachable), Yellow (uncertain hours or distance), Red (closed / unreachable / data missing) — with text label and description
- Color alone is never enough

### Places MCP — eat-places-mcp

- Built-in MCP that resolves location and retrieves nearby dining options and place details
- Normalizes provider data; flags stale, missing, or conflicting hours and ratings
- Returns standardized place identity, distance, open status when known, sources, last update, and confidence

### Decision Alerts

- Show warnings on Option Cards and Place Details
- Cover closed now, long travel time, incomplete hours, allergen uncertainty, and conflicting review signals
- Clearly highlight when a top pick becomes weaker after refresh

### Favorites & History

- Save liked places; hide repeatedly dismissed ones for a cooling-off period
- Show recent decisions with what was chosen and whether the user marked “went / skipped”
- Allow re-run of a past decision with updated live place status

### Decision Analytics Agent — what2eat-agent

- Analyzes candidates using eat-places-mcp and food-pref-rag
- Considers preferences, constraints, distance, open status, weather (if available), party size, and budget
- Distinguishes confirmed place facts, assessments, and suggestions; never presents guesses as menu or allergen facts

### Why This Pick

- Screen for the selected option: match reasons, trade-offs, alternatives, sources, last update, and confidence
- Chat about the selected place or “what else nearby?” (selection stays in conversation context)
- Agent prompt stored in a separate, version-controlled file

### Group Mode

- Collect short preference votes from multiple participants (same session)
- Merge hard constraints (union of excludes); rank by shared likes
- Show disagreement notes when the group cannot converge

### Food Preference RAG — food-pref-rag

- Knowledge base of cuisine pairings, meal-timing heuristics, and common dietary constraint patterns
- Load generic knowledge at app launch; load locale/cuisine notes on demand for a new city or cuisine family
- Prefer well-sourced references; each item includes source and dates when available
- Never treat RAG content as medical or legal dietary advice

### Data Quality

- Always show when place and review information was last updated
- Flag stale, incomplete, unavailable, or conflicting data; distinguish user preference, place fact, and model suggestion
- AI recommendations must not be presented as official restaurant commitments or health guidance
- One provider failure must not take down the whole app

### Performance

- Show last-known favorites immediately while nearby search loads
- Meet latency targets for decide-now, search, details, and AI responses
- Cache with last-updated time; never label cached open/closed status as guaranteed real-time
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls

## Success looks like

A user can set preferences once, get a small set of suitable options quickly, understand why each pick fits (and what is uncertain), ask follow-up questions in natural language, and leave ready to go—while still checking the restaurant’s own menu, hours, and allergen information before ordering.

[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="Where2Play" tab_id="1784882163566-c214ad10-b875"][vc_column_text css=""]

Where2Play

[terminal markdown]

# Where2Play — Business Requirements

## What it is

Where2Play is an AI-assisted activity and outing finder. It helps people decide where to play—parks, indoor play spaces, sports courts, family attractions, and casual hangouts—based on location, weather, time available, age group, and mood. It combines LLMs, agents, MCP services, maps/places data, and optional review enrichment. It does not book tickets, process payments, or replace venue rules, safety notices, or official hours.

## Who it’s for

Primarily families, friends, and small groups looking for “something to do nearby” with clear constraints (kids’ ages, rain, short window). Solo users planning a walk or light activity may also use it.

## How it fits together

- **Web app** — account, play profile, “find something” flow, saved places, outing plans, and explanation views. The browser talks only to the app backend.
- **play-places-mcp** — geocodes the user area and retrieves nearby venues / POIs, hours, and basic place details from approved map and places providers (Google Maps / AMap / Maps MCP; optional Tripadvisor Terra enrichment); may attach local weather when relevant.
- **where2play-agent** — ranks outing options using MCP data plus RAG knowledge; separates place facts, assessments, and suggestions.
- **play-context-rag** — activity-type heuristics, weather suitability, and age-band notes for the agent.

## Features

### User Account

- Register a new user (name, email, optional photo, default city/area, password)
- Log in with email and password
- Reset password via email
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout

### Play Profile

- Capture preferred activity types (park, playground, museum, sports, indoor soft play, scenic walk), energy level, budget band, and mobility notes (stroller-friendly, step-free when user-stated)
- Save age bands for household members (ranges only; no medical data required)
- Edit profile anytime; show last-updated time on the profile

### Find Something

- Start from current location (or pinned area) + time budget + weather-aware toggle + optional mood text
- Apply open-now / still-open-for-N-minutes filters when hours are available
- Return a short ranked list of places or outing ideas; allow reshuffle with the same constraints
- Block empty results with a clear reason (too narrow filters, bad weather for outdoor-only, provider failure)

### Place Cards

- Show recommended places in a responsive grid or list, sorted by fit then distance
- Each card shows name, activity tags, distance/ETA when available, indoor/outdoor, weather fit, open status, and clear placeholders when data is missing
- Click a card to open Place Details; click an area name to open Area Snapshot

### Place Details

- Pop-up or screen with address, hours, suitable age notes (heuristic), review snippets when enrichment is configured, and match explanation; close via Close, Escape, or outside click
- Link to Why This Outing analysis; show sources and last update
- Save to Favorites or Dismiss with confirmation

### Fit Classification

- Outing fit: Green (strong match), Yellow (partial / trade-offs), Red (weak / conflicts with hard constraints) — with text label and description
- Conditions: Green (weather and hours look fine), Yellow (marginal weather or uncertain hours), Red (closed / severe weather / unreachable) — with text label and description
- Color alone is never enough

### Places / Conditions MCP — play-places-mcp

- Built-in MCP that resolves location and retrieves nearby play-relevant places and, when useful, local weather summary
- Normalizes provider data; flags stale, missing, or conflicting hours and ratings
- Returns standardized place identity, distance, indoor/outdoor when known, sources, last update, and confidence

### Outing Alerts

- Show warnings on Place Cards and Place Details
- Cover closing soon, rain/heat advisories for outdoor picks, incomplete hours, and long travel vs time budget
- Clearly highlight when a top pick becomes weaker after refresh

### Favorites & Outing Plans

- Save liked places; group into a simple outing plan (ordered stops + optional buffer time)
- Show recent outings with went / skipped feedback
- Allow re-run of a past search with updated weather and open status

### Outing Analytics Agent — where2play-agent

- Analyzes candidates using play-places-mcp and play-context-rag
- Considers activity preference, age bands, weather, distance, open status, indoor/outdoor, and time budget
- Distinguishes confirmed place facts, assessments, and suggestions; never presents guesses as safety certifications or official age limits

### Why This Outing

- Screen for the selected option: match reasons, weather notes, trade-offs, nearby alternatives, sources, last update, and confidence
- Chat about the selected place or “what if it rains?” (selection stays in conversation context)
- Agent prompt stored in a separate, version-controlled file

### Area Snapshot

- Screen for the selected area or cluster: density of play options, weather summary, notable constraints, sources, last update, and confidence
- Chat about the selected area (area stays in conversation context)
- Agent prompt stored in a separate, version-controlled file

### Group Mode

- Collect short votes from multiple participants (same session): activity type, energy, indoor/outdoor preference
- Merge hard constraints; rank by shared fit
- Show disagreement notes when the group cannot converge

### Play Context RAG — play-context-rag

- Knowledge base of activity-type heuristics, weather suitability patterns, and age-band outing notes
- Load generic knowledge at app launch; load locale notes on demand for a new city or venue type
- Prefer well-sourced references; each item includes source and dates when available
- Never treat RAG content as medical, childcare, or legal safety advice

### Data Quality

- Always show when place and weather information was last updated
- Flag stale, incomplete, unavailable, or conflicting data; distinguish user preference, place fact, and model suggestion
- AI recommendations must not be presented as official venue commitments or safety guarantees
- One provider failure must not take down the whole app

### Performance

- Show last-known favorites immediately while nearby search and weather load
- Meet latency targets for find-something, details, area snapshot, and AI responses
- Cache with last-updated time; never label cached open/closed or weather as guaranteed real-time
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls

## Success looks like

A user can set play preferences once, get a small set of suitable nearby outings quickly, understand weather and time trade-offs with sources and confidence, ask follow-up questions in natural language, and leave ready to go—while still checking the venue’s own hours, rules, and safety notices before arriving.

[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="Shared technical specification" tab_id="1784891330755-10c5001f-d14e"][vc_column_text css=""]

The common technical spec shared across projects. API keys used are shared in the Hedgedoc and must be erased after use

[terminal markdown]

# Tech stack & dependencies

Shared across projects. Keep secrets in `.env.local` only (never commit).

## Stack

| Category | Tech | Version |
| --- | --- | --- |
| Framework | Next.js (App Router) | 16.2.11 |
| UI / language | React · TypeScript | 19.2.4 · 5.9.3 |
| Styles | Tailwind CSS | 4.3.1 |
| State / forms | React Query · Zustand · RHF + Zod + `@hookform/resolvers` | 5.101.1 · 5.0.14 · 7.80.0 + 4.4.3 + latest |
| Storage | Local JSON (`data/`) — no DB | — |
| AI | openai SDK → DashScope (Qwen) compatible-mode · optional OpenAI | 6.39.0 |
| Test | Vitest · RTL · Playwright | 4.1.9 · 16.3.2 · 1.61.1 |

## Minimum dependencies policy

- Use as few dependencies as possible — prefer the platform, stdlib, and existing stack before adding packages.
- Keep the architecture clean and neat: no optional libs “just in case.”
- **Storage: local JSON files under `data/` only. Do not use a database** (no Postgres, MongoDB, Prisma, SQLite server, etc.).

## Country / region limitations

Availability can change; prefer the alternatives below when building or running from that region.

### Mainland China

| Not available / unreliable | Alternative |
| --- | --- |
| **OpenAI (ChatGPT API)** (`api.openai.com`) | **DashScope (Qwen)** — OpenAI-compatible + native image API |
| **Google Maps Platform** (direct client/server calls) | **AMap (Gaode)** for China maps · or **Google Maps MCP for China** (`GMAPS_MCP_URL` / `GMAPS_MCP_BEARER`) when Google data is still required |
| **npmjs.org** registry (slow or blocked) | **npmmirror** — `https://registry.npmmirror.com` |

### Hong Kong

| Not available / unreliable | Alternative |
| --- | --- |
| **OpenAI (ChatGPT API)** (`api.openai.com`) | **DashScope (Qwen)** — OpenAI-compatible + native image API |
| **npmjs.org** registry (often slow) | **npmmirror** — `https://registry.npmmirror.com` |

Notes:

- Google Maps direct access is generally usable from Hong Kong; use AMap / Maps MCP mainly for mainland China.
- Prefer DashScope as the default LLM for projects targeting mainland China or Hong Kong.

## UX performance

- Target: each section ready within **10s**
- Fetch in parallel; stream / render as each piece completes
- Timeouts ≤10s per section (use local fallbacks when an upstream is slow)

## npm install

From **mainland China** and **Hong Kong**, install packages via the Aliyun npmmirror:

```bash
npm config set registry https://registry.npmmirror.com
# or one-off:
npm install --registry=https://registry.npmmirror.com
```

Elsewhere, the default npm registry is fine.

## Third-party APIs / MCPs / services

### LLM

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **DashScope (Qwen)** | LLM chat, JSON generation, embeddings, T2I / image edit | Key `QWEN_API_KEY` · env `DASHSCOPE_API_KEY` | OpenAI-compatible: `https://llm-xcw25ck2bdvchrw4.cn-beijing.maas.aliyuncs.com/compatible-mode/v1` · Native: `https://llm-xcw25ck2bdvchrw4.cn-beijing.maas.aliyuncs.com/api/v1` | Workspace `llm-xcw25ck2bdvchrw4` · Region `cn-beijing` · Chat `qwen-plus` (fallback `qwen-flash` / `qwen-turbo`) · Image `qwen-image-2.0` via native `…/services/aigc/multimodal-generation/generation` · Use `openai` SDK for chat · **Preferred in mainland China / Hong Kong** |
| **OpenAI (ChatGPT API)** | LLM chat, JSON generation, image generation | Key `CHATGPT_API_KEY` · env `OPENAI_API_KEY` | `https://api.openai.com/v1` | Chat model `gpt-5.4` · Image model `gpt-image-1.5` · **Not available in mainland China and Hong Kong** — use DashScope there |

### Maps

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Google Maps Platform** | Geocoding, Places nearby, Directions, Time Zone, Maps JS / Embed | Key `GOOGLE_MAP_API_KEY` · env `GOOGLE_MAPS_API_KEY` | Google Maps / Places / Geocoding / Time Zone / Directions APIs | Project `118711167241` · Enable Places, Directions, Geocoding, Time Zone, Maps JavaScript, Embed as needed · Direct Google access may be blocked in mainland China |
| **Google Maps MCP for China (Cloudflare Worker)** | Google Maps tools via MCP when calling Google directly is hard (e.g. mainland China) | Bearer `GOOGLE_MAP_MCP_FOR_CHINA_KEY` · env `GMAPS_MCP_BEARER` | MCP URL `https://maps-mcp.woodensword.studio/mcp` · env `GMAPS_MCP_URL` | **Mainland China workaround** — Streamable HTTP MCP proxy to Google Maps |
| **AMap (Gaode / 高德地图)** | China maps: geocoding, Places, directions, JS map | Key `A_MAP_KEY` · env `AMAP_API_KEY` | [AMap Open Platform](https://lbs.amap.com/) REST / JS APIs | **China-based map** — prefer for mainland China apps over direct Google |

### Weather

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Open-Meteo** | General weather forecast (temp, weather code, humidity, wind) | **KEY NOT REQUIRED** | `https://api.open-meteo.com/v1/forecast` | Example params: `current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m` |

### Flights

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **AviationStack** | Passenger flight search & status (flight # / route / date; times, gates, terminal, baggage when available) | Query `access_key'='AVIATIONSLACK_KEY` · env `AVIATIONSTACK_ACCESS_KEY` | `https://api.aviationstack.com/v1` | Primary global flight-status feed for apps that track scheduled commercial flights |
| **aviationweather.gov** | Aviation weather: METAR, TAF, SIGMET, airport/station info | **KEY NOT REQUIRED** · set custom `User-Agent` | `https://aviationweather.gov/api/data` | e.g. `…/metar?ids=KMCI&format=json` · ≤100 req/min · [docs](https://aviationweather.gov/data/api/) · Does **not** replace Open-Meteo for general forecast |
| **FAA ASWS** | US airport delays, ground stops, ground delay programs | **KEY NOT REQUIRED** | `https://soa.smext.faa.gov/asws` · status UI [nasstatus.faa.gov](https://nasstatus.faa.gov/) | US-centric only |
| **VariFlight MCP** | China-strong flight status / weather / pricing tools via MCP | API key from [mcp.variflight.com](https://mcp.variflight.com) · env `VARIFLIGHT_API_KEY` | npm `@variflight-ai/variflight-mcp` · [github.com/variflight/variflight-mcp](https://github.com/variflight/variflight-mcp) | **Deferred — do not use for now.** Trial: ~100 free calls or ¥50 credit; then paid |

### Places / enrichment

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Tripadvisor Terra** | POI / restaurant review enrichment near a location | Header `X-API-Key: TRIP_ADVISOR_KEY` · env `TRIPADVISOR_API_KEY` | `https://terra.tripadvisor.com/api` | Use `lat` + `lon` (not `latLong`); `unit=KM` · Nearby: `GET /locations/nearby` · Details: `GET /locations/{id}` · Reviews: `GET /locations/{id}/reviews` · Content API host denied with this key — Terra only |

### Email

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Resend** (or SMTP) | Transactional email (e.g. password reset) | Key `RESEND_KEY` · env `RESEND_API_KEY` (or `SMTP_URL`) | Resend API / your SMTP host | Test from=`onboarding@resend.dev` · put key in `apps/web/.env.local` (never commit) |

### Finance / markets

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Finnhub** | Stock quotes, company news, market calendar, basic financials | Query `token` · env `FINNHUB_API_KEY'='FINNHUB_KEY` | `https://finnhub.io/api/v1` | Free tier · [docs](https://finnhub.io/docs/api) · e.g. `GET /quote?symbol=AAPL&token=…` |

### For fun

| Service | Usage | Auth / key | Base URL / endpoint | Other |
| --- | --- | --- | --- | --- |
| **Pandorium MCP** | Zodiac / natal chart / planetary positions & transits | **KEY NOT REQUIRED** | `https://pandorium.app/mcp` | Streamable HTTP (JSON-RPC POST, SSE `data:`) · [docs](https://github.com/Naitellos/pandorium-mcp) · Tools include `get_planet_positions`, `calculate_natal_chart`, `get_current_transits` |
| **TCGdex** | Pokémon TCG catalog + market prices (TCGPlayer USD, Cardmarket EUR); card search, sets, images, short price trends (avg1/7/30) | **KEY NOT REQUIRED** | `https://api.tcgdex.net/v2/{lang}` e.g. `…/en/cards/{id}` · search `…/en/cards?name=charizard` | Open-source · [docs](https://tcgdex.dev/) · Smoke-tested 2026-07-24: ~0.6s, pricing on card detail · Preferred for TCG trading / value analytics MVP |

### Env checklist

Synced with [`keys.md`](./keys.md). Prefer that file as the key source of truth.

```bash
# LLM
DASHSCOPE_API_KEY=
OPENAI_API_KEY= # not usable from mainland China / Hong Kong

# Maps
GOOGLE_MAPS_API_KEY=
AMAP_API_KEY= # Gaode — China-based
GMAPS_MCP_URL=https://maps-mcp.woodensword.studio/mcp
GMAPS_MCP_BEARER= # Google Maps MCP for mainland China

# Places / email / flights / finance
TRIPADVISOR_API_KEY=
AVIATIONSTACK_ACCESS_KEY=
RESEND_API_KEY= # or SMTP_URL=
FINNHUB_API_KEY=

# Deferred
# VARIFLIGHT_API_KEY= # deferred — do not use for now

# KEY NOT REQUIRED: Open-Meteo, Pandorium, aviationweather.gov, FAA ASWS, TCGdex
```

[/terminal][/vc_column_text][/vc_tta_section][/vc_tta_tabs][vc_column_text css=""]

Step 2 - Initialize the project in the IDE

Create directory ~/sdd/{PROJECT-NAME}
Create subdirectory ~/sdd/{PROJECT-NAME}/specs
Create the business requirements doc: ~/sdd/{PROJECT-NAME}/specs/xxx-brd.md, copy the business requirements above into it and save
Create the technical specification doc: ~/sdd/{PROJECT-NAME}/specs/tech-stack.md, copy the technical specification above into it and save
[/vc_column_text][vc_column_text css=""]

Step 3 - Configure the IDE and required rules / skills

With your teammates, edit tech-spec.md and keep only the dependencies you must use
Ensure the required rules and skills are loaded
In the IDE, confirm the tech stack is usable by entering the following instruction
[terminal markdown]
# Install the required dependencies according to tech-spec.md
# and verify that the required third-party API/MCP/service dependencies are available
[/terminal][/vc_column_text][vc_column_text css=""]

↑ Back to top
[/vc_column_text][/vc_column][/vc_row][vc_row][vc_column][vc_column_text css=""]

Back to Home
[/vc_column_text][/vc_column][/vc_row]