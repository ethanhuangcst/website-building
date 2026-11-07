# sdd.works — WordPress Customization Reference

**Site:** https://sdd.works  
**Platform:** WordPress + Roneous theme (same family as 2study.ai)  
**Page Builder:** WPBakery  
**Custom Code:** WPCode PHP / CSS snippets  

---

## Files

| File | Purpose | Where to paste |
|---|---|---|
| `functions-terminal.md` | `[terminal]` shortcode (same UI as 2study.ai) | WPCode → PHP → Auto Insert → Run Everywhere |
| `functions-root-redirect.md` | Root `/` → `/en/home-en/` (301) | WPCode → PHP → Auto Insert → Run Everywhere |
| `css/lesson-left-align.css` | Left-align lesson title / buttons / tabs on portfolio singles | Appearance → Customize → Additional CSS |
| `../cn-lesson1.md` | Challenge 1 portfolio content (WPBakery shortcodes) | Edit portfolio → WPBakery Text / Backend Editor |

---

## Enable WPBakery on Portfolio

**WPBakery Page Builder → Role Manager → Post types → check Portfolio**

Or extend the post-types PHP snippet to include `portfolio`.

---

## `[terminal]` shortcode

After the WPCode snippet is active:

```
[terminal lang="bash"]node --version[/terminal]
```

Renders a plain terminal-style block: white monospaced text on `#1e1e1e`, no syntax colors, **Copy Code** top-right.

---

## Left alignment (portfolio lesson pages)

Roneous single-portfolio templates often center body content. Apply `css/lesson-left-align.css`, and in the page:

1. Wrap title / buttons in `<div class="sdd-lesson">…</div>`
2. Set tabs: `[vc_tta_tabs alignment="left" el_class="sdd-lesson-tabs"]`

---

## How to apply cn-lesson1.md

1. Ensure `[terminal]` snippet is active  
2. Paste Additional CSS from `css/lesson-left-align.css`  
3. Open the portfolio item **挑战1 – SDD 初体验**  
4. WPBakery → Backend / Text editor → replace content with `cn-lesson1.md`  
5. Update / Publish → hard-refresh the front-end page  

---

## Homepage: `/` → `/en/home-en/`

**Problem:** `https://sdd.works/` still shows the old front page (WP page id 4711). The English hub is `https://sdd.works/en/home-en/`.

**Fix (pick one):**

1. **WPCode (recommended)** — Paste `functions-root-redirect.md` as a new PHP snippet, activate, then **LiteSpeed → Purge All**.
2. **WordPress admin** — **Settings → Reading → Your homepage displays → A static page** → Homepage = the **home-en** page (slug `/en/home-en/`). Update, purge cache.

Check:

```bash
curl -sI https://sdd.works/ | grep -i location
# Location: https://sdd.works/en/home-en/
```
