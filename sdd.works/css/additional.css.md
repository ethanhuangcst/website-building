.wp-block-table table,
.wp-block-table th,
.wp-block-table td {
    border: 1px solid #ddd !important;
    border-collapse: collapse;
}

/* ===== WeChat modal ===== */

.wechat-modal {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 99999;
    background: rgba(0, 0, 0, 0.72);
    padding: 20px;
}

.wechat-modal.is-active {
    display: block;
}

.wechat-modal-content {
    position: relative;
    max-width: 360px;
    margin: 8vh auto 0;
    background: #fff;
    padding: 28px 24px 24px;
    text-align: center;
    border-radius: 8px;
}

.wechat-close {
    position: absolute;
    top: 8px;
    right: 10px;
    border: 0;
    background: transparent;
    font-size: 28px;
    line-height: 1;
    cursor: pointer;
    color: #333;
    padding: 0;
}

#wechat-modal-body p {
    margin: 0 0 12px;
    color: #333;
    font-size: 15px;
    line-height: 1.6;
}

#wechat-modal-body img {
    max-width: 220px;
    height: auto;
    display: block;
    margin: 0 auto;
}

/* ===== 顶部菜单统一：16px + 垂直居中 ===== */

.nav-bar .menu {
    display: flex !important;
    align-items: center !important;
}

.nav-bar .menu > li {
    display: flex !important;
    align-items: center !important;
    height: 40px !important;
    position: relative !important;
}

.nav-bar .menu > li > a {
    display: inline-flex !important;
    align-items: center !important;
    height: 40px !important;
    padding: 0 12px !important;
    margin: 0 !important;

    font-family: inherit !important;
    font-size: 16px !important;
    font-style: normal !important;
    font-weight: 400 !important;
    line-height: 1 !important;
    letter-spacing: 0 !important;
    color: #1d1d1f !important;

    text-decoration: none !important;
    text-transform: none !important;
    background: transparent !important;
    box-shadow: none !important;
    vertical-align: middle !important;
}

.nav-bar .menu > li > a span,
.nav-bar .menu > li > a {
    line-height: 1 !important;
}

.nav-bar .menu > li > a img {
    display: block !important;
    vertical-align: middle !important;
}

/* ===== Language switcher ===== */

