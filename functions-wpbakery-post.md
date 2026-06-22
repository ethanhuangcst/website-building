<?php
/**
 * ============================================
 * 让 Post（文章）支持 WPBakery 页面生成器编辑
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * ============================================
 */

add_action('vc_before_init', function() {
    vc_set_default_editor_post_types(array('page', 'post'));
});
