<?php
/**
 * Plugin Name:       Simpliigence By Design
 * Description:       Time-of-day design for simpliigence.com: header, footer, styles, the sun engine, insights listings, page layouts and SEO helpers. Replaces the "Simpliigence Core" plugin.
 * Version:           2.0.0
 * Requires at least: 6.4
 * Requires PHP:      7.4
 * Author:            Simpliigence
 * License:           GPL-2.0-or-later
 * Text Domain:       sbd
 */

defined( 'ABSPATH' ) || exit;

define( 'SBD_VER', '2.0.0' );
define( 'SBD_FILE', __FILE__ );
define( 'SBD_DIR', plugin_dir_path( __FILE__ ) );
define( 'SBD_URL', plugin_dir_url( __FILE__ ) );

require_once SBD_DIR . 'includes/settings.php';
require_once SBD_DIR . 'includes/frontend.php';
require_once SBD_DIR . 'includes/insights.php';
require_once SBD_DIR . 'includes/seo.php';
require_once SBD_DIR . 'includes/performance.php';
require_once SBD_DIR . 'includes/admin.php';

/**
 * Is the new design switched on for this request?
 * "admins" mode: only logged-in editors and admins see it (safe preview on the live site).
 * "live" mode: every visitor sees it.
 */
function sbd_design_on() {
	static $on = null;
	if ( null !== $on ) {
		return $on;
	}
	if ( is_admin() && ! wp_doing_ajax() ) {
		return $on = false;
	}
	$mode = get_option( 'sbd_mode', 'admins' );
	$on   = ( 'live' === $mode ) || current_user_can( 'edit_pages' );
	return $on;
}

register_activation_hook( __FILE__, function () {
	add_option( 'sbd_mode', 'admins' );
	add_option( 'sbd_seo', 1 );
	// Let the plugin's stylesheet control colours and fonts instead of Elementor's defaults.
	update_option( 'elementor_disable_color_schemes', 'yes' );
	update_option( 'elementor_disable_typography_schemes', 'yes' );
	flush_rewrite_rules();
} );

// After an update of this plugin, rebuild Elementor's cached page HTML and CSS so changes show at once.
add_action( 'init', function () {
	if ( get_option( 'sbd_ver' ) !== SBD_VER && did_action( 'elementor/loaded' ) ) {
		delete_post_meta_by_key( '_elementor_element_cache' );
		\Elementor\Plugin::$instance->files_manager->clear_cache();
		update_option( 'sbd_ver', SBD_VER );
	}
}, 20 );

