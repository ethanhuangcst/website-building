<?php
// ============================================
// functions.php 追加内容 — 允许上传字体文件格式
// 将以下代码添加到当前主题（或子主题）的 functions.php 末尾
// ============================================

/**
 * 允许媒体库上传字体文件格式 (.woff2 / .ttf / .otf)
 */
function allow_font_upload($mimes) {
    $mimes['woff'] = 'font/woff';
    $mimes['woff2'] = 'font/woff2';
    $mimes['ttf'] = 'font/ttf';
    $mimes['otf'] = 'font/otf';
    return $mimes;
}
add_filter('upload_mimes', 'allow_font_upload');
