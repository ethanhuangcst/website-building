<?php
/**
 * ============================================
 * [terminal] — Terminal code block with copy button
 * Same UI as 2study.ai Setup Stepper terminal.
 *
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 *
 * Usage:
 *   [terminal lang="bash"]node --version[/terminal]
 *   [terminal]npx sdd-skill-cn@latest init[/terminal]
 * ============================================
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Undo WordPress / WPBakery entity + wptexturize mangling inside code blocks.
 *
 * Handles &#8220; &#8221; &#8230; &#8216; &#8217; &#8211; &#8212; (with or without
 * trailing semicolon) and double-encoded forms like &amp;#8220;.
 *
 * @param string $code Raw shortcode inner content.
 * @return string Plain text ready for htmlspecialchars().
 */
function sdd_terminal_unescape_code( $code ) {
	$code = (string) $code;

	// Undo double/triple encoding: &amp;#8220; → &#8220; → “
	for ( $i = 0; $i < 3; $i++ ) {
		$decoded = html_entity_decode( $code, ENT_QUOTES | ENT_HTML5, 'UTF-8' );
		if ( $decoded === $code ) {
			break;
		}
		$code = $decoded;
	}

	$map = array(
		// Dashes
		"\xe2\x80\x93" => '--', // –
		"\xe2\x80\x94" => '---', // —
		'&#8211;'      => '--',
		'&#8211'       => '--',
		'&#8212;'      => '---',
		'&#8212'       => '---',
		'&ndash;'      => '--',
		'&mdash;'      => '---',
		// Ellipsis
		"\xe2\x80\xa6" => '...', // …
		'&#8230;'      => '...',
		'&#8230'       => '...',
		'&hellip;'     => '...',
		// Single quotes
		"\xe2\x80\x98" => "'", // ‘
		"\xe2\x80\x99" => "'", // ’
		"\xe2\x80\x9a" => "'", // ‚
		'&#8216;'      => "'",
		'&#8216'       => "'",
		'&#8217;'      => "'",
		'&#8217'       => "'",
		'&#8218;'      => "'",
		'&#8218'       => "'",
		'&lsquo;'      => "'",
		'&rsquo;'      => "'",
		'&sbquo;'      => "'",
		// Double quotes
		"\xe2\x80\x9c" => '"', // “
		"\xe2\x80\x9d" => '"', // ”
		"\xe2\x80\x9e" => '"', // „
		'&#8220;'      => '"',
		'&#8220'       => '"',
		'&#8221;'      => '"',
		'&#8221'       => '"',
		'&#8222;'      => '"',
		'&#8222'       => '"',
		'&ldquo;'      => '"',
		'&rdquo;'      => '"',
		'&bdquo;'      => '"',
		// Spaces / misc
		"\xc2\xa0"     => ' ', // nbsp
		'&nbsp;'       => ' ',
		'&#160;'       => ' ',
		'&#160'        => ' ',
		'&#038;'       => '&',
		'&#038'        => '&',
		'&#39;'        => "'",
		'&#39'         => "'",
	);
	$code = str_replace( array_keys( $map ), array_values( $map ), $code );

	// Catch any leftover numeric entities (optional semicolon).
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

/**
 * Render [terminal] shortcode.
 *
 * @param array       $atts    Shortcode attributes.
 * @param string|null $content Inner content (code).
 * @return string
 */
function sdd_terminal_shortcode( $atts, $content = null ) {
	$atts = shortcode_atts(
		array(
			'lang' => 'bash',
		),
		$atts,
		'terminal'
	);

	$code = strip_tags( (string) $content );
	$code = trim( $code );
	$code = sdd_terminal_unescape_code( $code );
	$code = htmlspecialchars( $code, ENT_QUOTES, 'UTF-8' );

	$uid = 'term-' . uniqid();

	return '<div class="ss-terminal">'
		. '<div class="ss-terminal-header">'
		. '<span class="ss-terminal-dots"><i></i><i></i><i></i></span>'
		. '<span class="ss-terminal-lang">' . esc_html( strtoupper( $atts['lang'] ) ) . '</span>'
		. '<button type="button" class="ss-terminal-copy" data-target="' . esc_attr( $uid ) . '" title="' . esc_attr__( 'Copy code', 'sdd-works' ) . '">'
		. '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5" stroke="currentColor" stroke-width="1.4"/><path d="M10.5 5.5V3.5C10.5 2.67 9.83 2 9 2H3.5C2.67 2 2 2.67 2 3.5V9C2 9.83 2.67 10.5 3.5 10.5H5.5" stroke="currentColor" stroke-width="1.4"/></svg>'
		. '<span>' . esc_html__( 'Copy Code', 'sdd-works' ) . '</span>'
		. '</button>'
		. '</div>'
		. '<pre class="ss-terminal-code" id="' . esc_attr( $uid ) . '" data-ss-terminal="1"><code>' . $code . '</code></pre>'
		. '</div>';
}
add_shortcode( 'terminal', 'sdd_terminal_shortcode' );

/**
 * Do not wptexturize content inside [terminal] (prevents ... → &#8230;).
 *
 * @param string[] $shortcodes Shortcodes excluded from texturize.
 * @return string[]
 */
function sdd_terminal_no_texturize( $shortcodes ) {
	$shortcodes[] = 'terminal';
	return $shortcodes;
}
add_filter( 'no_texturize_shortcodes', 'sdd_terminal_no_texturize' );

/**
 * Whether current singular content uses [terminal].
 *
 * @return bool
 */
function sdd_content_has_terminal() {
	if ( ! is_singular() ) {
		return false;
	}
	global $post;
	if ( ! $post || empty( $post->post_content ) ) {
		return false;
	}
	// strpos is more reliable than has_shortcode inside WPBakery wrappers.
	return false !== strpos( $post->post_content, '[terminal' );
}

/**
 * Enqueue terminal styles on pages that use the shortcode.
 */
function sdd_terminal_enqueue_styles() {
	if ( ! sdd_content_has_terminal() ) {
		return;
	}

	$css = <<<'CSS'
:root {
	--ss-bg-code: #1e1e2e;
	--ss-font: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
	--ss-font-mono: 'SF Mono', 'Fira Code', 'JetBrains Mono', Consolas, monospace;
}

.ss-terminal {
	border-radius: 8px;
	overflow: hidden;
	margin: 12px 0;
	background: var(--ss-bg-code);
	width: 100%;
	box-sizing: border-box;
	text-align: left;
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
	text-align: left;
	white-space: pre-wrap;
	word-break: break-word;
}

.ss-terminal-code code {
	font-family: inherit;
	background: transparent;
	padding: 0;
	font-size: inherit;
	color: inherit;
}

/* Hide duplicate copy buttons injected by other page scripts onto <pre> */
.ss-terminal .copy-code-btn,
.ss-terminal .code-block-wrap > button,
.ss-terminal-code button {
	display: none !important;
}

.ss-terminal-header .ss-terminal-copy {
	display: inline-flex !important;
}

@media (max-width: 767px) {
	.ss-terminal-code {
		font-size: 12px;
		padding: 12px 14px;
	}
}
CSS;

	wp_register_style( 'sdd-terminal', false, array(), '1.0.0' );
	wp_enqueue_style( 'sdd-terminal' );
	wp_add_inline_style( 'sdd-terminal', $css );
}
add_action( 'wp_enqueue_scripts', 'sdd_terminal_enqueue_styles' );

/**
 * Footer script: copy button for [terminal] blocks.
 */
function sdd_terminal_footer_script() {
	if ( ! sdd_content_has_terminal() ) {
		return;
	}
	?>
<script>
(function () {
	'use strict';

	function stripInjectedCopyButtons(root) {
		var terminals = (root || document).querySelectorAll('.ss-terminal');
		terminals.forEach(function (term) {
			term.querySelectorAll('.copy-code-btn, .code-block-wrap > button').forEach(function (btn) {
				btn.remove();
			});
			// Unwrap <pre> if another script wrapped it in .code-block-wrap
			term.querySelectorAll('.code-block-wrap').forEach(function (wrap) {
				var pre = wrap.querySelector('pre.ss-terminal-code');
				if (pre && wrap.parentNode) {
					wrap.parentNode.insertBefore(pre, wrap);
					wrap.remove();
				}
			});
		});
	}

	stripInjectedCopyButtons();
	document.addEventListener('DOMContentLoaded', function () {
		stripInjectedCopyButtons();
	});
	// Late-running page scripts may inject after load
	window.setTimeout(function () { stripInjectedCopyButtons(); }, 500);
	window.setTimeout(function () { stripInjectedCopyButtons(); }, 1500);

	document.addEventListener('click', function (e) {
		var copyBtn = e.target.closest('.ss-terminal-header .ss-terminal-copy');
		if (!copyBtn) return;
		var targetId = copyBtn.dataset.target;
		var codeEl = document.getElementById(targetId);
		if (!codeEl) return;
		var text = codeEl.textContent || codeEl.innerText || '';
		var done = function () {
			copyBtn.classList.add('copied');
			var span = copyBtn.querySelector('span');
			if (span) span.textContent = 'Copied!';
			setTimeout(function () {
				copyBtn.classList.remove('copied');
				if (span) span.textContent = 'Copy Code';
			}, 2000);
		};
		if (navigator.clipboard && window.isSecureContext) {
			navigator.clipboard.writeText(text).then(done).catch(function () {});
			return;
		}
		try {
			var ta = document.createElement('textarea');
			ta.value = text;
			ta.setAttribute('readonly', '');
			ta.style.position = 'fixed';
			ta.style.opacity = '0';
			document.body.appendChild(ta);
			ta.select();
			document.execCommand('copy');
			document.body.removeChild(ta);
			done();
		} catch (err) {}
	});
})();
</script>
	<?php
}
add_action( 'wp_footer', 'sdd_terminal_footer_script' );
