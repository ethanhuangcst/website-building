<?php
/**
 * ============================================
 * 排除 Post 和 Portfolio 及其所有关联 Taxonomy 不受 Polylang 翻译影响
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * ============================================
 */

/**
 * 从 Polylang 中排除 Post Types
 */
function pll_exclude_post_types($types, $is_settings) {
    $exclude = array('post', 'portfolio');
    foreach ($exclude as $type) {
        if (isset($types[$type])) {
            unset($types[$type]);
        }
    }
    return $types;
}
add_filter('pll_get_post_types', 'pll_exclude_post_types', 10, 2);


/**
 * 从 Polylang 中排除 Post 和 Portfolio 关联的所有 Taxonomy
 * - Post: category (分类), post_tag (标签), post_format
 * - Portfolio: portfolio_category, portfolio_tag, portfolio_skill 等（视主题而定）
 */
function pll_exclude_taxonomies($taxonomies, $is_settings) {
    // Post 的默认 taxonomy
    $post_taxonomies = array(
        'category',      // 文章分类
        'post_tag',      // 文章标签
        'post_format',   // 文章格式
    );

    // Portfolio 的 taxonomy（Roneous 主题常用，按需增减）
    $portfolio_taxonomies = array(
        'portfolio_category',  // 作品集分类
        'portfolio_tag',       // 作品集标签
        'portfolio_skill',     // 作品集技能/分类
        'tlg_portfolio_category',
        'tlg_portfolio_tag',
        'tlg_portfolio_skill',
    );

    // 合并所有需要排除的 taxonomy
    $all_excluded = array_merge($post_taxonomies, $portfolio_taxonomies);

    foreach ($all_excluded as $tax) {
        if (isset($taxonomies[$tax])) {
            unset($taxonomies[$tax]);
        }
    }

    return $taxonomies;
}
add_filter('pll_get_taxonomies', 'pll_exclude_taxonomies', 10, 2);
