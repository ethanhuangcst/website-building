<p>[vc_row][vc_column][vc_column_text css="" el_id="page-top"]</p>
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
<p>[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]</p>
<div class="sdd-lesson">
<h1>Initialize Your Class Projects</h1>
</div>
<p>[/vc_column_text][vc_column_text css=""]</p>
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0 0 28px; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Step 1 - Choose your class project and form teams</h4>
</div>
</div>
</div>
<p>[/vc_column_text][vc_tta_tabs title_tag="h4" active_section="1" el_id="tools-prep" el_class="sdd-lesson-tabs"][vc_tta_section title="PokeTrade" tab_id="1783170715372-f8ee5c6b-8348"][vc_column_text css=""]</p>
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">PokeTrade — Business requirements</h4>
</div>
<p>[terminal markdown]</p>
<p># PokeTrade — Business Requirements</p>
<p>## What it is</p>
<p>PokeTrade is an AI-assisted Pokémon Trading Card Game (TCG) collection and trade helper. It helps collectors look up cards, track owned and wanted lists, compare market prices, and judge whether a trade or purchase is reasonable. It combines LLMs, agents, MCP services, and catalog/price data (e.g. TCGdex). It does not execute trades, process payments, or replace official Pokémon Company rules, store policies, or marketplace terms.</p>
<p>## Who it’s for</p>
<p>Primarily Pokémon TCG collectors and casual traders who want clearer card identity and price context before buying, selling, or swapping. Parents helping kids manage collections and local shop regulars may also use it.</p>
<p>## How it fits together</p>
<p>- **Web app** — account, collection, want list, card cards, trade scratchpad, and analysis views. The browser talks only to the app backend.<br />
- **poke-catalog-mcp** — searches cards and retrieves set, rarity, images, and market price snapshots from approved catalog providers (primary: TCGdex).<br />
- **poke-trade-agent** — analyzes value and trade fairness using MCP data plus RAG knowledge; separates catalog facts, assessments, and price predictions.<br />
- **poke-rules-rag** — set releases, legality notes, grading basics, and common trade pitfalls for the agent.</p>
<p>## Features</p>
<p>### User Account</p>
<p>- Register a new user (name, email, optional photo, collector experience level, password)<br />
- Log in with email and password<br />
- Reset password via email<br />
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout</p>
<p>### Collection Cards</p>
<p>- Show owned cards in a responsive grid, filterable by set, rarity, and language<br />
- Each card shows name, set, number, condition (user-entered), quantity, latest price snapshot, thumbnail (user photo or catalog image), and clear placeholders when data is missing<br />
- Click a card to open Card Details; click a set to open Set Overview</p>
<p>### Want List</p>
<p>- Add cards the user is looking for; show quantity wanted and max willing price (optional)<br />
- Highlight when a want-list card appears in another user’s public trade offer (if sharing is enabled later)<br />
- Block duplicate want entries for the same card identity unless condition variants differ</p>
<p>### Add / Search Cards</p>
<p>- Search by card name, set code, or card number (via poke-catalog-mcp)<br />
- Choose the correct printing when multiple matches appear (language, set, variant)<br />
- Add to Collection or Want List; record condition and quantity<br />
- Manually upload a card picture (camera or file) when adding or editing an owned card; store the photo with that collection entry<br />
- Prefer the user photo as the card thumbnail when present; fall back to the catalog image; show a placeholder if neither is available<br />
- Validate file type and size; allow replace or remove of the uploaded picture with confirmation</p>
<p>### Card Details</p>
<p>- Pop-up or screen with full catalog details, images (user photo and/or catalog art), and price history summary; close via Close, Escape, or outside click<br />
- Upload, replace, or remove the card picture from details<br />
- Link to Trade Analysis; show price sources and last update<br />
- Remove from Collection / Want List with confirmation</p>
<p>### Price Status Classification</p>
<p>- Price signal: Green (stable / near recent average), Yellow (volatile or incomplete data), Red (outlier / unreliable / conflicting sources) — with text label and description<br />
- Trade fairness: Green (balanced), Yellow (skewed), Red (strongly one-sided) — with text label and description<br />
- Color alone is never enough</p>
<p>### Catalog / Price MCP — poke-catalog-mcp</p>
<p>- Built-in MCP that searches cards and retrieves catalog metadata and market prices (TCGPlayer USD, Cardmarket EUR where available)<br />
- Normalizes provider data; flags stale, missing, or conflicting prices<br />
- Returns standardized card identity, price snapshots, sources, last update, and confidence</p>
<p>### Collection Alerts</p>
<p>- Show price moves and data-quality warnings on Collection Cards and Card Details<br />
- Cover large price swings, missing price, set reprints, and condition-sensitive caveats<br />
- Clearly highlight when a tracked card’s price signal becomes more severe</p>
<p>### Trade Scratchpad</p>
<p>- Select cards offered and cards requested; show side totals and gap<br />
- Support multi-card packages; show currency and source per line<br />
- Save drafts; clear with confirmation</p>
<p>### Trade Analytics Agent — poke-trade-agent</p>
<p>- Analyzes proposed trades using poke-catalog-mcp and poke-rules-rag<br />
- Considers print rarity, condition assumptions, language, recent averages (avg1/7/30 when available), and data gaps<br />
- Distinguishes catalog facts, assessments, and predictions; never presents market estimates as guaranteed sale prices</p>
<p>### Trade Analysis</p>
<p>- Screen for the selected trade draft: side values, gap, volatility notes, collector impact, sources, last update, and confidence<br />
- Chat about the selected trade (trade draft stays in conversation context)<br />
- Agent prompt stored in a separate, version-controlled file</p>
<p>### Set Overview</p>
<p>- Screen for the selected set: identity, card count, owned vs missing, price coverage, sources, last update, and confidence<br />
- Chat about the selected set (set stays in conversation context)<br />
- Agent prompt stored in a separate, version-controlled file</p>
<p>### Rules / Market RAG — poke-rules-rag</p>
<p>- Knowledge base of common TCG trade practices, grading basics, reprint awareness, and marketplace caveats<br />
- Load generic knowledge at app launch; load set-specific notes on demand when a new set is accessed<br />
- Prefer authoritative or well-sourced references; each item includes source and dates when available</p>
<p>### Data Quality</p>
<p>- Always show when price and catalog information was last updated<br />
- Flag stale, incomplete, unavailable, or conflicting data; distinguish list price, last sale, and average<br />
- AI value judgments must not be presented as official Pokémon Company, shop, or marketplace valuations<br />
- One provider failure must not take down the whole app</p>
<p>### Performance</p>
<p>- Show stored collection info immediately while price updates load<br />
- Meet latency targets for dashboard, search, details, set overview, and AI responses<br />
- Cache with last-updated time; never label cached prices as live market<br />
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls</p>
<p>## Success looks like</p>
<p>A collector can manage collection and want lists in one place, quickly see which cards or trades need attention, understand the main price reasons with sources and confidence, ask follow-up questions in natural language, and leave better prepared for a fair swap—while still treating shops, marketplaces, and personal inspection as the final authority.</p>
<p>[/terminal]</div>
</div>
<p>[/vc_column_text][/vc_tta_section][vc_tta_section title="What2Eat" tab_id="1778205591113-0e89b903-497d"][vc_column_text css=""]</p>
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">What2Eat — Business requirements</h4>
</div>
<p>[terminal markdown]</p>
<p># What2Eat — Business Requirements</p>
<p>## What it is</p>
<p>What2Eat is an AI-assisted meal decision helper for people who cannot decide what to eat. It helps users pick a dish or nearby place from preferences, constraints, location, weather, and time of day. It combines LLMs, agents, MCP services, maps/places data, and optional review enrichment. It does not place orders, process payments, or replace restaurant menus, allergen labels, or medical dietary advice.</p>
<p>## Who it’s for</p>
<p>Primarily individuals and small groups who want a fast, constrained recommendation (“what should we eat tonight?”). Office lunch groups, travelers in a new city, and households with mixed diets may also use it.</p>
<p>## How it fits together</p>
<p>- **Web app** — account, preference profile, “decide now” flow, saved places, and explanation views. The browser talks only to the app backend.<br />
- **eat-places-mcp** — geocodes the user area and retrieves nearby restaurants / POIs, hours, and basic place details from approved map and places providers (Google Maps / AMap / Maps MCP; optional Tripadvisor Terra enrichment).<br />
- **what2eat-agent** — ranks options using MCP data plus RAG knowledge; separates place facts, assessments, and suggestions.<br />
- **food-pref-rag** — cuisine patterns, common dietary constraints, and meal-timing heuristics for the agent.</p>
<p>## Features</p>
<p>### User Account</p>
<p>- Register a new user (name, email, optional photo, default city/area, password)<br />
- Log in with email and password<br />
- Reset password via email<br />
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout</p>
<p>### Preference Profile</p>
<p>- Capture cuisines liked / disliked, spice tolerance, budget band, party size default, and hard constraints (e.g. vegetarian, no pork, nut allergy flag as user-stated only)<br />
- Save meal contexts: weekday lunch, weekend dinner, quick bite, celebration<br />
- Edit preferences anytime; show last-updated time on the profile</p>
<p>### Decide Now</p>
<p>- Start from current location (or pinned area) + meal context + optional “I’m craving…” text<br />
- Apply time-of-day and open-now filters when hours are available<br />
- Return a short ranked list (not an endless feed); allow reshuffle with the same constraints<br />
- Block empty results with a clear reason (too narrow filters, no places nearby, provider failure)</p>
<p>### Option Cards</p>
<p>- Show recommended places/dishes in a responsive list or grid<br />
- Each card shows name, cuisine tags, distance/ETA when available, price band, open status, match reasons, and clear placeholders when data is missing<br />
- Click a card to open Place Details; click a map pin to open Map Focus</p>
<p>### Place Details</p>
<p>- Pop-up or screen with address, hours, contact when available, review snippets (if enrichment configured), and match explanation; close via Close, Escape, or outside click<br />
- Link to Why This Pick analysis; show sources and last update<br />
- Save to Favorites or Dismiss with confirmation</p>
<p>### Match Classification</p>
<p>- Fit score: Green (strong match), Yellow (partial / trade-offs), Red (weak / conflicts with hard constraints) — with text label and description<br />
- Place readiness: Green (likely open / reachable), Yellow (uncertain hours or distance), Red (closed / unreachable / data missing) — with text label and description<br />
- Color alone is never enough</p>
<p>### Places MCP — eat-places-mcp</p>
<p>- Built-in MCP that resolves location and retrieves nearby dining options and place details<br />
- Normalizes provider data; flags stale, missing, or conflicting hours and ratings<br />
- Returns standardized place identity, distance, open status when known, sources, last update, and confidence</p>
<p>### Decision Alerts</p>
<p>- Show warnings on Option Cards and Place Details<br />
- Cover closed now, long travel time, incomplete hours, allergen uncertainty, and conflicting review signals<br />
- Clearly highlight when a top pick becomes weaker after refresh</p>
<p>### Favorites &amp; History</p>
<p>- Save liked places; hide repeatedly dismissed ones for a cooling-off period<br />
- Show recent decisions with what was chosen and whether the user marked “went / skipped”<br />
- Allow re-run of a past decision with updated live place status</p>
<p>### Decision Analytics Agent — what2eat-agent</p>
<p>- Analyzes candidates using eat-places-mcp and food-pref-rag<br />
- Considers preferences, constraints, distance, open status, weather (if available), party size, and budget<br />
- Distinguishes confirmed place facts, assessments, and suggestions; never presents guesses as menu or allergen facts</p>
<p>### Why This Pick</p>
<p>- Screen for the selected option: match reasons, trade-offs, alternatives, sources, last update, and confidence<br />
- Chat about the selected place or “what else nearby?” (selection stays in conversation context)<br />
- Agent prompt stored in a separate, version-controlled file</p>
<p>### Group Mode</p>
<p>- Collect short preference votes from multiple participants (same session)<br />
- Merge hard constraints (union of excludes); rank by shared likes<br />
- Show disagreement notes when the group cannot converge</p>
<p>### Food Preference RAG — food-pref-rag</p>
<p>- Knowledge base of cuisine pairings, meal-timing heuristics, and common dietary constraint patterns<br />
- Load generic knowledge at app launch; load locale/cuisine notes on demand for a new city or cuisine family<br />
- Prefer well-sourced references; each item includes source and dates when available<br />
- Never treat RAG content as medical or legal dietary advice</p>
<p>### Data Quality</p>
<p>- Always show when place and review information was last updated<br />
- Flag stale, incomplete, unavailable, or conflicting data; distinguish user preference, place fact, and model suggestion<br />
- AI recommendations must not be presented as official restaurant commitments or health guidance<br />
- One provider failure must not take down the whole app</p>
<p>### Performance</p>
<p>- Show last-known favorites immediately while nearby search loads<br />
- Meet latency targets for decide-now, search, details, and AI responses<br />
- Cache with last-updated time; never label cached open/closed status as guaranteed real-time<br />
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls</p>
<p>## Success looks like</p>
<p>A user can set preferences once, get a small set of suitable options quickly, understand why each pick fits (and what is uncertain), ask follow-up questions in natural language, and leave ready to go—while still checking the restaurant’s own menu, hours, and allergen information before ordering.</p>
<p>[/terminal]</div>
</div>
<p>[/vc_column_text][/vc_tta_section][vc_tta_section title="Where2Play" tab_id="1784882163566-c214ad10-b875"][vc_column_text css=""]</p>
<div class="sdd-lesson sdd-setup-guide sdd-lesson-tab-body" style="max-width: none; width: 100%; box-sizing: border-box;">
<div class="sdd-lesson-card" style="width: 100%; box-sizing: border-box; margin: 0; padding: 22px 24px; background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%); border: 1px solid #b8d4ea; border-radius: 10px; box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);">
<div class="sdd-lesson-card__head" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin-bottom: 14px;">
<h4 class="sdd-step-title" style="margin: 0;">Where2Play — Business requirements</h4>
</div>
<p>[terminal markdown]</p>
<p># Where2Play — Business Requirements</p>
<p>## What it is</p>
<p>Where2Play is an AI-assisted activity and outing finder. It helps people decide where to play—parks, indoor play spaces, sports courts, family attractions, and casual hangouts—based on location, weather, time available, age group, and mood. It combines LLMs, agents, MCP services, maps/places data, and optional review enrichment. It does not book tickets, process payments, or replace venue rules, safety notices, or official hours.</p>
<p>## Who it’s for</p>
<p>Primarily families, friends, and small groups looking for “something to do nearby” with clear constraints (kids’ ages, rain, short window). Solo users planning a walk or light activity may also use it.</p>
<p>## How it fits together</p>
<p>- **Web app** — account, play profile, “find something” flow, saved places, outing plans, and explanation views. The browser talks only to the app backend.<br />
- **play-places-mcp** — geocodes the user area and retrieves nearby venues / POIs, hours, and basic place details from approved map and places providers (Google Maps / AMap / Maps MCP; optional Tripadvisor Terra enrichment); may attach local weather when relevant.<br />
- **where2play-agent** — ranks outing options using MCP data plus RAG knowledge; separates place facts, assessments, and suggestions.<br />
- **play-context-rag** — activity-type heuristics, weather suitability, and age-band notes for the agent.</p>
<p>## Features</p>
<p>### User Account</p>
<p>- Register a new user (name, email, optional photo, default city/area, password)<br />
- Log in with email and password<br />
- Reset password via email<br />
- Header in the top-right corner of authenticated pages: “Hello, [Username]” + avatar + Logout</p>
<p>### Play Profile</p>
<p>- Capture preferred activity types (park, playground, museum, sports, indoor soft play, scenic walk), energy level, budget band, and mobility notes (stroller-friendly, step-free when user-stated)<br />
- Save age bands for household members (ranges only; no medical data required)<br />
- Edit profile anytime; show last-updated time on the profile</p>
<p>### Find Something</p>
<p>- Start from current location (or pinned area) + time budget + weather-aware toggle + optional mood text<br />
- Apply open-now / still-open-for-N-minutes filters when hours are available<br />
- Return a short ranked list of places or outing ideas; allow reshuffle with the same constraints<br />
- Block empty results with a clear reason (too narrow filters, bad weather for outdoor-only, provider failure)</p>
<p>### Place Cards</p>
<p>- Show recommended places in a responsive grid or list, sorted by fit then distance<br />
- Each card shows name, activity tags, distance/ETA when available, indoor/outdoor, weather fit, open status, and clear placeholders when data is missing<br />
- Click a card to open Place Details; click an area name to open Area Snapshot</p>
<p>### Place Details</p>
<p>- Pop-up or screen with address, hours, suitable age notes (heuristic), review snippets when enrichment is configured, and match explanation; close via Close, Escape, or outside click<br />
- Link to Why This Outing analysis; show sources and last update<br />
- Save to Favorites or Dismiss with confirmation</p>
<p>### Fit Classification</p>
<p>- Outing fit: Green (strong match), Yellow (partial / trade-offs), Red (weak / conflicts with hard constraints) — with text label and description<br />
- Conditions: Green (weather and hours look fine), Yellow (marginal weather or uncertain hours), Red (closed / severe weather / unreachable) — with text label and description<br />
- Color alone is never enough</p>
<p>### Places / Conditions MCP — play-places-mcp</p>
<p>- Built-in MCP that resolves location and retrieves nearby play-relevant places and, when useful, local weather summary<br />
- Normalizes provider data; flags stale, missing, or conflicting hours and ratings<br />
- Returns standardized place identity, distance, indoor/outdoor when known, sources, last update, and confidence</p>
<p>### Outing Alerts</p>
<p>- Show warnings on Place Cards and Place Details<br />
- Cover closing soon, rain/heat advisories for outdoor picks, incomplete hours, and long travel vs time budget<br />
- Clearly highlight when a top pick becomes weaker after refresh</p>
<p>### Favorites &amp; Outing Plans</p>
<p>- Save liked places; group into a simple outing plan (ordered stops + optional buffer time)<br />
- Show recent outings with went / skipped feedback<br />
- Allow re-run of a past search with updated weather and open status</p>
<p>### Outing Analytics Agent — where2play-agent</p>
<p>- Analyzes candidates using play-places-mcp and play-context-rag<br />
- Considers activity preference, age bands, weather, distance, open status, indoor/outdoor, and time budget<br />
- Distinguishes confirmed place facts, assessments, and suggestions; never presents guesses as safety certifications or official age limits</p>
<p>### Why This Outing</p>
<p>- Screen for the selected option: match reasons, weather notes, trade-offs, nearby alternatives, sources, last update, and confidence<br />
- Chat about the selected place or “what if it rains?” (selection stays in conversation context)<br />
- Agent prompt stored in a separate, version-controlled file</p>
<p>### Area Snapshot</p>
<p>- Screen for the selected area or cluster: density of play options, weather summary, notable constraints, sources, last update, and confidence<br />
- Chat about the selected area (area stays in conversation context)<br />
- Agent prompt stored in a separate, version-controlled file</p>
<p>### Group Mode</p>
<p>- Collect short votes from multiple participants (same session): activity type, energy, indoor/outdoor preference<br />
- Merge hard constraints; rank by shared fit<br />
- Show disagreement notes when the group cannot converge</p>
<p>### Play Context RAG — play-context-rag</p>
<p>- Knowledge base of activity-type heuristics, weather suitability patterns, and age-band outing notes<br />
- Load generic knowledge at app launch; load locale notes on demand for a new city or venue type<br />
- Prefer well-sourced references; each item includes source and dates when available<br />
- Never treat RAG content as medical, childcare, or legal safety advice</p>
<p>### Data Quality</p>
<p>- Always show when place and weather information was last updated<br />
- Flag stale, incomplete, unavailable, or conflicting data; distinguish user preference, place fact, and model suggestion<br />
- AI recommendations must not be presented as official venue commitments or safety guarantees<br />
- One provider failure must not take down the whole app</p>
<p>### Performance</p>
<p>- Show last-known favorites immediately while nearby search and weather load<br />
- Meet latency targets for find-something, details, area snapshot, and AI responses<br />
- Cache with last-updated time; never label cached open/closed or weather as guaranteed real-time<br />
- Use timeouts, retries, and fallbacks; avoid unnecessary repeated API/MCP/RAG/LLM calls</p>
<p>## Success looks like</p>
<p>A user can set play preferences once, get a small set of suitable nearby outings quickly, understand weather and time trade-offs with sources and confidence, ask follow-up questions in natural language, and leave ready to go—while still checking the venue’s own hours, rules, and safety notices before arriving.</p>
<p>[/terminal]</div>
</div>
<p>[/vc_column_text][/vc_tta_section][/vc_tta_tabs][vc_column_text css=""]</p>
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
<p>[terminal]<br />
# Tech stack &amp; dependencies</p>
<p>Shared across projects. Copy secrets into `.env.local` only — never commit real key values or `.env.local`. Product behavior belongs in each project’s requirements doc, not here.</p>
<p>## Stack</p>
<p>| Category | Tech | Version |<br />
| --- | --- | --- |<br />
| Framework | Next.js (App Router) | 16.2.11 |<br />
| UI / language | React · TypeScript | 19.2.4 · 5.9.3 |<br />
| Styles | Tailwind CSS | 4.3.1 |<br />
| State / forms | React Query · Zustand · RHF + Zod + `@hookform/resolvers` | 5.101.1 · 5.0.14 · 7.80.0 + 4.4.3 + latest |<br />
| Storage | Local JSON (`data/`) — no DB | — |<br />
| AI | `openai` SDK → DashScope (Qwen) compatible-mode · optional OpenAI | 6.39.0 |<br />
| Test | Vitest · RTL · Playwright | 4.1.9 · 16.3.2 · 1.61.1 |</p>
<p>Rules: minimal dependencies; prefer platform and stdlib; **no database** (local JSON under `data/` only unless a project spec says otherwise). Pick only the third-party capabilities a product needs — do not wire every service below by default.</p>
<p>## Minimum dependencies policy</p>
<p>- Use as few dependencies as possible — prefer the platform, stdlib, and existing stack before adding packages.<br />
- Keep the architecture clean: no optional libs “just in case.”</p>
<p>## 3rd party capabilities and API</p>
<p>### OpenAI Chat capability: gpt-5.4</p>
<p>- API Configuration<br />
- Model-name=`gpt-5.4`<br />
- Host=`api.openai.com`<br />
- API-Key=`OPENAI_API_KEY`<br />
- Base_URL=`https://api.openai.com/v1`<br />
- Technical highlights<br />
- Endpoint: OpenAI `/chat/completions` via `openai` SDK (`gpt-5.4`)<br />
- Param: `max_completion_tokens` (**not** `max_tokens`)<br />
- On failure: return error to caller for component error + retry — never silent empty success<br />
- Product behavior: see project requirements doc</p>
<p>### OpenAI Image capability: gpt-image-1.5</p>
<p>- API Configuration<br />
- Model-name=`gpt-image-1.5`<br />
- Host=`api.openai.com`<br />
- API-Key=`OPENAI_API_KEY`<br />
- Base_URL=`https://api.openai.com/v1`<br />
- Technical highlights<br />
- Endpoint: OpenAI `/images` via `openai` SDK (`gpt-image-1.5`) — generation and/or edit per project<br />
- Params (when supported): e.g. `size: "1024x1536"`, `quality: "low"` — use only API-documented sizes; never invent dimensions<br />
- **Performance tuning (≤20s component target; soft UI tip ~10s — see Performance):**<br />
- Keep **`quality: "low"`** and documented portrait size only — do not escalate quality or dimensions for “better” output<br />
- Request **`n: 1`**; no parallel duplicate image calls for the same logical output<br />
- **Downscale reference images on the server** before edit (e.g. cap long edge ~1024px, sensible JPEG/WebP)<br />
- **Short, structured prompts** — task summary only; avoid repeating long context already shown in UI<br />
- **Do not serialise** dependent text LLM and image on one critical path when text is already available — return text first, image immediately after when applicable<br />
- Server route: reuse a single `openai` client; outbound **HTTP timeout ~25s** — do **not** implement a separate **10s hard abort** while the UI still shows progress<br />
- On slow upstream: keep the request alive until timeout/error; surface “more time is needed” from the client after ~10s (per Performance) — never map a server cut-off to the word “Timeout”<br />
- Retry: **one** explicit user-triggered retry max per attempt path; do not auto-retry in a loop inside 20s<br />
- On failure: return error to caller — never silent empty image<br />
- Product behavior: see project requirements doc</p>
<p>### Google Maps Platform capability: Maps Platform</p>
<p>- API Configuration<br />
- Platform=`Google Maps Platform`<br />
- Host=`maps.googleapis.com`<br />
- API-Key=`GOOGLE_MAPS_API_KEY`<br />
- Project=`118711167241` (example workspace project — use your own in production)<br />
- Base_URL=per API (Places · Geocoding · Directions · Time Zone REST; Maps JavaScript · Embed via server-issued config)<br />
- Technical highlights<br />
- APIs: Places nearby search, Geocoding (reverse / forward), Directions, Time Zone, Maps JavaScript, Embed<br />
- Do **not** add `NEXT_PUBLIC_GOOGLE_MAPS_API_KEY` — use a single `GOOGLE_MAPS_API_KEY` (server Embed/config only; place photos via server proxy when needed; no Maps key in client `img` URLs)<br />
- Direct Google access may be blocked in mainland China — see region table and Maps MCP / AMap<br />
- On failure: return error to caller — never silent empty success<br />
- Product behavior: see project requirements doc</p>
<p>### Open-Meteo capability: forecast</p>
<p>- API Configuration<br />
- Service=`Open-Meteo`<br />
- Host=`api.open-meteo.com`<br />
- API-Key=none<br />
- Base_URL=`https://api.open-meteo.com/v1`<br />
- Technical highlights<br />
- Endpoint: `GET /forecast`<br />
- Params (example): `current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m`<br />
- On failure: return error to caller — never silent empty success<br />
- Product behavior: see project requirements doc</p>
<p>### Tripadvisor Terra capability: Terra API</p>
<p>- API Configuration<br />
- Service=`Tripadvisor Terra`<br />
- Host=`terra.tripadvisor.com`<br />
- API-Key=`TRIPADVISOR_API_KEY` (header `X-API-Key`)<br />
- Base_URL=`https://terra.tripadvisor.com/api` (env `TRIPADVISOR_BASE_URL`)<br />
- Technical highlights<br />
- Endpoints: `GET /locations/nearby` · `GET /locations/{id}` · `GET /locations/{id}/reviews`<br />
- Params: `lat` + `lon` (not `latLong`); `radius`; `unit=KM` (uppercase)<br />
- Do **not** call Content API host `api.content.tripadvisor.com` with Terra key — Terra host only<br />
- Flatten localized name/review fields to plain strings before returning to UI<br />
- On failure: return error to caller or omit enrichment — never silent broken UI<br />
- Product behavior: see project requirements doc</p>
<p>### Resend capability: transactional email</p>
<p>- API Configuration<br />
- Service=`Resend` (or SMTP)<br />
- Host=Resend API or `SMTP_URL`<br />
- API-Key=`RESEND_API_KEY` (or `SMTP_URL` for SMTP)<br />
- Base_URL=per Resend / SMTP provider docs<br />
- Technical highlights<br />
- Transactional email (e.g. password reset, notifications)<br />
- On failure: return error to caller — do not claim send success without provider ack<br />
- Product behavior: see project requirements doc</p>
<p>### Finnhub capability: market data</p>
<p>- API Configuration<br />
- Service=`Finnhub`<br />
- Host=`finnhub.io`<br />
- API-Key=`FINNHUB_API_KEY` (query param `token`)<br />
- Base_URL=`https://finnhub.io/api/v1`<br />
- Technical highlights<br />
- Stock quotes, company news, market calendar, basic financials · free tier · [docs](https://finnhub.io/docs/api)<br />
- Example: `GET /quote?symbol=AAPL&amp;token=…`<br />
- On failure: return error to caller — never silent empty success<br />
- Product behavior: see project requirements doc</p>
<p>### Pandorium MCP capability: Streamable HTTP MCP</p>
<p>- API Configuration<br />
- Service=`Pandorium MCP`<br />
- Host=`pandorium.app`<br />
- API-Key=none<br />
- Base_URL=`https://pandorium.app/mcp` (env `PANDORIUM_MCP_URL`)<br />
- Technical highlights<br />
- Transport: Streamable HTTP (JSON-RPC POST, SSE `data:` responses)<br />
- Tools (examples): `tools/list`, `get_planet_positions`, `calculate_natal_chart`, `get_current_transits`<br />
- Natal / transit tools require `birthData` plus timezone — do not call with date of birth alone<br />
- On failure: return error to caller — never silent empty success<br />
- Docs: [pandorium-mcp](https://github.com/Naitellos/pandorium-mcp)<br />
- Product behavior: see project requirements doc</p>
<p>### TCGdex capability: Pokémon TCG catalog</p>
<p>- API Configuration<br />
- Service=`TCGdex`<br />
- Host=`api.tcgdex.net`<br />
- API-Key=none<br />
- Base_URL=`https://api.tcgdex.net/v2/{lang}` (e.g. `…/en/cards/{id}`, search `…/en/cards?name=…`)<br />
- Technical highlights<br />
- Catalog, sets, images, market prices (TCGPlayer USD, Cardmarket EUR), short price trends<br />
- Open-source · [docs](https://tcgdex.dev/)<br />
- On failure: return error to caller — never silent empty success<br />
- Product behavior: see project requirements doc</p>
<p>## Environment</p>
<p>Copy keys into `.env.local` (gitignored; do not commit). Do not hardcode in source.</p>
<p>```env<br />
# LLM<br />
DASHSCOPE_API_KEY=<br />
OPENAI_API_KEY=<br />
OPENAI_BASE_URL=https://api.openai.com/v1<br />
OPENAI_CHAT_MODEL=gpt-5.4<br />
OPENAI_IMAGE_MODEL=gpt-image-1.5</p>
<p># Maps<br />
GOOGLE_MAPS_API_KEY=</p>
<p># Places / email / finance<br />
TRIPADVISOR_API_KEY=<br />
TRIPADVISOR_BASE_URL=https://terra.tripadvisor.com/api<br />
RESEND_API_KEY=<br />
FINNHUB_API_KEY=</p>
<p># MCP / optional<br />
PANDORIUM_MCP_URL=https://pandorium.app/mcp</p>
<p># No key: Open-Meteo, Pandorium (default URL), TCGdex<br />
```</p>
<p>## Performance</p>
<p>**Latency (all components — one contract only):**</p>
<p>- Soft tip: after ~**10s**, show “more time is needed” while work continues (never the word “Timeout”)<br />
- Target: each component ready within **≤20s**<br />
- Do **not** implement a separate conflicting 10s hard timeout that abandons the component early without a user-visible state</p>
<p>**Loading strategy (all components):**</p>
<p>- Fetch in **parallel** across independent components<br />
- **Stream / render** each piece as it completes — do not block the whole view on the slowest component<br />
- Show **per-component** tips and progress while work is pending</p>
<p>**Fallbacks:**</p>
<p>- Use **local fallbacks** only when upstream fails or the component is still empty after the user-visible wait path<br />
- Do **not** silently swap to a fallback at ~10s while the UI still implies live generation</p>
<p>## Implementation pitfalls (must follow)</p>
<p>Cross-check when implementing against the project requirements doc:</p>
<p>| Area | Contract |<br />
| --- | --- |<br />
| **Chat** | Use `max_completion_tokens` — **not** `max_tokens` on OpenAI-compatible chat surfaces |<br />
| **Image (OpenAI)** | Documented sizes and `quality: low` only when applicable; never silent image failure; see Performance tuning under OpenAI Image |<br />
| **Image (DashScope)** | Native multimodal generation endpoint — do not assume OpenAI `/images` params map 1:1; use documented size/quality only; see Performance tuning under DashScope Image |<br />
| **Maps** | Single server `GOOGLE_MAPS_API_KEY` — no `NEXT_PUBLIC_*`; mainland China → AMap or Maps MCP |<br />
| **Tripadvisor** | Terra host only; flatten localized strings before UI |<br />
| **Latency** | Soft tip ~10s · target ready ≤20s — **one contract only** (see Performance — all components) |<br />
| **Secrets** | Env vars only in `.env.local` — never commit real keys in specs or repo |</p>
<p>[/terminal]</div>
</div>
<p>[/vc_column_text][vc_column_text css=""]</p>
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
<p>[terminal markdown]<br />
# Install the required dependencies according to tech-spec.md<br />
# and verify that the required third-party API/MCP/service dependencies are available<br />
[/terminal]</div>
</div>
<p>[/vc_column_text][vc_column_text css=""]</p>
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ Back to top</a></div>
<p>[/vc_column_text][vc_column_text css=""]</p>
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works/en/home-en/">Back to Home</a></div>
<p>[/vc_column_text][/vc_column][/vc_row]</p>
