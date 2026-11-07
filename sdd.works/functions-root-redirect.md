<?php
/**
 * Redirect https://sdd.works/ → https://sdd.works/en/home-en/
 *
 * WPCode → Add Snippet → PHP → Auto Insert → Run Everywhere
 * After save: LiteSpeed Cache → Purge All
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

add_action(
	'template_redirect',
	function () {
		if ( is_admin() || wp_doing_ajax() || ( defined( 'REST_REQUEST' ) && REST_REQUEST ) ) {
			return;
		}

		$path = isset( $_SERVER['REQUEST_URI'] )
			? trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH ), '/' )
			: '';

		if ( $path !== '' ) {
			return;
		}

		wp_safe_redirect( home_url( '/en/home-en/' ), 301 );
		exit;
	},
	0
);
