<?php
/**
 * ============================================
 * Custom Stepper Block — 安装工具引导
 * 
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 * 
 * 短代码：
 *   [setup_stepper]           — 父容器，包裹所有步骤
 *   [step title="xxx"]        — 单个步骤（支持嵌套短代码）
 *   [step_tip]                — 绿色提示框
 *   [step_warn]               — 黄色警告框
 *   [step_info]               — 蓝色信息框
 *   [terminal lang="bash"]    — 终端代码块（带复制按钮）
 * 
 * 示例用法：
 * [setup_stepper]
 *   [step title="电脑配置"]
 *     <p>推荐配置：8GB+ RAM、SSD</p>
 *     [step_tip]macOS 12+ 或 Windows 10+ WSL2[/step_tip]
 *   [/step]
 *   [step title="安装工具"]
 *     [terminal lang="bash"]brew install git[/terminal]
 *   [/step]
 *   [step title="Hello World"]
 *     [terminal lang="bash"]npx create-next-app@latest my-app[/terminal]
 *   [/step]
 * [/setup_stepper]
 * ============================================
 */

if ( ! defined( 'ABSPATH' ) ) exit;

/* ────────────────────────────────────────────
   全局变量：收集步骤数据（供进度条渲染用）
   ──────────────────────────────────────────── */
global $stepper_steps;
$stepper_steps = array();

/* ────────────────────────────────────────────
   [step] — 单个步骤短代码
   ──────────────────────────────────────────── */
function stepper_step_shortcode( $atts, $content = null ) {
    global $stepper_steps;

    $atts = shortcode_atts( array(
        'title' => '',
    ), $atts, 'step' );

    $index   = count( $stepper_steps ) + 1;
    $stepper_steps[] = array(
        'title' => $atts['title'],
        'index' => $index,
    );

    $is_active = ( 1 === $index ) ? ' is-active' : '';
    $is_first  = ( 1 === $index ) ? ' is-first' : '';

    ob_start();
    ?>
    <div class="ss-step<?php echo esc_attr( $is_active . $is_first ); ?>" data-step="<?php echo esc_attr( $index ); ?>">
        <div class="ss-step-header" role="button" tabindex="0" aria-expanded="<?php echo 1 === $index ? 'true' : 'false'; ?>">
            <span class="ss-step-num"><?php echo esc_html( $index ); ?></span>
            <span class="ss-step-title"><?php echo esc_html( $atts['title'] ); ?></span>
            <span class="ss-step-chevron">
                <svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M5 7.5L10 12.5L15 7.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </span>
        </div>
        <div class="ss-step-body" <?php echo 1 !== $index ? 'style="display:none"' : ''; ?>>
            <div class="ss-step-content">
                <?php echo do_shortcode( $content ); ?>
            </div>
            <?php if ( $index > 1 ) : ?>
            <button class="ss-prev-btn" data-goto="<?php echo esc_attr( $index - 1 ); ?>">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M10 3L5 8L10 13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
                上一步
            </button>
            <?php endif; ?>
        </div>
    </div>
    <?php
    return ob_get_clean();
}
add_shortcode( 'step', 'stepper_step_shortcode' );


/* ────────────────────────────────────────────
   [setup_stepper] — 父容器短代码
   ──────────────────────────────────────────── */
