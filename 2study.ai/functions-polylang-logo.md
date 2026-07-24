<?php
/**
 * ============================================
 * 多语言 Logo 切换 — 使用 WordPress Options 管理
 * 无需 Polylang 字符串翻译功能
 *
 * 【更新 Logo 操作】
 * 后台 → 设置 → 多语言 Logo 设置
 * 直接填写6个URL保存即可，零代码修改
 *
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * ============================================
 */

/**
 * 在后台添加"多语言 Logo 设置"页面
 */
function polylang_logo_settings_page() {
    add_options_page(
        '多语言 Logo 设置',
        '多语言 Logo',
        'manage_options',
        'polylang-logo-settings',
        'polylang_logo_settings_page_html'
    );
}
add_action('admin_menu', 'polylang_logo_settings_page');


/**
 * 注册设置字段并保存
 */
function polylng_logo_register_settings() {
    // 注册选项组
    register_setting('polylang_logo_group', 'pl_logo_dark_zh');
    register_setting('polylang_logo_group', 'pl_logo_dark_tc');
    register_setting('polylang_logo_group', 'pl_logo_dark_en');
    register_setting('polylang_logo_group', 'pl_logo_light_zh');
    register_setting('polylang_logo_group', 'pl_logo_light_tc');
    register_setting('polylang_logo_group', 'pl_logo_light_en');

    // 初始化默认值（仅在首次）
    add_option('pl_logo_dark_zh',   'https://2study.ai/wp-content/uploads/2026/04/logo.dark_.sc_.488x150.png');
    add_option('pl_logo_dark_tc',   'https://2study.ai/wp-content/uploads/2026/04/logo.dark_.tc_.488x150.png');
    add_option('pl_logo_dark_en',   'https://2study.ai/wp-content/uploads/2026/06/logo.dark_.en_.488x150.woodensword.png');
    update_option('pl_logo_dark_en',  'https://2study.ai/wp-content/uploads/2026/06/logo.dark_.en_.488x150.woodensword.png');
    add_option('pl_logo_light_zh',  'https://2study.ai/wp-content/uploads/2026/04/logo.light_.sc_.488x150.png');
    add_option('pl_logo_light_tc',  'https://2study.ai/wp-content/uploads/2026/04/logo.light_.tc_.488x150.png');
    add_option('pl_logo_light_en',  'https://2study.ai/wp-content/uploads/2026/06/logo.light-.en_.488x150.woodensword.png.png');
    update_option('pl_logo_light_en', 'https://2study.ai/wp-content/uploads/2026/06/logo.light-.en_.488x150.woodensword.png.png');
}
add_action('admin_init', 'polylng_logo_register_settings');


/**
 * 渲染设置页面 HTML
 */
function polylang_logo_settings_page_html() {
?>
<div class="wrap">
    <h1>多语言 Logo 设置</h1>
    <p>在此处更新各语言的 Logo 图片链接。更新后无需改任何代码，刷新前台即可生效。</p>

    <form method="post" action="options.php">
        <?php settings_fields('polylang_logo_group'); ?>

        <table class="form-table">
            <tr>
                <th colspan="3"><strong style="font-size:16px;">🌑 深色背景 Logo (Dark)</strong></th>
            </tr>
            <tr>
                <td width="120">简体中文</td>
                <td><input type="text" name="pl_logo_dark_zh" value="<?php echo esc_attr(get_option('pl_logo_dark_zh')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_dark_zh')){echo '<img src="'.esc_attr(get_option('pl_logo_dark_zh')).'" style="max-height:40px;">';} ?></td>
            </tr>
            <tr>
                <td>繁體中文</td>
                <td><input type="text" name="pl_logo_dark_tc" value="<?php echo esc_attr(get_option('pl_logo_dark_tc')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_dark_tc')){echo '<img src="'.esc_attr(get_option('pl_logo_dark_tc')).'" style="max-height:40px;">';} ?></td>
            </tr>
            <tr>
                <td>English</td>
                <td><input type="text" name="pl_logo_dark_en" value="<?php echo esc_attr(get_option('pl_logo_dark_en')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_dark_en')){echo '<img src="'.esc_attr(get_option('pl_logo_dark_en')).'" style="max-height:40px;">';} ?></td>
            </tr>

            <tr><td colspan="3">&nbsp;</td></tr>

            <tr>
                <th colspan="3"><strong style="font-size:16px;">☀️ 浅色背景 Logo (Light)</strong></th>
            </tr>
            <tr>
                <td>简体中文</td>
                <td><input type="text" name="pl_logo_light_zh" value="<?php echo esc_attr(get_option('pl_logo_light_zh')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_light_zh')){echo '<img src="'.esc_attr(get_option('pl_logo_light_zh')).'" style="max-height:40px;">';} ?></td>
            </tr>
            <tr>
                <td>繁體中文</td>
                <td><input type="text" name="pl_logo_light_tc" value="<?php echo esc_attr(get_option('pl_logo_light_tc')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_light_tc')){echo '<img src="'.esc_attr(get_option('pl_logo_light_tc')).'" style="max-height:40px;">';} ?></td>
            </tr>
            <tr>
                <td>English</td>
                <td><input type="text" name="pl_logo_light_en" value="<?php echo esc_attr(get_option('pl_logo_light_en')); ?>" style="width:100%;max-width:500px;"></td>
                <td><?php if(get_option('pl_logo_light_en')){echo '<img src="'.esc_attr(get_option('pl_logo_light_en')).'" style="max-height:40px;">';} ?></td>
            </tr>
        </table>

        <?php submit_button('保存设置'); ?>
    </form>
</div>
<?php
}