@media (min-width: 768px) {

    /* 主菜单统一对齐 */
    .nav-bar ul[id^="menu-menu-"] {
        display: flex !important;
        align-items: center !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li {
        display: flex !important;
        align-items: center !important;
        height: 40px !important;
        position: relative !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li > a {
        display: inline-flex !important;
        align-items: center !important;
        height: 40px !important;
        line-height: 1 !important;
    }

    /* ===== 当前语言 ===== */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a {
        display: inline-flex !important;
        align-items: center !important;
        gap: 8px !important;
        height: 40px !important;
        padding: 0 12px !important;
        margin: 0 !important;
        background: transparent !important;
        border: 0 !important;
        box-shadow: none !important;
        text-decoration: none !important;
        text-transform: none !important;

        font-family: inherit !important;
        font-size: 16px !important;
        font-style: normal !important;
        font-weight: 400 !important;
        line-height: 1 !important;
        letter-spacing: 0 !important;
        color: #1d1d1f !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a img {
        width: 26px !important;
        height: 18px !important;
        display: block !important;
        object-fit: cover !important;
        border-radius: 2px !important;
        border: 0.5px solid rgba(0,0,0,0.12) !important;
        margin: 0 !important;
        flex: 0 0 26px !important;
    }

    /* 顶部当前语言代码：根据 html lang 判断 */
    html[lang^="zh-CN"] .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        content: "CN" !important;
    }

    html[lang^="zh-TW"] .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        content: "TW" !important;
    }

    html[lang^="zh-HK"] .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        content: "HK" !important;
    }

    html[lang^="en"] .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        content: "EN" !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        display: inline-block !important;
        font-family: inherit !important;
        font-size: 16px !important;
        font-style: normal !important;
        font-weight: 400 !important;
        line-height: 1 !important;
        color: #1d1d1f !important;
        letter-spacing: 0 !important;
        vertical-align: middle !important;
        margin-left: 0 !important;
    }

    /* 去掉主题箭头 */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::before {
        content: none !important;
        display: none !important;
    }

    /* ===== 下拉容器 ===== */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav {
        position: absolute !important;
        top: calc(100% + 4px) !important;
        left: 50% !important;
        transform: translateX(-50%) !important;

        width: 86px !important;
        min-width: 86px !important;
        max-width: 86px !important;

        padding: 5px !important;
        margin: 0 !important;

        background: rgba(255,255,255,0.98) !important;
        border: 0.5px solid rgba(0,0,0,0.08) !important;
        border-radius: 12px !important;
        box-shadow: 0 8px 20px rgba(0,0,0,0.08) !important;
        overflow: visible !important;
    }

    /* hover bridge */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav::before {
        content: "" !important;
        position: absolute !important;
        top: -6px !important;
        left: 0 !important;
        right: 0 !important;
        height: 6px !important;
        background: transparent !important;
        display: block !important;
    }

    /* 下拉项 */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li {
        margin: 0 !important;
        padding: 0 !important;
        background: transparent !important;
        border: 0 !important;
        box-shadow: none !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a {
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        gap: 8px !important;

        width: 76px !important;
        min-width: 76px !important;
        max-width: 76px !important;
        height: 32px !important;

        padding: 0 8px !important;
        margin: 0 !important;

        background: transparent !important;
        border: 0 !important;
        border-radius: 8px !important;
        box-shadow: none !important;
        text-decoration: none !important;
        text-transform: none !important;

        font-family: inherit !important;
        font-size: 14px !important;
        font-style: normal !important;
        font-weight: 400 !important;
        line-height: 1 !important;
        letter-spacing: 0 !important;
        color: #6e6e73 !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a img {
        width: 20px !important;
        height: 14px !important;
        display: block !important;
        object-fit: cover !important;
        border-radius: 2px !important;
        border: 0.5px solid rgba(0,0,0,0.12) !important;
        margin: 0 !important;
        flex: 0 0 20px !important;
    }

    /* 下拉语言代码：根据实际 class 判断 */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li.lang-item-cn > a::after {
        content: "CN" !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li.lang-item-tw > a::after {
        content: "TW" !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li.lang-item-hk > a::after {
        content: "HK" !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li.lang-item-en > a::after {
        content: "EN" !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a::after {
        display: inline-block !important;
        font-family: inherit !important;
        font-size: 14px !important;
        font-style: normal !important;
        font-weight: 400 !important;
        line-height: 1 !important;
        color: #6e6e73 !important;
        letter-spacing: 0 !important;
        vertical-align: middle !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a:hover {
        background: rgba(0,0,0,0.05) !important;
        color: #1d1d1f !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav .current-lang > a {
        background: rgba(0,0,0,0.06) !important;
        color: #1d1d1f !important;
    }

    /* 彻底清掉主题 submenu 的斜体/旧宽度 */
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child ul,
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child li,
    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child a {
        text-shadow: none !important;
        font-style: normal !important;
    }
}

@media (max-width: 767px) {
    .wechat-modal-content {
        max-width: 300px;
        margin-top: 12vh;
        padding: 22px 18px 18px;
    }

    #wechat-modal-body img {
        max-width: 200px;
    }

    .nav-bar .menu > li {
        height: 36px !important;
    }

    .nav-bar .menu > li > a {
        height: 36px !important;
        font-size: 16px !important;
        font-style: normal !important;
        font-weight: 400 !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a {
        font-family: inherit !important;
        font-size: 16px !important;
        font-style: normal !important;
        font-weight: 400 !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a img {
        width: 24px !important;
        height: 16px !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > a::after {
        font-family: inherit !important;
        font-size: 16px !important;
        font-style: normal !important;
        font-weight: 400 !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav {
        width: 82px !important;
        min-width: 82px !important;
        max-width: 82px !important;
        padding: 5px !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a {
        width: 72px !important;
        min-width: 72px !important;
        max-width: 72px !important;
        height: 32px !important;
        padding: 0 8px !important;
        font-family: inherit !important;
        font-size: 14px !important;
        font-style: normal !important;
        font-weight: 400 !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a img {
        width: 20px !important;
        height: 14px !important;
    }

    .nav-bar ul[id^="menu-menu-"] > li.menu-item-has-children:last-child > ul.subnav > li > a::after {
        font-family: inherit !important;
        font-size: 14px !important;
        font-style: normal !important;
        font-weight: 400 !important;
    }
}


/* ===== 强制所有表格显示网格线 ===== */
table {
    border-collapse: collapse !important;
    width: 100%;
}

table th,
table td {
    border: 1px solid #d9d9d9 !important;
    padding: 12px !important;
    text-align: left;
    vertical-align: top;
}

/* 表头浅灰背景 */
table th {
    background: #f7f7f7;
}

/* ===== Lesson / portfolio left-align ===== */
/* Fixes Roneous single-portfolio centering for lesson pages. */

.sdd-lesson,
.sdd-lesson * {
    text-align: left !important;
}

.sdd-lesson {
    max-width: 960px;
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif;
    line-height: 1.75;
    color: #222;
}

.sdd-lesson h1,
.sdd-lesson h2,
.sdd-lesson p {
    text-align: left !important;
}

/* Unify lesson headings — theme H1 is large/light; force same look for H1–H4 */
.sdd-lesson h1,
.sdd-lesson h2,
.sdd-lesson h3,
.sdd-lesson h4,
.sdd-lesson .sdd-step-title,
.sdd-setup-guide h1,
.sdd-setup-guide h2,
.sdd-setup-guide h3,
.sdd-setup-guide h4,
.sdd-setup-guide .sdd-step-title {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', Arial, sans-serif !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    font-style: normal !important;
    letter-spacing: normal !important;
    line-height: 1.4 !important;
    color: #1d1d1f !important;
    margin: 24px 0 12px !important;
    text-align: left !important;
}

.sdd-lesson h1:first-child,
.sdd-lesson h4:first-child,
.sdd-lesson .sdd-step-title:first-child {
    margin-top: 0 !important;
}

.sdd-lesson .btn,
.sdd-lesson a.btn {
    display: inline-block;
    text-align: center !important; /* button label stays centered inside the button */
}

/* WPBakery tabs: force left alignment of tab headers + panels */
.sdd-lesson-tabs.vc_tta-tabs,
.sdd-lesson-tabs .vc_tta-tabs-container,
.sdd-lesson-tabs .vc_tta-tabs-list,
.sdd-lesson-tabs .vc_tta-panel-body,
.sdd-lesson-tabs .vc_tta-title-text {
    text-align: left !important;
}

.sdd-lesson-tabs .vc_tta-tabs-container {
    display: block !important;
    margin-left: 0 !important;
    margin-right: auto !important;
    float: none !important;
}

.sdd-lesson-tabs .vc_tta-tabs-list {
    display: flex !important;
    justify-content: flex-start !important;
    float: none !important;
    margin-left: 0 !important;
}

/* Broader override if theme centers the whole portfolio article */
body.single-portfolio .main-container .post-content,
body.single-portfolio article .post-content,
body.single-portfolio .project-content {
    text-align: left !important;
}

/* ===== [terminal] — hide duplicate Copy buttons ===== */
/* Keep only .ss-terminal > .ss-terminal-copy; hide buttons injected onto <pre> */
.ss-terminal .copy-code-btn,
.ss-terminal .code-block-wrap > button,
.ss-terminal-code button {
	display: none !important;
}

.ss-terminal > .ss-terminal-copy,
.ss-terminal-bar .ss-terminal-copy {
	display: inline-flex !important;
}

/* Plain [terminal]: white monospace on #1e1e1e (override theme code colors) */
.sdd-lesson .ss-terminal,
.sdd-setup-guide .ss-terminal {
	background: #1e1e1e !important;
}

.sdd-lesson .ss-terminal-code,
.sdd-setup-guide .ss-terminal-code,
.sdd-lesson .ss-terminal-code code,
.sdd-setup-guide .ss-terminal-code code,
.sdd-lesson .ss-terminal-code code *,
.sdd-setup-guide .ss-terminal-code code * {
	color: #ffffff !important;
	background: transparent !important;
	font-family: Consolas, 'Courier New', Courier, monospace !important;
}

.sdd-setup-guide .ss-terminal pre.ss-terminal-code {
	margin: 0 !important;
	border: none !important;
}

/* ===== SDD tables ===== */
.sdd-table-wrap {
    width: 100%;
    overflow-x: auto;
    margin: 12px 0 20px;
}

.sdd-table {
    width: 100%;
    border-collapse: collapse !important;
    table-layout: auto;
}

.sdd-table thead th {
    background: #f5f5f7;
    color: #6e6e73;
    font-weight: 600;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    padding: 12px 16px;
    border-bottom: 1px solid #e5e5ea;
    border-right: 1px solid #e5e5ea;
    text-align: left;
    white-space: nowrap;
}

.sdd-table thead th:last-child {
    border-right: none;
}

.sdd-table tbody td {
    padding: 12px 16px;
    border-bottom: 1px solid #e5e5ea;
    border-right: 1px solid #e5e5ea;
    vertical-align: middle;
    color: #1d1d1f;
}

.sdd-table tbody td:last-child {
    border-right: none;
}

.sdd-table tbody tr:last-child td {
    border-bottom: none;
}

/* ===== SDD checklist ===== */
.sdd-checklist {
    margin: 6px 0 0;
}

.sdd-checklist .sdd-check-check,
.sdd-checklist .sdd-check-empty,
.sdd-checklist .sdd-check-cross {
    display: block;
    padding-left: 28px;
    position: relative;
    font-size: 14px;
    line-height: 1.8;
}

.sdd-checklist .sdd-check-check::before,
.sdd-checklist .sdd-check-empty::before,
.sdd-checklist .sdd-check-cross::before {
    content: "";
    position: absolute;
    left: 0;
    top: 4px;
    width: 20px;
    height: 20px;
    background: #fff;
    border: 2px solid #c7c7cc;
    border-radius: 4px;
}

.sdd-checklist .sdd-check-check::after {
    content: "✓";
    position: absolute;
    left: 0;
    top: 4px;
    width: 20px;
    height: 20px;
    font-size: 13px;
    font-weight: 600;
    color: #1d1d1f;
    text-align: center;
    line-height: 20px;
}

.sdd-checklist .sdd-check-cross::after {
    content: "✕";
    position: absolute;
    left: 0;
    top: 4px;
    width: 20px;
    height: 20px;
    font-size: 13px;
    font-weight: 600;
    color: #1d1d1f;
    text-align: center;
    line-height: 20px;
}

/* ===== SDD setup guide layout ===== */
.vc_tta-panels-container .vc_tta-panel-body {
    background: #ffffff !important;
}

/* ===== SDD callout boxes (team doc, team steps) ===== */
.sdd-callout {
    margin-left: 0 !important;
    margin-right: 0 !important;
    padding: 14px 16px;
    background: #f5f5f7;
    border-radius: 6px;
    line-height: 1.65;
    text-align: left !important;
    box-sizing: border-box;
    width: 100%;
    max-width: 100%;
    clear: both;
}

.sdd-callout-yellow {
    border-left: 4px solid #fec41c;
}

.sdd-callout-teal {
    border-left: 4px solid #10b8d2;
}

.sdd-callout ol,
.sdd-callout ul {
    margin: 0;
    padding-left: 1.25em;
}

/* WPBakery lesson tabs — card frame + tab bar */
.sdd-lesson-tabs.vc_tta-container,
.vc_tta-container.sdd-lesson-tabs,
.sdd-lesson-tabs.vc_tta {
    border: 1px solid #e5e5ea !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    background: #ffffff !important;
    box-shadow: 0 2px 8px rgba(65, 66, 96, 0.06);
    margin: 0 0 20px !important;
    box-sizing: border-box;
    width: 100%;
    max-width: 100%;
}

.sdd-lesson-tabs .vc_tta-tabs-container {
    background: #f5f5f7 !important;
    border-bottom: 1px solid #e5e5ea !important;
}

.sdd-lesson-tabs .vc_tta-panels-container {
    background: #ffffff !important;
    border: none !important;
}

.sdd-lesson-tabs .vc_tta-panel-body {
    padding: 18px 20px !important;
}

.sdd-lesson-tabs .vc_tta-panel-body .wpb_text_column > .wpb_wrapper {
    padding-left: 0 !important;
    padding-right: 0 !important;
}

.sdd-lesson-tabs .vc_tta-panel-body .vc_column-inner {
    padding-left: 0 !important;
    padding-right: 0 !important;
}

/* Tab body: fill panel width (default .sdd-lesson caps at 960px) */
.sdd-lesson-tabs .vc_tta-panel-body .sdd-lesson-tab-body,
.sdd-lesson-tabs .vc_tta-panel-body .sdd-setup-guide.sdd-lesson,
.sdd-lesson-tabs .vc_tta-panel-body .sdd-lesson.sdd-setup-guide {
    max-width: none !important;
    width: 100% !important;
    box-sizing: border-box;
}

.sdd-lesson-tabs .sdd-lesson-card,
.sdd-lesson-tabs .sdd-git-windows {
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box;
}

/* Miro block sits below tabs — match tab panel / card frame width */
.sdd-miro-section.sdd-lesson-tab-body,
.sdd-miro-section.sdd-lesson {
    max-width: none !important;
    width: 100% !important;
    box-sizing: border-box;
}

.sdd-lesson-card--miro {
    padding-bottom: 0 !important;
    overflow: hidden;
}

.sdd-miro-embed {
    display: block;
    width: calc(100% + 48px);
    max-width: calc(100% + 48px);
    margin: 0 -24px;
    line-height: 0;
}

.sdd-miro-iframe,
.sdd-lesson-card--miro iframe {
    display: block;
    width: 100% !important;
    max-width: 100% !important;
    height: min(72vh, 640px);
    min-height: 480px;
    border: 0 !important;
    margin: 0;
    border-radius: 0 0 9px 9px;
    vertical-align: top;
}

/* ===== Lesson tab section cards (en-lesson1, etc.) ===== */

.sdd-lesson-card {
    margin: 28px 0;
    padding: 22px 24px;
    width: 100%;
    max-width: 100%;
    box-sizing: border-box;
    background: linear-gradient(160deg, #eef6fc 0%, #f8f9fb 55%, #f5f5f7 100%);
    border: 1px solid #b8d4ea;
    border-radius: 10px;
    box-shadow: 0 1px 3px rgba(0, 60, 120, 0.06);
}

/* en-lesson1 cards also carry inline styles for WP paste; keep rules in sync */

.sdd-lesson-card:first-child {
    margin-top: 0;
}

.sdd-lesson-card:last-child {
    margin-bottom: 0;
}

.sdd-lesson-card__head {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 12px;
    margin-bottom: 14px;
}

.sdd-lesson-card__head .sdd-sub-title,
.sdd-lesson-card__head .sdd-step-title {
    margin: 0 !important;
}

.sdd-lesson-card__badge {
    display: inline-block;
    padding: 5px 14px;
    background: #0078d4;
    color: #fff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    border-radius: 999px;
    box-shadow: 0 1px 2px rgba(0, 120, 212, 0.35);
}

.sdd-lesson-card__inset {
    margin: 0 0 18px;
    padding: 12px 14px;
    background: rgba(255, 255, 255, 0.72);
    border-radius: 6px;
    color: #414260;
    line-height: 1.65;
    font-size: 15px;
}

.sdd-lesson-card__warn {
    margin: 16px 0 0;
    padding: 14px 16px;
    background: #fec41c;
    color: #414260;
    border-radius: 6px;
    line-height: 1.75;
    font-size: 15px;
    font-weight: 500;
}

.sdd-lesson-card ol.sdd-lesson-card__steps {
    margin: 0;
    padding-left: 1.25rem;
    color: #1d1d1f;
    line-height: 1.75;
    font-size: 15px;
}

.sdd-lesson-card ol.sdd-lesson-card__steps li {
    margin-bottom: 14px;
}

.sdd-lesson-card ol.sdd-lesson-card__steps li:last-child {
    margin-bottom: 0;
}

.sdd-lesson-card > img,
.sdd-lesson-card img.alignnone,
.sdd-lesson-card img.size-full,
.sdd-lesson-card img.aligncenter {
    border-radius: 8px;
    border: 1px solid #e5e5ea;
}

.sdd-setup-guide pre {
    width: 100% !important;
    max-width: none !important;
    box-sizing: border-box !important;
}

.sdd-setup-guide img {
    width: 100% !important;
    max-width: none !important;
    height: auto !important;
    display: block !important;
}

/* Prevent WP alignleft/alignright from wrapping bullets beside screenshots */
.sdd-lesson img.alignleft,
.sdd-lesson img.alignright,
.sdd-setup-guide img.alignleft,
.sdd-setup-guide img.alignright,
.sdd-lesson img.alignnone,
.sdd-setup-guide img.alignnone {
    float: none !important;
    display: block !important;
    clear: both !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
    max-width: 100% !important;
    height: auto !important;
}

.sdd-lesson ul,
.sdd-setup-guide ul,
.sdd-lesson h4,
.sdd-setup-guide h4 {
    clear: both;
}

/* ===== SDD — 返回首页按钮 ===== */
.sdd-btn-home {
    display: inline-block;
    padding: 9px 32px;
    background: #fff;
    color: #e69b00 !important;
    border: 1.5px solid #e69b00 !important;
    border-radius: 6px;
    text-decoration: none;
    font-size: 14px;
    font-weight: 400;
    transition: background 0.25s ease, color 0.25s ease;
}

.sdd-btn-home:hover {
    background: #e69b00 !important;
    color: #fff !important;
}

/* ===== Hide portfolio page-header breadcrumb (Home / Portfolio / …) ===== */
body.single-portfolio .breadcrumb,
body.single-portfolio .breadcrumbs,
body.single-portfolio .page-title .breadcrumb,
body.single-portfolio .page-title nav,
body.single-portfolio .title-wrapper .breadcrumb,
body.single-portfolio .page-title-content .breadcrumb,
body.single-portfolio .page-title p,
body.single-portfolio .page-title .lead {
    display: none !important;
}

/* Back to top / 返回顶部 → #page-top (account for sticky header) */
#page-top {
    scroll-margin-top: 100px;
}

/* ===== Home credit + LinkedIn QR (right-aligned to portfolio .container) ===== */
.sdd-home-credit-wrap.container,
.container.sdd-home-credit-wrap {
    display: block;
    width: 100%;
    margin-left: auto;
    margin-right: auto;
    box-sizing: border-box;
}

.sdd-home-credit {
    display: flex;
    flex-direction: row;
    align-items: center;
    justify-content: flex-end;
    gap: 20px;
    width: 100%;
    max-width: 100%;
    margin: 28px 0 8px;
    padding: 16px 0 8px;
    box-sizing: border-box;
    border-top: 1px solid #e5e5ea;
    text-align: right;
}

.sdd-home-credit__name {
    margin: 0;
    font-size: 14px;
    font-weight: 500;
    letter-spacing: 0.02em;
    color: #6e6e73;
    line-height: 1.4;
    white-space: nowrap;
}

.sdd-home-credit__qr {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    margin: 0;
    padding: 10px;
    background: #f5f5f7;
    border: 1px solid #e5e5ea;
    border-radius: 10px;
    box-shadow: none;
}

.sdd-home-credit__qr-img,
.sdd-home-credit .sdd-home-credit__qr-img,
.sdd-home-credit img {
    display: block !important;
    float: none !important;
    width: 96px !important;
    height: 96px !important;
    max-width: 96px !important;
    margin: 0 !important;
    padding: 0 !important;
    border: 0 !important;
    border-radius: 6px;
    /* Crop baked-in "Linked-in" header from the PNG if present */
    object-fit: cover;
    object-position: center 72%;
    background: #fff;
}

.sdd-home-credit__qr-label {
    margin: 0;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: none;
    color: #1d1d1f;
    line-height: 1;
}

@media (max-width: 767px) {
    .sdd-home-credit {
        justify-content: center;
        flex-wrap: wrap;
        gap: 12px;
        margin-top: 28px;
        text-align: center;
    }
}

/* ===== Learn: Scrum in SDD (/en/learn/, page-id-5073) ===== */
/* Wrappers fill the iframe. Three columns share that width. Tiles follow the column. */
body.page-id-5073,
body.page-id-5073 .main-container,
body.page-id-5073 .tlg-page-wrapper,
body.page-id-5073 .wpb-content-wrapper,
body.page-id-5073 .vc_row,
body.page-id-5073 .vc_row > .container,
body.page-id-5073 .vc_row > .container > .row,
body.page-id-5073 .vc_column_container,
body.page-id-5073 .vc_column-inner,
body.page-id-5073 .wpb_wrapper,
body.page-id-5073 section.projects,
body.page-id-5073 section.projects > .container,
body.page-id-5073 .project-content {
    width: 100%;
    max-width: 100%;
    height: auto;
    margin-left: 0;
    margin-right: 0;
    padding-left: 0;
    padding-right: 0;
    box-sizing: border-box;
    background-color: #fafafa;
}

body.page-id-5073 .vc_row {
    padding: 0 !important;
}

body.page-id-5073 .project-content {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 10px;
    height: auto !important;
}

body.page-id-5073 .project-content::before,
body.page-id-5073 .project-content::after {
    content: none;
    display: none;
}

body.page-id-5073 .project-content > .project {
    position: static !important;
    top: auto !important;
    left: auto !important;
    transform: none !important;
    float: none;
    width: auto;
    max-width: none;
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body.page-id-5073 .project .image-box,
body.page-id-5073 .project img,
body.page-id-5073 .project .background-image {
    display: block;
    width: 100%;
    max-width: 100%;
    height: auto;
    margin: 0;
    vertical-align: top;
}

.sdd-plan-frame {
    display: none !important;
}

.sdd-plan-hover:hover .sdd-plan-frame,
.sdd-plan-hover:focus-within .sdd-plan-frame {
    display: block !important;
    position: fixed !important;
    z-index: 100000 !important;
    top: 50% !important;
    right: 16px !important;
    bottom: auto !important;
    left: auto !important;
    width: 900px !important;
    max-width: calc(100vw - 32px) !important;
    max-height: 90vh !important;
    overflow: auto;
    margin: 0;
    padding: 8px;
    background: #ffffff;
    border: 1px solid #e5e5ea;
    border-radius: 10px;
    box-shadow: 0 12px 32px rgba(65, 66, 96, 0.18);
    transform: translateY(-50%) !important;
}

.sdd-plan-shot {
    display: block !important;
    width: 100% !important;
    max-width: 100% !important;
    height: auto !important;
    margin: 0 !important;
    border-radius: 6px;
}

@media (max-width: 800px) {
    .sdd-plan-hover:hover .sdd-plan-frame,
    .sdd-plan-hover:focus-within .sdd-plan-frame {
        top: auto !important;
        right: 12px !important;
        bottom: 12px !important;
        left: 12px !important;
        width: auto !important;
        max-height: 70vh !important;
        transform: none !important;
    }
}


