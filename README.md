# 2study.ai — WordPress Customization Reference

**Site:** https://2study.ai
**Platform:** WordPress + Roneous theme (by Thelogician)
**Page Builder:** WPBakery
**i18n:** Polylang (languages: zh-CN, zh-TW, en)
**Code Snippets:** Managed via WPCode plugin

---

## Stack

| Layer | Tool |
|---|---|
| CMS | WordPress |
| Theme | Roneous (Thelogician) |
| Page Builder | WPBakery Page Builder |
| Multilingual | Polylang |
| Custom Code | WPCode PHP Snippets |
| Fonts | Noto Sans SC / Noto Sans TC (Google Fonts) |

---

## Files in This Repo

All `.md` files (except this README) contain code to be pasted into WordPress — either as WPCode snippets or in the theme's Additional CSS / functions.php.

### PHP Snippets (WPCode → PHP Snippet → Auto Insert → Run Everywhere)

| File | Purpose |
|---|---|
| `functions-polylang-exclude.md` | Excludes `post`, `portfolio`, `team` post types and their taxonomies from Polylang translation; removes language prefix from their URLs; shows untranslated content in all languages |
| `functions-polylang-exclude-team.md` | Standalone version: excludes only `team` post type from Polylang |
| `functions-polylang-logo.md` | Multilingual logo switcher — adds a Settings page (Settings → 多语言 Logo) to manage 6 logo URLs (dark/light × zh/tc/en); outputs JS to swap logos on page load and scroll |
| `functions-font-upload.md` | Allows uploading `.woff`, `.woff2`, `.ttf`, `.otf` font files via the Media Library |
| `functions-wpbakery-post.md` | Enables WPBakery editor for `post` post type (in addition to `page`) |
| `functions-stepper.md` | Custom Setup Stepper shortcode block with progress bar, accordion steps, callout boxes, and terminal code blocks with copy button |

### CSS

| File | Purpose |
|---|---|
| `additional.css.md` | Full Additional CSS (Appearance → Customize → Additional CSS): typography overrides (Noto Sans), WeChat QR modal, language switcher nav styling, SDD table styles, checklist styles |
| `current.additional.css` | Current live snapshot of Additional CSS |
| `css/sdd-sticky-sidebar.css` | Sticky sidebar CSS for SDD tool pages |

### JavaScript

| File | Purpose |
|---|---|
| `js/sdd-sticky-sidebar.js` | Sticky sidebar JS for SDD tool pages |

### Page Content (WPBakery shortcodes)

| File | Purpose |
|---|---|
| `pages/home.md` | Home page WPBakery shortcode content — sections: hero, collections, portfolio, events, blog, join_us, about, team, WeChat modal |
| `pages/collections.md` | Collections page WPBakery shortcode content |

### Posts

| File | Purpose |
|---|---|
| `posts/sdd.md` | SDD (Software Design Document) tool post content |

---

## Key Customizations

### Multilingual Logo
- Settings page: WP Admin → Settings → 多语言 Logo
- 6 logo slots: dark/light × zh-CN / zh-TW / en
- JS auto-swaps logo on page load based on `<html lang>` attribute
- Logo hides at scroll position 0 (top of page), shows on scroll

### Polylang Configuration
- Pages and `page` post type: fully translated per language
- `post`, `portfolio`, `team`: shared across all languages (no translation, no language prefix in URL)

### Stepper Shortcode
Usage in WPBakery Text/HTML block:
```
[setup_stepper]
  [step title="Step Title"]
    Content here
    [step_tip]Green tip box[/step_tip]
    [step_warn]Yellow warning box[/step_warn]
    [step_info]Blue info box[/step_info]
    [terminal lang="bash"]your command here[/terminal]
  [/step]
[/setup_stepper]
```

### Brand Colors
- Primary accent: `#10b8d2`
- Dark text: `#1d1d1f`
- Light background text: `#f5f5f7`

---

## How to Apply Changes

1. **PHP snippets** → WP Admin → WPCode → Add New → PHP Snippet → Auto Insert → Run Everywhere
2. **Additional CSS** → WP Admin → Appearance → Customize → Additional CSS
3. **Page content** → Edit page in WPBakery → switch to Text editor → paste shortcodes
4. **Logo URLs** → WP Admin → Settings → 多语言 Logo