/**
 * 输出 JS：根据当前语言自动替换 Logo
 */
function polylang_logo_switcher_script() {
?>
<script>
(function() {
    var logos = {
        zh:     { dark: '<?php echo esc_js(get_option('pl_logo_dark_zh')); ?>',
                  light:'<?php echo esc_js(get_option('pl_logo_light_zh')); ?>' },
        zh_TW:  { dark: '<?php echo esc_js(get_option('pl_logo_dark_tc')); ?>',
                  light:'<?php echo esc_js(get_option('pl_logo_light_tc')); ?>' },
        en:     { dark: '<?php echo esc_js(get_option('pl_logo_dark_en')); ?>',
                  light:'<?php echo esc_js(get_option('pl_logo_light_en')); ?>' }
    };

    function getLang() {
        var hl = document.documentElement.getAttribute('lang') || '';
        var hlc = hl.toLowerCase();
        // 繁體中文：匹配 tw, tc, hk, zh-tw, zh-hk 等
        if (/^(tw|tc|hk)$/.test(hlc) || /-(tw|tc|hk)/.test(hlc)) return 'zh_TW';
        // 简体中文：cn, zh, zh-cn, zh_cn
        if (hlc === 'zh' || hlc === 'cn' || hlc === 'zh-cn' || hlc === 'zh_cn') return 'zh';
        // 英文
        if (hlc === 'en') return 'en';
        // 兜底：取第一段
        return hl.split('-')[0].toLowerCase();
    }

    function updateLogo() {
        var lang = getLang();
        var urls = logos[lang] || logos.zh;

        var el;
        el = document.querySelector('.logo.logo-dark');  if (el && urls.dark)  el.src = urls.dark;
        el = document.querySelector('.logo.logo-light'); if (el && urls.light) el.src = urls.light;
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', updateLogo);
    } else {
        updateLogo();
    }

    /* ===== 滚动显隐 + 语言切换 Logo =====
     * - 页面顶端(scrollY=0)时隐藏Logo（避免与Hero标题重复）
     * - 一旦滚动(scrollY>0)立即显示Logo
     * - 深色/浅色背景的 dark/light 切换交给主题自身处理
     * - 语言切换：根据当前语言替换对应图片
     */
    (function() {
        var allLogos = document.querySelectorAll('.logo');
        if (!allLogos.length) return;

        function switchLanguageLogo() {
            var lang = getLang();
            var urls = logos[lang] || logos.zh;
            allLogos.forEach(function(el) {
                // 根据当前是 dark 还是 light logo 选择对应 URL
                var isLight = el.classList.contains('logo-light');
                var url = isLight ? urls.light : urls.dark;
                if (url && el.src !== url) el.src = url;
            });
        }

        function onScroll() {
            var atTop = window.scrollY < 5; // 容差5px
            allLogos.forEach(function(el) {
                el.style.opacity = atTop ? '0' : '1';
                el.style.pointerEvents = atTop ? 'none' : 'auto';
            });
        }

        switchLanguageLogo();
        onScroll();

        window.addEventListener('scroll', function() {
            requestAnimationFrame(onScroll);
        }, { passive: true });

        // 语言切换后重新加载 logo 图片
        document.addEventListener('click', function(e) {
            var link = e.target.closest('a[href*=".2study.ai"], a[href*="tw."], a[href*="en."]');
            if (link) setTimeout(switchLanguageLogo, 500);
        });
    })();
})();
</script>
<?php
}
add_action('wp_footer', 'polylang_logo_switcher_script');
