[vc_row][vc_column][vc_column_text css="" el_id="page-top"]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]
<div class="sdd-lesson">
<h1>Initialize Your Class Projects</h1>
</div>
[/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0 0 28px; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Step 1 - Choose your class project and form teams</h4>
</div>
</div>
</div>
[/vc_column_text][vc_tta_tabs title_tag="h4" active_section="1" el_id="tools-prep" el_class="sdd-lesson-tabs"][vc_tta_section title="PokeTrade" tab_id="1783170715372-f8ee5c6b-8348"][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">PokeTrade — Business requirements</h4>
</div>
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

[/terminal]

</div>
</div>
[/vc_column_text][/vc_tta_section][vc_tta_section title="What2Eat" tab_id="1778205591113-0e89b903-497d"][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">What2Eat — Business requirements</h4>
</div>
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

### Favorites &amp; History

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

[/terminal]

</div>
</div>
[/vc_column_text][/vc_tta_section][vc_tta_section title="Where2Play" tab_id="1784882163566-c214ad10-b875"][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Where2Play — Business requirements</h4>
</div>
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

### Favorites &amp; Outing Plans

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

[/terminal]

</div>
</div>
[/vc_column_text][/vc_tta_section][/vc_tta_tabs][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 28px 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Step 2 — Initialize the project in the IDE</h4>
</div>
<ol style="margin: 0; padding-left: 1.25rem; line-height: 1.75;">
 	<li style="list-style-type: none;">
<ol style="margin: 0; padding-left: 1.25rem; line-height: 1.75;">
 	<li>Create directory <code>~/sdd/{PROJECT-NAME}</code></li>
 	<li>Create subdirectory <code>~/sdd/{PROJECT-NAME}/specs</code></li>
 	<li>Create an empty file: <code>~/sdd/{PROJECT-NAME}/specs/brd.md</code></li>
 	<li>Create an empty file: <code>~/sdd/{PROJECT-NAME}/specs/tech-spec.md</code></li>
 	<li>Copy paste the initial requirement for your product to <code>~/sdd/{PROJECT-NAME}/specs/brd.md</code></li>
 	<li>Copy paste the following initial technical spec to <code>~/sdd/{PROJECT-NAME}/specs/tech-spec.md</code></li>
</ol>
</li>
</ol>
[terminal]
# Tech stack &amp; dependencies

Shared across projects. Copy secrets into `.env.local` only — never commit real key values or `.env.local`. Product behavior belongs in each project’s requirements doc, not here.

## Stack

| Category | Tech | Version |
| --- | --- | --- |
| Framework | Next.js (App Router) | 16.2.11 |
| UI / language | React · TypeScript | 19.2.4 · 5.9.3 |
| Styles | Tailwind CSS | 4.3.1 |
| State / forms | React Query · Zustand · RHF + Zod + `@hookform/resolvers` | 5.101.1 · 5.0.14 · 7.80.0 + 4.4.3 + latest |
| Storage | Local JSON (`data/`) — no DB | — |
| AI | `openai` SDK → OpenAI (ChatGPT) | 6.39.0 |
| Test | Vitest · RTL · Playwright | 4.1.9 · 16.3.2 · 1.61.1 |

Rules: minimal dependencies; prefer platform and stdlib; **no database** (local JSON under `data/` only unless a project spec says otherwise). Pick only the third-party capabilities a product needs — do not wire every service below by default.

## Minimum dependencies policy

- Use as few dependencies as possible — prefer the platform, stdlib, and existing stack before adding packages.
- Keep the architecture clean: no optional libs “just in case.”

## npm install

```bash
npm config set registry https://registry.npmjs.org/
# or one-off:
npm install --registry=https://registry.npmjs.org/
```

## 3rd party capabilities and API

### OpenAI Chat capability: gpt-5.4

- API Configuration
- Model-name=`gpt-5.4`
- Host=`api.openai.com`
- API-Key=`OPENAI_API_KEY`
- Base_URL=`https://api.openai.com/v1`
- Technical highlights
- Endpoint: OpenAI `/chat/completions` via `openai` SDK (`gpt-5.4`)
- Param: `max_completion_tokens` (**not** `max_tokens`)
- On failure: return error to caller for component error + retry — never silent empty success
- Product behavior: see project requirements doc

### OpenAI Image capability: gpt-image-1.5

- API Configuration
- Model-name=`gpt-image-1.5`
- Host=`api.openai.com`
- API-Key=`OPENAI_API_KEY`
- Base_URL=`https://api.openai.com/v1`
- Technical highlights
- Endpoint: OpenAI `/images` via `openai` SDK (`gpt-image-1.5`) — generation and/or edit per project
- Params (when supported): e.g. `size: "1024x1536"`, `quality: "low"` — use only API-documented sizes; never invent dimensions
- **Performance tuning (≤20s component target; soft UI tip ~10s — see Performance):**
- Keep **`quality: "low"`** and documented portrait size only — do not escalate quality or dimensions for “better” output
- Request **`n: 1`**; no parallel duplicate image calls for the same logical output
- **Downscale reference images on the server** before edit (e.g. cap long edge ~1024px, sensible JPEG/WebP)
- **Short, structured prompts** — task summary only; avoid repeating long context already shown in UI
- **Do not serialise** dependent text LLM and image on one critical path when text is already available — return text first, image immediately after when applicable
- Server route: reuse a single `openai` client; outbound **HTTP timeout ~25s** — do **not** implement a separate **10s hard abort** while the UI still shows progress
- On slow upstream: keep the request alive until timeout/error; surface “more time is needed” from the client after ~10s (per Performance) — never map a server cut-off to the word “Timeout”
- Retry: **one** explicit user-triggered retry max per attempt path; do not auto-retry in a loop inside 20s
- On failure: return error to caller — never silent empty image
- Product behavior: see project requirements doc

### Google Maps Platform capability: Maps Platform

- API Configuration
- Platform=`Google Maps Platform`
- Host=`maps.googleapis.com`
- API-Key=`GOOGLE_MAPS_API_KEY`
- Project=`118711167241` (example workspace project — use your own in production)
- Base_URL=per API (Places · Geocoding · Directions · Time Zone REST; Maps JavaScript · Embed via server-issued config)
- Technical highlights
- APIs: Places nearby search, Geocoding (reverse / forward), Directions, Time Zone, Maps JavaScript, Embed
- Do **not** add `NEXT_PUBLIC_GOOGLE_MAPS_API_KEY` — use a single `GOOGLE_MAPS_API_KEY` (server Embed/config only; place photos via server proxy when needed; no Maps key in client `img` URLs)
- On failure: return error to caller — never silent empty success
- Product behavior: see project requirements doc

### Open-Meteo capability: forecast

- API Configuration
- Service=`Open-Meteo`
- Host=`api.open-meteo.com`
- API-Key=none (free, no key)
- Base_URL=`https://api.open-meteo.com/v1` (env `OPEN_METEO_BASE_URL` optional)
- Docs=`https://open-meteo.com/en/docs`
- Technical highlights
- Endpoint: `GET /forecast` (e.g. `https://api.open-meteo.com/v1/forecast`)
- Params (example): `latitude` · `longitude` · `current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m`
- No auth header or query token required
- On failure: return error to caller — never silent empty success
- Product behavior: see project requirements doc

### Tripadvisor Terra capability: Terra API

- API Configuration
- Service=`Tripadvisor Terra`
- Host=`terra.tripadvisor.com`
- API-Key=`TRIPADVISOR_API_KEY` (header `X-API-Key`)
- Base_URL=`https://terra.tripadvisor.com/api` (env `TRIPADVISOR_BASE_URL`)
- Technical highlights
- Endpoints: `GET /locations/nearby` · `GET /locations/{id}` · `GET /locations/{id}/reviews`
- Params: `lat` + `lon` (not `latLong`); `radius`; `unit=KM` (uppercase)
- Do **not** call Content API host `api.content.tripadvisor.com` with Terra key — Terra host only
- Flatten localized name/review fields to plain strings before returning to UI
- On failure: return error to caller or omit enrichment — never silent broken UI
- Product behavior: see project requirements doc

### Resend capability: transactional email

- API Configuration
- Service=`Resend` (or SMTP)
- Host=Resend API or `SMTP_URL`
- API-Key=`RESEND_API_KEY` (or `SMTP_URL` for SMTP)
- Base_URL=per Resend / SMTP provider docs
- Technical highlights
- Transactional email (e.g. password reset, notifications)
- On failure: return error to caller — do not claim send success without provider ack
- Product behavior: see project requirements doc

### Finnhub capability: U.S. stock market data

- API Configuration
- Service=`Finnhub`
- Host=`finnhub.io`
- API-Key=`FINNHUB_API_KEY` (query param `token`)
- Base_URL=`https://finnhub.io/api/v1`
- Technical highlights
- Stock quotes, company news, market calendar, basic financials · free tier · [docs](https://finnhub.io/docs/api)
- Example: `GET /quote?symbol=AAPL&amp;token=…`
- On failure: return error to caller — never silent empty success
- Product behavior: see project requirements doc

### Pandorium MCP capability: Streamable HTTP MCP

- API Configuration
- Service=`Pandorium MCP`
- Host=`pandorium.app`
- API-Key=none
- Base_URL=`https://pandorium.app/mcp` (env `PANDORIUM_MCP_URL`)
- Technical highlights
- Transport: Streamable HTTP (JSON-RPC POST, SSE `data:` responses)
- Tools (examples): `tools/list`, `get_planet_positions`, `calculate_natal_chart`, `get_current_transits`
- Natal / transit tools require `birthData` plus timezone — do not call with date of birth alone
- On failure: return error to caller — never silent empty success
- Docs: [pandorium-mcp](https://github.com/Naitellos/pandorium-mcp)
- Product behavior: see project requirements doc

### TCGdex capability: Pokémon TCG catalog

- API Configuration
- Service=`TCGdex`
- Host=`api.tcgdex.net`
- API-Key=none (free, no key)
- Base_URL=`https://api.tcgdex.net/v2/{lang}` (env `TCGDEX_BASE_URL` optional, default `https://api.tcgdex.net/v2`)
- Docs=`https://tcgdex.dev/` · REST=`https://tcgdex.dev/rest`
- Technical highlights
- HTTPS GET only · JSON responses · language path segment (e.g. `en`, `fr`, `ja`)
- Examples: `GET …/en/cards/{id}` · `GET …/en/cards?name=pikachu` · sets / series / illustrators
- Catalog, sets, images, market prices (TCGPlayer USD, Cardmarket EUR), short price trends
- Optional SDK: `@tcgdex/sdk` — open-source · [docs](https://tcgdex.dev/)
- On failure: return error to caller — never silent empty success
- Product behavior: see project requirements doc

## Environment

Copy keys into `.env.local` (gitignored; do not commit). Do not hardcode in source. Spec lists **env codes only** — fill values locally.

```env
# ChatGPT OpenAI
OPENAI_API_KEY=
OPENAI_BASE_URL=
OPENAI_CHAT_MODEL=
OPENAI_IMAGE_MODEL=
OPENAI_KEY_MGMT_SITE=

# Maps
GOOGLE_MAPS_API_KEY=
GOOGLE_MAP_KEY_MGMT_SITE=

# Tripadvisor Places
TRIPADVISOR_API_KEY=
TRIPADVISOR_BASE_URL=
TRIPADVISOR_KEY_MGMT_SITE=

# Email / Resend
RESEND_API_KEY=
RESEND_KEY_MGMT_SITE=

# U.S. Stock
FINNHUB_API_KEY=

# Weather (no key)
OPEN_METEO_BASE_URL=
OPEN_METEO_DOCS=

# Pokémon TCG catalog (no key)
TCGDEX_BASE_URL=
TCGDEX_DOCS=

# MCP / optional
PANDORIUM_MCP_URL=

# No key: Open-Meteo, Pandorium (default URL), TCGdex
```

## Performance

**Latency (all components — one contract only):**

- Soft tip: after ~**10s**, show “more time is needed” while work continues (never the word “Timeout”)
- Target: each component ready within **≤20s**
- Do **not** implement a separate conflicting 10s hard timeout that abandons the component early without a user-visible state

**Loading strategy (all components):**

- Fetch in **parallel** across independent components
- **Stream / render** each piece as it completes — do not block the whole view on the slowest component
- Show **per-component** tips and progress while work is pending

**Fallbacks:**

- Use **local fallbacks** only when upstream fails or the component is still empty after the user-visible wait path
- Do **not** silently swap to a fallback at ~10s while the UI still implies live generation

## Implementation pitfalls (must follow)

Cross-check when implementing against the project requirements doc:

| Area | Contract |
| --- | --- |
| **Chat** | Use `max_completion_tokens` — **not** `max_tokens` on OpenAI chat surfaces |
| **Image (OpenAI)** | Documented sizes and `quality: low` only when applicable; never silent image failure; see Performance tuning under OpenAI Image |
| **Maps** | Single server `GOOGLE_MAPS_API_KEY` — no `NEXT_PUBLIC_*` |
| **Tripadvisor** | Terra host only; flatten localized strings before UI |
| **Latency** | Soft tip ~10s · target ready ≤20s — **one contract only** (see Performance — all components) |
| **Secrets** | Env vars only in `.env.local` — never commit real keys in specs or repo |
[/terminal]

</div>
</div>
[/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 28px 0 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Step 3 — Configure the IDE and required rules / skills</h4>
</div>
<ul style="margin: 0 0 14px; padding-left: 1.25rem; line-height: 1.75;">
 	<li>With your teammates, edit <code>tech-spec.md</code> and keep only the dependencies you must use</li>
 	<li>Ensure the required rules and skills are loaded</li>
 	<li>In the IDE, confirm the tech stack is usable by entering the following instruction:</li>
</ul>
[terminal markdown]
# Install the required dependencies according to tech-spec.md
# and verify that the required third-party API/MCP/service dependencies are available
[/terminal]

</div>
</div>
[/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ Back to top</a></div>
[/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
[/vc_column_text][/vc_column][/vc_row]