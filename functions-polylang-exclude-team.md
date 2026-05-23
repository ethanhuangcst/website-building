<?php
/**
 * ============================================
 * 仅排除 Team Members 不受 Polylang 翻译影响
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * ============================================
 */

/**
 * 从 Polylang 翻译中排除 Team Members (team)
 */
function exclude_team_from_polylang($types, $is_settings) {
    if (isset($types['team'])) {
        unset($types['team']);
    }
    return $types;
}
add_filter('pll_get_post_types', 'exclude_team_from_polylang', 10, 2);
add_filter('pll_get_taxonomies', 'exclude_team_from_polylang', 10, 2);


/**
 * 可选：确保 Team 的 URL 不带语言前缀
 */
function remove_language_prefix_for_team($url, $lang) {
    global $post;

    if (!$post) return $url;

    if ($post->post_type === 'team') {
        $url = str_replace('/' . $lang->slug . '/', '/', $url);
    }

    return $url;
}
add_filter('pll_post_type_link', 'remove_language_prefix_for_team', 10, 2);