function setup_stepper_shortcode( $atts, $content = null ) {
    global $stepper_steps;
    $stepper_steps = array(); // 重置

    // 先处理子短代码（填充 $stepper_steps）
    $steps_html = do_shortcode( $content );

    $total = count( $stepper_steps );
    if ( 0 === $total ) return '';

    ob_start();
    ?>
    <div class="setup-stepper" data-total="<?php echo esc_attr( $total ); ?>">
        <!-- ── 进度条 ── -->
        <div class="ss-progress">
            <?php foreach ( $stepper_steps as $i => $s ) : ?>
                <?php
                    $state = ( 0 === $i ) ? 'active' : 'pending';
                    $is_last = ( $i === $total - 1 );
                ?>
                <div class="ss-progress-node <?php echo esc_attr( $state ); ?>" data-step="<?php echo esc_attr( $s['index'] ); ?>">
                    <div class="ss-progress-circle">
                        <span class="ss-progress-num"><?php echo esc_html( $s['index'] ); ?></span>
                        <svg class="ss-progress-check" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M3.5 8.5L6.5 11.5L12.5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
                    </div>
                    <div class="ss-progress-label"><?php echo esc_html( $s['title'] ); ?></div>
                </div>
                <?php if ( ! $is_last ) : ?>
                <div class="ss-progress-line"><div class="ss-progress-line-fill"></div></div>
                <?php endif; ?>
            <?php endforeach; ?>
        </div>

        <!-- ── 步骤内容（手风琴） ── -->
        <div class="ss-steps">
            <?php echo $steps_html; ?>
        </div>

        <!-- ── 底部导航 ── -->
        <div class="ss-nav">
            <button class="ss-nav-btn ss-nav-prev" disabled>
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M10 3L5 8L10 13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
                上一步
            </button>
            <span class="ss-nav-indicator">1 / <?php echo esc_html( $total ); ?></span>
            <button class="ss-nav-btn ss-nav-next">
                下一步
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M6 3L11 8L6 13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
            </button>
        </div>
    </div>
    <?php
    return ob_get_clean();
}
add_shortcode( 'setup_stepper', 'setup_stepper_shortcode' );


/* ────────────────────────────────────────────
   [step_tip] [step_warn] [step_info] — 提示框
   ──────────────────────────────────────────── */
function stepper_callout_shortcode( $atts, $content = null, $tag = '' ) {
    $icons = array(
        'step_tip'  => '<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><circle cx="9" cy="9" r="8" stroke="currentColor" stroke-width="1.6"/><path d="M9 5.5V9" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="9" cy="12.5" r="0.8" fill="currentColor"/></svg>',
        'step_warn' => '<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M9 2L1 16H17L9 2Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 7V10.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="9" cy="13" r="0.8" fill="currentColor"/></svg>',
        'step_info' => '<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><circle cx="9" cy="9" r="8" stroke="currentColor" stroke-width="1.6"/><path d="M7.5 7.5H9V13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M9 13H10.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="9" cy="5.5" r="0.8" fill="currentColor"/></svg>',
    );
    $type  = str_replace( 'step_', '', $tag );
    $icon  = isset( $icons[ $tag ] ) ? $icons[ $tag ] : '';

    return '<div class="ss-callout ss-callout-' . esc_attr( $type ) . '">'
         . '<div class="ss-callout-icon">' . $icon . '</div>'
         . '<div class="ss-callout-text">' . do_shortcode( $content ) . '</div>'
         . '</div>';
}
add_shortcode( 'step_tip',  'stepper_callout_shortcode' );
add_shortcode( 'step_warn', 'stepper_callout_shortcode' );
add_shortcode( 'step_info', 'stepper_callout_shortcode' );


/* ────────────────────────────────────────────
   [terminal] — 终端代码块（带复制按钮）
   ──────────────────────────────────────────── */

/**
 * 还原 WordPress / WPBakery 实体与 wptexturize 字符
 * 覆盖 &#8220; &#8221; &#8230; &#8216; &#8217; 等（有无分号、双重编码）
 */
