<?php
/**
 * ============================================
 * 排除 Post、Portfolio、Team 及其所有关联 Taxonomy 不受 Polylang 翻译影响
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * ============================================
 */

/**
 * 从 Polylang 翻译中排除指定 Post Types
 */
function pll_exclude_post_types($types, $is_settings) {
    $exclude = array(
        'post',       // 文章
        'portfolio',  // 作品集
        'team',       // 团队成员
    );
    foreach ($exclude as $type) {
        if (isset($types[$type])) {
            unset($types[$type]);
        }
    }
    return $types;
}
add_filter('pll_get_post_types', 'pll_exclude_post_types', 10, 2);


/**
 * 从 Polylang 翻译中排除指定 Taxonomy
 */
function pll_exclude_taxonomies($taxonomies, $is_settings) {
    $exclude = array(
        // --- Post 的默认 Taxonomy ---
        'category',      // 文章分类
        'post_tag',      // 文章标签
        'post_format',   // 文章格式

        // --- Portfolio 的 Taxonomy（Roneous 主题） ---
        'portfolio_category',
        'portfolio_tag',
        'portfolio_skill',
        'tlg_portfolio_category',
        'tlg_portfolio_tag',
        'tlg_portfolio_skill',

        // --- Team 的 Taxonomy（如有）---
        'team_group',
        'team_department',
    );

    foreach ($exclude as $tax) {
        if (isset($taxonomies[$tax])) {
            unset($taxonomies[$tax]);
        }
    }

    return $taxonomies;
}
add_filter('pll_get_taxonomies', 'pll_exclude_taxonomies', 10, 2);


/**
 * 确保 Post/Portfolio/Team 的 URL 不带语言前缀
 */
function remove_language_prefix_for_excluded_types($url, $lang) {
    global $post;

    if (!$post) return $url;

    $excluded = array('post', 'portfolio', 'team');

    if (in_array($post->post_type, $excluded)) {
        $url = str_replace('/' . $lang->slug . '/', '/', $url);
    }

    return $url;
}
add_filter('pll_post_type_link', 'remove_language_prefix_for_excluded_types', 10, 2);


/**
 * 让未翻译的内容在所有语言下都可见（不隐藏，不重定向）
 */
function show_all_posts_in_any_language($query) {
    if (!is_admin() && $query->is_main_query()) {
        $query->set('pll_show_all', true);
    }
}
add_action('pre_get_posts', 'show_all_posts_in_any_language');
