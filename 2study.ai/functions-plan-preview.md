<?php
/**
 * Plan preview links for the Shell workshop page.
 * WPCode PHP Snippet → Auto Insert → Run Everywhere
 *
 * In the lesson, use:
 * [plan_preview tool="cursor"]
 * [plan_preview tool="codebuddy"]
 *
 * The shortcode prints the link and the hidden screenshot.
 * WPBakery does not turn this into a visible image.
 */

/**
 * Print the hover CSS once per page.
 *
 * @return string
 */
function sdd_plan_preview_css() {
	static $done = false;

	if ( $done ) {
		return '';
	}

	$done = true;

	return '<style>
.sdd-plan-frame{display:none!important}
.sdd-plan-hover:hover .sdd-plan-frame,
.sdd-plan-hover:focus-within .sdd-plan-frame{
  display:block!important;
  position:fixed!important;
  z-index:100000!important;
  right:24px;
  top:50%;
  width:min(560px,calc(100vw - 48px));
  max-height:80vh;
  overflow:auto;
  margin:0;
  padding:8px;
  background:#fff;
  border:1px solid #e5e5ea;
  border-radius:10px;
  box-shadow:0 12px 32px rgba(65,66,96,.18);
  transform:translateY(-50%)
}
.sdd-plan-shot{display:block!important;width:100%!important;max-width:100%!important;height:auto!important;margin:0!important;border-radius:6px}
@media (max-width:800px){
  .sdd-plan-hover:hover .sdd-plan-frame,
  .sdd-plan-hover:focus-within .sdd-plan-frame{
    right:12px;left:12px;top:auto;bottom:12px;width:auto;transform:none
  }
}
</style>';
}

/**
 * Render one plan link with a screenshot that opens on hover.
 *
 * @param array $atts Shortcode attributes.
 * @return string
 */
function sdd_plan_preview_shortcode( $atts ) {
	$atts = shortcode_atts(
		array(
			'tool' => 'cursor',
		),
		$atts,
		'plan_preview'
	);

	$tool  = sanitize_key( $atts['tool'] );
	$plans = array(
		'cursor'    => array(
			'label' => __( 'See the Cursor plan', 'sdd-plan-preview' ),
			'href'  => 'https://cursor.com/dashboard/billing',
			'img'   => 'https://2study.ai/wp-content/uploads/2026/09/800x600.cursor.plan_.png',
			'alt'   => __( 'Cursor Pro plan', 'sdd-plan-preview' ),
		),
		'codebuddy' => array(
			'label' => __( 'See the CodeBuddy plan', 'sdd-plan-preview' ),
			'href'  => 'https://www.codebuddy.cn/ide/',
			'img'   => 'https://2study.ai/wp-content/uploads/2026/09/800x600.codebuddy.plan_.png',
			'alt'   => __( 'CodeBuddy CN plan', 'sdd-plan-preview' ),
		),
	);

	if ( ! isset( $plans[ $tool ] ) ) {
		return '';
	}

	$plan = $plans[ $tool ];

	return sdd_plan_preview_css() . sprintf(
		'<span class="sdd-plan-hover"><a class="sdd-plan-link" href="%1$s" target="_blank" rel="noopener">%2$s</a><span class="sdd-plan-frame"><img class="sdd-plan-shot" src="%3$s" alt="%4$s" width="800" height="600" /></span></span>',
		esc_url( $plan['href'] ),
		esc_html( $plan['label'] ),
		esc_url( $plan['img'] ),
		esc_attr( $plan['alt'] )
	);
}
add_shortcode( 'plan_preview', 'sdd_plan_preview_shortcode' );