function stepper_terminal_unescape_code( $code ) {
    $code = (string) $code;

    for ( $i = 0; $i < 3; $i++ ) {
        $decoded = html_entity_decode( $code, ENT_QUOTES | ENT_HTML5, 'UTF-8' );
        if ( $decoded === $code ) {
            break;
        }
        $code = $decoded;
    }

    $map = array(
        "\xe2\x80\x93" => '--',
        "\xe2\x80\x94" => '---',
        '&#8211;'      => '--',
        '&#8211'       => '--',
        '&#8212;'      => '---',
        '&#8212'       => '---',
        '&ndash;'      => '--',
        '&mdash;'      => '---',
        "\xe2\x80\xa6" => '...',
        '&#8230;'      => '...',
        '&#8230'       => '...',
        '&hellip;'     => '...',
        "\xe2\x80\x98" => "'",
        "\xe2\x80\x99" => "'",
        "\xe2\x80\x9a" => "'",
        '&#8216;'      => "'",
        '&#8216'       => "'",
        '&#8217;'      => "'",
        '&#8217'       => "'",
        '&#8218;'      => "'",
        '&#8218'       => "'",
        '&lsquo;'      => "'",
        '&rsquo;'      => "'",
        '&sbquo;'      => "'",
        "\xe2\x80\x9c" => '"',
        "\xe2\x80\x9d" => '"',
        "\xe2\x80\x9e" => '"',
        '&#8220;'      => '"',
        '&#8220'       => '"',
        '&#8221;'      => '"',
        '&#8221'       => '"',
        '&#8222;'      => '"',
        '&#8222'       => '"',
        '&ldquo;'      => '"',
        '&rdquo;'      => '"',
        '&bdquo;'      => '"',
        "\xc2\xa0"     => ' ',
        '&nbsp;'       => ' ',
        '&#160;'       => ' ',
        '&#160'        => ' ',
        '&#038;'       => '&',
        '&#038'        => '&',
        '&#39;'        => "'",
        '&#39'         => "'",
    );
    $code = str_replace( array_keys( $map ), array_values( $map ), $code );

    $code = preg_replace_callback(
        '/&#(\d+);?/',
        static function ( $m ) {
            $n   = (int) $m[1];
            $map = array(
                160  => ' ',
                8211 => '--',
                8212 => '---',
                8216 => "'",
                8217 => "'",
                8218 => "'",
                8220 => '"',
                8221 => '"',
                8222 => '"',
                8230 => '...',
            );
            if ( isset( $map[ $n ] ) ) {
                return $map[ $n ];
            }
            if ( $n > 0 && $n < 128 ) {
                return chr( $n );
            }
            if ( function_exists( 'mb_convert_encoding' ) ) {
                $char = mb_convert_encoding( '&#' . $n . ';', 'UTF-8', 'HTML-ENTITIES' );
                if ( is_string( $char ) && '' !== $char && $char !== '&#' . $n . ';' ) {
                    return $char;
                }
            }
            return $m[0];
        },
        $code
    );

    return $code;
}

function stepper_terminal_shortcode( $atts, $content = null ) {
    $atts = shortcode_atts( array(
        'lang' => 'bash',
    ), $atts, 'terminal' );

    $code = strip_tags( (string) $content );
    $code = trim( $code );
    $code = stepper_terminal_unescape_code( $code );
    $code = htmlspecialchars( $code, ENT_QUOTES, 'UTF-8' );

    $uid = 'term-' . uniqid();

    return '<div class="ss-terminal">'
         . '<div class="ss-terminal-header">'
         . '<span class="ss-terminal-dots"><i></i><i></i><i></i></span>'
         . '<span class="ss-terminal-lang">' . esc_html( strtoupper( $atts['lang'] ) ) . '</span>'
         . '<button class="ss-terminal-copy" data-target="' . esc_attr( $uid ) . '" title="复制代码">'
         . '<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5" stroke="currentColor" stroke-width="1.4"/><path d="M10.5 5.5V3.5C10.5 2.67 9.83 2 9 2H3.5C2.67 2 2 2.67 2 3.5V9C2 9.83 2.67 10.5 3.5 10.5H5.5" stroke="currentColor" stroke-width="1.4"/></svg>'
         . '<span>Copy Code</span>'
         . '</button>'
         . '</div>'
         . '<pre class="ss-terminal-code" id="' . esc_attr( $uid ) . '"><code>' . $code . '</code></pre>'
         . '</div>';
}
add_shortcode( 'terminal', 'stepper_terminal_shortcode' );

/** 禁止对 [terminal] / [setup_stepper] 内容做 wptexturize（避免 ... → &#8230;） */
add_filter( 'no_texturize_shortcodes', function ( $shortcodes ) {
    $shortcodes[] = 'terminal';
    $shortcodes[] = 'setup_stepper';
    $shortcodes[] = 'step';
    return $shortcodes;
} );


/* ────────────────────────────────────────────
   CSS 样式
   ──────────────────────────────────────────── */
