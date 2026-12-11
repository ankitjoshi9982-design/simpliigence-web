<?php
/**
 * Speed: fewer requests, no render-blocking scripts, no unused CSS from WordPress or Elementor.
 * Target: PageSpeed 90+ on mobile and desktop (confirm with a cache plugin on the real server).
 */
defined( 'ABSPATH' ) || exit;

// Emoji scripts and styles: not used.
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_head', 'wp_oembed_add_discovery_links' );
remove_action( 'wp_head', 'wp_generator' );
remove_action( 'wp_head', 'rsd_link' );
remove_action( 'wp_head', 'wlwmanifest_link' );
remove_action( 'wp_head', 'wp_shortlink_wp_head' );

// Elementor must not pull Google Fonts: the plugin self-hosts Inter and Source Sans.
add_filter( 'elementor/frontend/print_google_fonts', '__return_false' );

// jQuery Migrate is only needed by very old plugins.
add_action( 'wp_default_scripts', function ( $scripts ) {
	if ( ! is_admin() && isset( $scripts->registered['jquery'] ) ) {
		$scripts->registered['jquery']->deps = array_diff( $scripts->registered['jquery']->deps, array( 'jquery-migrate' ) );
	}
} );

add_action( 'wp_enqueue_scripts', function () {
	if ( ! sbd_design_on() ) {
		return;
	}
	// Block-editor CSS is only needed on articles (they are written in the block editor).
	if ( ! is_singular( 'post' ) ) {
		wp_dequeue_style( 'wp-block-library' );
		wp_dequeue_style( 'wp-block-library-theme' );
		wp_dequeue_style( 'classic-theme-styles' );
		wp_dequeue_style( 'global-styles' );
	}
	wp_dequeue_style( 'elementor-icons' );
}, 100 );

// Elementor's "lazy load background images" hides every section background until a script runs.
// The design's backgrounds are CSS gradients (no image downloads), so keep them visible from the start.
add_filter( 'pre_option_elementor_lazy_load_background_images', function ( $v ) {
	return sbd_design_on() ? '0' : $v;
} );

// Scripts never block rendering: defer everything on the front end that is not already async/defer.
// Inline before/after blocks of a deferred script are turned into deferred data: scripts so they
// still run in order (e.g. "jQuery.uiBackCompat" must run after jQuery but before jQuery UI).
add_filter( 'script_loader_tag', function ( $tag, $handle ) {
	if ( is_admin() || ! sbd_design_on() || isset( $_GET['elementor-preview'] ) ) { // phpcs:ignore
		return $tag;
	}
	if ( ! preg_match( '/<script[^>]* src=/', $tag ) || preg_match( '/<script[^>]* (defer|async)[ >=][^>]* src=/', $tag ) ) {
		return $tag;
	}
	$tag = preg_replace( '/<script([^>]*) src=/', '<script$1 defer src=', $tag );
	return preg_replace_callback(
		'#<script id="([^"]+-js-(?:before|after))">(.*?)</script>#s',
		function ( $m ) {
			return '<script id="' . $m[1] . '" defer src="data:text/javascript;base64,' . base64_encode( $m[2] ) . '"></script>';
		},
		$tag
	);
}, 10, 2 );