function stepper_enqueue_styles() {
    if ( ! is_singular() ) return;
    // 在包含 [setup_stepper] 或 [terminal] 的页面加载
    global $post;
    if ( ! $post || ! ( has_shortcode( $post->post_content, 'setup_stepper' ) || has_shortcode( $post->post_content, 'terminal' ) ) ) return;

    $css = <<<'CSS'
/* ============================================
   Setup Stepper — 2study.ai
   ============================================ */

:root {
    --ss-accent: #10b8d2;
    --ss-accent-light: rgba(16,184,210,0.10);
    --ss-accent-glow: rgba(16,184,210,0.25);
    --ss-bg: #ffffff;
    --ss-bg-code: #1e1e2e;
    --ss-text: #222222;
    --ss-text-muted: #6b7280;
    --ss-border: #e5e7eb;
    --ss-radius: 10px;
    --ss-font: 'SweiGothicCJK-Medium', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, sans-serif;
    --ss-font-mono: 'SF Mono', 'Fira Code', 'JetBrains Mono', Consolas, monospace;
}

.setup-stepper {
    max-width: 800px;
    margin: 0 auto;
    font-family: var(--ss-font);
}

/* ── Progress Bar ── */
.ss-progress {
    display: flex;
    align-items: flex-start;
    padding: 0 8px;
    margin-bottom: 32px;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
}
.ss-progress::-webkit-scrollbar { display: none; }

.ss-progress-node {
    display: flex;
    flex-direction: column;
    align-items: center;
    min-width: 72px;
    cursor: pointer;
    transition: all 0.2s ease;
}

.ss-progress-circle {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 2px solid var(--ss-border);
    background: var(--ss-bg);
    color: var(--ss-text-muted);
    font-size: 14px;
    font-weight: 600;
    transition: all 0.3s ease;
    position: relative;
}

.ss-progress-check {
    display: none;
    color: #fff;
}

.ss-progress-node.active .ss-progress-circle,
.ss-progress-node.completed .ss-progress-circle {
    border-color: var(--ss-accent);
    background: var(--ss-accent);
    color: #fff;
    box-shadow: 0 0 0 4px var(--ss-accent-glow);
}

.ss-progress-node.completed .ss-progress-num { display: none; }
.ss-progress-node.completed .ss-progress-check { display: block; }

.ss-progress-node.active .ss-progress-circle {
    transform: scale(1.1);
}

.ss-progress-label {
    margin-top: 8px;
    font-size: 12px;
    font-weight: 500;
    color: var(--ss-text-muted);
    text-align: center;
    line-height: 1.3;
    max-width: 80px;
    transition: color 0.2s ease;
}

.ss-progress-node.active .ss-progress-label,
.ss-progress-node.completed .ss-progress-label {
    color: var(--ss-accent);
    font-weight: 600;
}

.ss-progress-line {
    flex: 1;
    height: 2px;
    background: var(--ss-border);
    margin-top: 18px;
    min-width: 24px;
    border-radius: 1px;
    overflow: hidden;
}

.ss-progress-line-fill {
    height: 100%;
    width: 0%;
    background: var(--ss-accent);
    transition: width 0.4s ease;
}

.ss-progress-node.completed + .ss-progress-line .ss-progress-line-fill,
.ss-progress-node.completed ~ .ss-progress-line .ss-progress-line-fill {
    width: 100%;
}

/* ── Step Accordion ── */
.ss-step {
    border: 1px solid var(--ss-border);
    border-radius: var(--ss-radius);
    margin-bottom: 8px;
    overflow: hidden;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.ss-step.is-active {
    border-color: var(--ss-accent);
    box-shadow: 0 0 0 1px var(--ss-accent-light), 0 2px 8px rgba(0,0,0,0.04);
}

.ss-step-header {
    display: flex;
    align-items: center;
    padding: 16px 20px;
    cursor: pointer;
    user-select: none;
    gap: 12px;
    background: var(--ss-bg);
    transition: background 0.2s ease;
}

.ss-step-header:hover {
    background: #f9fafb;
}

.ss-step-num {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 600;
    border: 2px solid var(--ss-border);
    color: var(--ss-text-muted);
    flex-shrink: 0;
    transition: all 0.2s ease;
}

.ss-step.is-active .ss-step-num {
    border-color: var(--ss-accent);
    background: var(--ss-accent);
    color: #fff;
}

.ss-step.is-completed .ss-step-num {
    border-color: var(--ss-accent);
    background: var(--ss-accent);
    color: #fff;
}

.ss-step-title {
    flex: 1;
    font-size: 16px;
    font-weight: 600;
    color: var(--ss-text);
}

.ss-step.is-active .ss-step-title {
    color: var(--ss-accent);
}

.ss-step-chevron {
    color: var(--ss-text-muted);
    transition: transform 0.3s ease, color 0.2s ease;
    flex-shrink: 0;
}

.ss-step.is-active .ss-step-chevron {
    transform: rotate(180deg);
    color: var(--ss-accent);
}

.ss-step-body {
    border-top: 1px solid transparent;
}

.ss-step.is-active .ss-step-body {
    border-top-color: var(--ss-border);
}

.ss-step-content {
    padding: 20px 24px 24px;
    font-size: 15px;
    line-height: 1.7;
    color: var(--ss-text);
}

.ss-step-content p {
    margin: 0 0 12px;
}

.ss-step-content p:last-child {
    margin-bottom: 0;
}

.ss-step-content ul,
.ss-step-content ol {
    margin: 0 0 12px;
    padding-left: 24px;
}

.ss-step-content li {
    margin-bottom: 6px;
}

.ss-step-content strong {
    font-weight: 600;
}

/* Previous button inside step */
.ss-prev-btn {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-top: 16px;
    padding: 6px 14px;
    font-size: 13px;
    font-weight: 500;
    color: var(--ss-text-muted);
    background: transparent;
    border: 1px solid var(--ss-border);
    border-radius: 6px;
    cursor: pointer;
    transition: all 0.2s ease;
    font-family: var(--ss-font);
}

.ss-prev-btn:hover {
    border-color: var(--ss-accent);
    color: var(--ss-accent);
}

/* ── Terminal Code Block ── */
.ss-terminal {
    border-radius: 8px;
    overflow: hidden;
    margin: 12px 0;
    background: var(--ss-bg-code);
    width: 100%;
    box-sizing: border-box;
}

.ss-terminal-header {
    display: flex;
    align-items: center;
    padding: 10px 16px;
    background: rgba(255,255,255,0.06);
    border-bottom: 1px solid rgba(255,255,255,0.08);
}

.ss-terminal-dots {
    display: flex;
    gap: 6px;
    margin-right: 12px;
}

.ss-terminal-dots i {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    display: block;
}

.ss-terminal-dots i:nth-child(1) { background: #ff5f57; }
.ss-terminal-dots i:nth-child(2) { background: #febc2e; }
.ss-terminal-dots i:nth-child(3) { background: #28c840; }

.ss-terminal-lang {
    font-size: 11px;
    color: rgba(255,255,255,0.4);
    font-family: var(--ss-font-mono);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.ss-terminal-copy {
    margin-left: auto;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 4px 10px;
    font-size: 12px;
    color: rgba(255,255,255,0.5);
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 5px;
    cursor: pointer;
    transition: all 0.2s ease;
    font-family: var(--ss-font);
}

.ss-terminal-copy:hover {
    color: #fff;
    background: rgba(255,255,255,0.12);
    border-color: rgba(255,255,255,0.2);
}

.ss-terminal-copy.copied {
    color: #28c840;
    border-color: rgba(40,200,64,0.3);
}

.ss-terminal-code {
    margin: 0;
    padding: 16px 20px;
    overflow-x: auto;
    font-family: var(--ss-font-mono);
    font-size: 13px;
    line-height: 1.6;
    color: #cdd6f4;
    background: transparent;
    -webkit-overflow-scrolling: touch;
}

.ss-terminal-code code {
    font-family: inherit;
    background: transparent;
    padding: 0;
    font-size: inherit;
    color: inherit;
}

/* ── Callout Boxes ── */
.ss-callout {
    display: flex;
    gap: 12px;
    padding: 14px 16px;
    border-radius: 8px;
    margin: 12px 0;
    font-size: 14px;
    line-height: 1.6;
}

.ss-callout-icon {
    flex-shrink: 0;
    display: flex;
    align-items: flex-start;
    padding-top: 1px;
}

.ss-callout-text {
    flex: 1;
}

.ss-callout-text p:last-child {
    margin-bottom: 0;
}

.ss-callout-tip {
    background: #ecfdf5;
    border-left: 3px solid #10b981;
    color: #065f46;
}
.ss-callout-tip .ss-callout-icon { color: #10b981; }

.ss-callout-warn {
    background: #fffbeb;
    border-left: 3px solid #f59e0b;
    color: #92400e;
}
.ss-callout-warn .ss-callout-icon { color: #f59e0b; }

.ss-callout-info {
    background: #eff6ff;
    border-left: 3px solid #3b82f6;
    color: #1e40af;
}
.ss-callout-info .ss-callout-icon { color: #3b82f6; }

/* ── Bottom Navigation ── */
.ss-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 24px;
    padding: 16px 0;
    border-top: 1px solid var(--ss-border);
}

.ss-nav-btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 600;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s ease;
    font-family: var(--ss-font);
    border: none;
}

.ss-nav-prev {
    color: var(--ss-text-muted);
    background: transparent;
    border: 1px solid var(--ss-border);
}

.ss-nav-prev:hover:not(:disabled) {
    border-color: var(--ss-accent);
    color: var(--ss-accent);
}

.ss-nav-prev:disabled {
    opacity: 0.35;
    cursor: not-allowed;
}

.ss-nav-next {
    color: #fff;
    background: var(--ss-accent);
}

.ss-nav-next:hover {
    background: #0ea5c4;
    box-shadow: 0 4px 12px var(--ss-accent-glow);
}

.ss-nav-indicator {
    font-size: 14px;
    font-weight: 500;
    color: var(--ss-text-muted);
}

/* ── Responsive ── */
@media (max-width: 768px) {
    .ss-progress {
        padding: 0;
        margin-bottom: 24px;
    }

    .ss-progress-node {
        min-width: 56px;
    }

    .ss-progress-circle {
        width: 30px;
        height: 30px;
        font-size: 12px;
    }

    .ss-progress-label {
        font-size: 10px;
        max-width: 56px;
    }

    .ss-progress-line {
        margin-top: 15px;
    }

    .ss-step-header {
        padding: 14px 16px;
    }

    .ss-step-content {
        padding: 16px;
    }

    .ss-terminal-code {
        font-size: 12px;
        padding: 12px 14px;
    }

    .ss-nav-btn {
        padding: 8px 16px;
        font-size: 13px;
    }
}

@media (max-width: 480px) {
    .ss-progress-label {
        display: none;
    }

    .ss-progress-node {
        min-width: auto;
    }

    .ss-progress-line {
        min-width: 16px;
    }
}
CSS;

    wp_register_style( 'setup-stepper', false );
    wp_enqueue_style( 'setup-stepper' );
    wp_add_inline_style( 'setup-stepper', $css );
}
add_action( 'wp_enqueue_scripts', 'stepper_enqueue_styles' );


/* ────────────────────────────────────────────
   JavaScript — 交互逻辑
   ──────────────────────────────────────────── */
function stepper_footer_script() {
    if ( ! is_singular() ) return;
    global $post;
    if ( ! $post || ! ( has_shortcode( $post->post_content, 'setup_stepper' ) || has_shortcode( $post->post_content, 'terminal' ) ) ) return;
?>
<script>
(function(){
    'use strict';

    function initStepper(container) {
        var steps   = container.querySelectorAll('.ss-step');
        var nodes   = container.querySelectorAll('.ss-progress-node');
        var lines   = container.querySelectorAll('.ss-progress-line-fill');
        var navPrev = container.querySelector('.ss-nav-prev');
        var navNext = container.querySelector('.ss-nav-next');
        var navInd  = container.querySelector('.ss-nav-indicator');
        var total   = steps.length;
        var current = 1;

        function goTo(index) {
            if (index < 1 || index > total) return;
            current = index;

            // Update steps (accordion)
            steps.forEach(function(step) {
                var si = parseInt(step.dataset.step, 10);
                step.classList.toggle('is-active', si === index);
                step.classList.toggle('is-completed', si < index);

                var header = step.querySelector('.ss-step-header');
                var body   = step.querySelector('.ss-step-body');
                if (header) header.setAttribute('aria-expanded', si === index ? 'true' : 'false');
                if (body) {
                    body.style.display = (si === index) ? '' : 'none';
                }
            });

            // Update progress bar
            nodes.forEach(function(node) {
                var ni = parseInt(node.dataset.step, 10);
                node.classList.remove('active', 'completed');
                if (ni < index) node.classList.add('completed');
                else if (ni === index) node.classList.add('active');
            });

            // Update progress lines
            lines.forEach(function(line, i) {
                line.style.width = (i < index - 1) ? '100%' : '0%';
            });

            // Update nav
            if (navPrev) navPrev.disabled = (index === 1);
            if (navNext) navNext.disabled = (index === total);
            if (navInd) navInd.textContent = index + ' / ' + total;

            // Scroll step into view
            var activeStep = container.querySelector('.ss-step[data-step="' + index + '"]');
            if (activeStep) {
                var rect = activeStep.getBoundingClientRect();
                var viewTop = window.pageYOffset + 80;
                if (rect.top < viewTop || rect.bottom > window.innerHeight) {
                    window.scrollTo({ top: window.pageYOffset + rect.top - 100, behavior: 'smooth' });
                }
            }
        }

        // Step header click
        container.addEventListener('click', function(e) {
            var header = e.target.closest('.ss-step-header');
            if (header) {
                var step = header.closest('.ss-step');
                if (step) goTo(parseInt(step.dataset.step, 10));
                return;
            }

            // Progress node click
            var node = e.target.closest('.ss-progress-node');
            if (node) {
                goTo(parseInt(node.dataset.step, 10));
                return;
            }

            // Prev/Next inside step body
            var prevBtn = e.target.closest('.ss-prev-btn');
            if (prevBtn) {
                goTo(parseInt(prevBtn.dataset.goto, 10));
                return;
            }

            // Nav buttons
            if (e.target.closest('.ss-nav-prev')) { goTo(current - 1); return; }
            if (e.target.closest('.ss-nav-next')) { goTo(current + 1); return; }

            // Terminal copy button
            var copyBtn = e.target.closest('.ss-terminal-copy');
            if (copyBtn) {
                var targetId = copyBtn.dataset.target;
                var codeEl = document.getElementById(targetId);
                if (codeEl) {
                    var text = codeEl.textContent || codeEl.innerText;
                    navigator.clipboard.writeText(text).then(function() {
                        copyBtn.classList.add('copied');
                        var span = copyBtn.querySelector('span');
                        if (span) span.textContent = 'Copied!';
                        setTimeout(function() {
                            copyBtn.classList.remove('copied');
                            if (span) span.textContent = 'Copy Code';
                        }, 2000);
                    });
                }
                return;
            }
        });

        // Keyboard support for step headers
        container.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' || e.key === ' ') {
                var header = e.target.closest('.ss-step-header');
                if (header) {
                    e.preventDefault();
                    header.click();
                }
            }
        });

        // Initialize
        goTo(1);
    }

    // Init all steppers on page
    document.querySelectorAll('.setup-stepper').forEach(initStepper);

    // Global copy handler — for [terminal] blocks outside .setup-stepper
    document.addEventListener('click', function(e) {
        var copyBtn = e.target.closest('.ss-terminal-copy');
        if (!copyBtn) return;
        if (copyBtn.closest('.setup-stepper')) return; // handled by initStepper
        var targetId = copyBtn.dataset.target;
        var codeEl = document.getElementById(targetId);
        if (!codeEl) return;
        var text = codeEl.textContent || codeEl.innerText;
        navigator.clipboard.writeText(text).then(function() {
            copyBtn.classList.add('copied');
            var span = copyBtn.querySelector('span');
            if (span) span.textContent = 'Copied!';
            setTimeout(function() {
                copyBtn.classList.remove('copied');
                if (span) span.textContent = 'Copy Code';
            }, 2000);
        });
    });
})();
</script>
<?php
}
add_action( 'wp_footer', 'stepper_footer_script' );
