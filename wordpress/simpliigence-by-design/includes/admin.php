<?php
/**
 * Settings > Simpliigence
 * 1. Design mode: admins only (preview) or everyone (live).
 * 2. Page layouts: create preview drafts, apply a layout to the real page (old version is backed up), restore.
 * 3. SEO titles and descriptions: compare current Yoast values with the new ones, apply (backed up), restore.
 */
defined( 'ABSPATH' ) || exit;

function sbd_layouts() {
	$m = json_decode( (string) file_get_contents( SBD_DIR . 'data/pages.json' ), true );
	return is_array( $m ) ? $m : array();
}

function sbd_seo_rows() {
	$m = json_decode( (string) file_get_contents( SBD_DIR . 'data/seo-meta.json' ), true );
	return is_array( $m ) ? $m : array();
}

function sbd_find_by_path( $path ) {
	if ( '/' === $path ) {
		$id = (int) get_option( 'page_on_front' );
		return $id ? get_post( $id ) : null;
	}
	$p = get_page_by_path( trim( $path, '/' ), OBJECT, array( 'page', 'post' ) );
	if ( ! $p ) {
		$id = url_to_postid( home_url( $path ) );
		$p  = $id ? get_post( $id ) : null;
	}
	return $p;
}

function sbd_layout_data( $file ) {
	$t = json_decode( (string) file_get_contents( SBD_DIR . 'data/pages/' . basename( $file ) ), true );
	return isset( $t['content'] ) ? $t['content'] : array();
}

function sbd_write_layout( $post_id, $content ) {
	update_post_meta( $post_id, '_elementor_edit_mode', 'builder' );
	update_post_meta( $post_id, '_elementor_template_type', 'wp-page' );
	update_post_meta( $post_id, '_wp_page_template', 'elementor_header_footer' );
	if ( defined( 'ELEMENTOR_VERSION' ) ) {
		update_post_meta( $post_id, '_elementor_version', ELEMENTOR_VERSION );
	}
	update_post_meta( $post_id, '_elementor_data', wp_slash( wp_json_encode( $content ) ) );
	delete_post_meta( $post_id, '_elementor_css' );
	delete_post_meta( $post_id, '_elementor_element_cache' );
	if ( class_exists( '\Elementor\Plugin' ) ) {
		\Elementor\Plugin::$instance->files_manager->clear_cache();
	}
}

add_action( 'admin_menu', function () {
	add_options_page( 'Simpliigence', 'Simpliigence', 'manage_options', 'sbd', 'sbd_admin_page' );
} );

add_action( 'admin_post_sbd', function () {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Not allowed' );
	}
	check_admin_referer( 'sbd' );
	$do  = sanitize_key( $_POST['do'] ?? '' ); // phpcs:ignore
	$key = sanitize_text_field( wp_unslash( $_POST['key'] ?? '' ) ); // phpcs:ignore
	$msg = '';
	$layouts = array();
	foreach ( sbd_layouts() as $l ) {
		$layouts[ $l['key'] ] = $l;
	}

	if ( 'settings' === $do ) {
		update_option( 'sbd_mode', 'live' === ( $_POST['sbd_mode'] ?? '' ) ? 'live' : 'admins' ); // phpcs:ignore
		update_option( 'sbd_seo', empty( $_POST['sbd_seo'] ) ? 0 : 1 ); // phpcs:ignore
		$msg = 'Settings saved.';
	} elseif ( in_array( $do, array( 'preview', 'apply', 'restore' ), true ) ) {
		$keys = 'all' === $key ? array_keys( $layouts ) : array( $key );
		$n    = 0;
		foreach ( $keys as $k ) {
			if ( empty( $layouts[ $k ] ) ) {
				continue;
			}
			$l = $layouts[ $k ];
			if ( 'preview' === $do ) {
				$slug = 'sbd-preview-' . $k;
				$p    = get_page_by_path( $slug, OBJECT, 'page' );
				$id   = $p ? $p->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'draft', 'post_title' => '[Preview] ' . $l['title'], 'post_name' => $slug ) );
				if ( $id && ! is_wp_error( $id ) ) {
					sbd_write_layout( $id, sbd_layout_data( $l['file'] ) );
					$n++;
				}
			} else {
				$p = sbd_find_by_path( $l['path'] );
				if ( ! $p ) {
					continue;
				}
				if ( 'apply' === $do ) {
					if ( ! get_post_meta( $p->ID, '_sbd_backup', true ) ) {
						update_post_meta( $p->ID, '_sbd_backup', wp_slash( wp_json_encode( array(
							'data'     => get_post_meta( $p->ID, '_elementor_data', true ),
							'mode'     => get_post_meta( $p->ID, '_elementor_edit_mode', true ),
							'template' => get_post_meta( $p->ID, '_wp_page_template', true ),
							'time'     => current_time( 'mysql' ),
						) ) ) );
					}
					sbd_write_layout( $p->ID, sbd_layout_data( $l['file'] ) );
					$n++;
				} else {
					$b = json_decode( (string) get_post_meta( $p->ID, '_sbd_backup', true ), true );
					if ( $b ) {
						update_post_meta( $p->ID, '_elementor_data', wp_slash( $b['data'] ) );
						update_post_meta( $p->ID, '_elementor_edit_mode', $b['mode'] );
						update_post_meta( $p->ID, '_wp_page_template', $b['template'] );
						delete_post_meta( $p->ID, '_elementor_css' );
						delete_post_meta( $p->ID, '_elementor_element_cache' );
						delete_post_meta( $p->ID, '_sbd_backup' );
						$n++;
					}
				}
			}
		}
		if ( class_exists( '\Elementor\Plugin' ) ) {
			\Elementor\Plugin::$instance->files_manager->clear_cache();
		}
		$msg = array( 'preview' => 'Preview drafts created or refreshed: ', 'apply' => 'Layouts applied: ', 'restore' => 'Pages restored: ' )[ $do ] . $n;
	} elseif ( 'seo_apply' === $do || 'seo_restore' === $do ) {
		$n = 0;
		foreach ( sbd_seo_rows() as $r ) {
			$p = sbd_find_by_path( $r['path'] );
			if ( ! $p ) {
				continue;
			}
			if ( 'seo_apply' === $do ) {
				if ( '' === get_post_meta( $p->ID, '_sbd_seo_backup', true ) ) {
					update_post_meta( $p->ID, '_sbd_seo_backup', wp_slash( wp_json_encode( array(
						't' => get_post_meta( $p->ID, '_yoast_wpseo_title', true ),
						'd' => get_post_meta( $p->ID, '_yoast_wpseo_metadesc', true ),
					) ) ) );
				}
				update_post_meta( $p->ID, '_yoast_wpseo_title', $r['title'] );
				update_post_meta( $p->ID, '_yoast_wpseo_metadesc', $r['desc'] );
				$n++;
			} else {
				$b = json_decode( (string) get_post_meta( $p->ID, '_sbd_seo_backup', true ), true );
				if ( is_array( $b ) ) {
					update_post_meta( $p->ID, '_yoast_wpseo_title', $b['t'] );
					update_post_meta( $p->ID, '_yoast_wpseo_metadesc', $b['d'] );
					delete_post_meta( $p->ID, '_sbd_seo_backup' );
					$n++;
				}
			}
		}
		$msg = ( 'seo_apply' === $do ? 'SEO titles and descriptions applied: ' : 'SEO titles and descriptions restored: ' ) . $n;
	}
	wp_safe_redirect( add_query_arg( array( 'page' => 'sbd', 'sbd_msg' => rawurlencode( $msg ) ), admin_url( 'options-general.php' ) ) );
	exit;
} );

function sbd_btn( $do, $key, $label, $class = 'button', $confirm = '' ) {
	$c = $confirm ? ' onclick="return confirm(\'' . esc_js( $confirm ) . '\')"' : '';
	return '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" style="display:inline">'
		. wp_nonce_field( 'sbd', '_wpnonce', true, false )
		. '<input type="hidden" name="action" value="sbd"><input type="hidden" name="do" value="' . esc_attr( $do ) . '"><input type="hidden" name="key" value="' . esc_attr( $key ) . '">'
		. '<button class="' . esc_attr( $class ) . '"' . $c . '>' . esc_html( $label ) . '</button></form>';
}

function sbd_admin_page() {
	$mode = get_option( 'sbd_mode', 'admins' );
	?>
<div class="wrap">
  <h1>Simpliigence By Design</h1>
  <?php if ( ! empty( $_GET['sbd_msg'] ) ) : // phpcs:ignore ?>
  <div class="notice notice-success"><p><?php echo esc_html( wp_unslash( $_GET['sbd_msg'] ) ); // phpcs:ignore ?></p></div>
  <?php endif; ?>
  <?php if ( ! defined( 'WPSEO_VERSION' ) ) : ?><div class="notice notice-warning"><p>Yoast SEO is not active. The SEO tools below need it.</p></div><?php endif; ?>

  <h2>1. Who sees the new design</h2>
  <form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
    <?php wp_nonce_field( 'sbd' ); ?><input type="hidden" name="action" value="sbd"><input type="hidden" name="do" value="settings">
    <p><label><input type="radio" name="sbd_mode" value="admins" <?php checked( $mode, 'admins' ); ?>> <b>Admins and editors only</b> (safe preview: visitors still see the current site)</label><br>
    <label><input type="radio" name="sbd_mode" value="live" <?php checked( $mode, 'live' ); ?>> <b>Everyone</b> (the new design is live)</label></p>
    <p><label><input type="checkbox" name="sbd_seo" value="1" <?php checked( get_option( 'sbd_seo', 1 ) ); ?>> SEO helpers: richer schema, noindex for categories with fewer than 3 articles, missing image alt text, llms.txt and AI-crawler rules</label></p>
    <p><button class="button button-primary">Save</button></p>
  </form>

  <h2>2. Page layouts</h2>
  <p>"Create preview drafts" makes a private draft of every new page so you can check it before anything changes. "Apply to live page" puts the new layout on the real page and keeps a backup of the old one; "Restore" puts the old one back.</p>
  <p><?php echo sbd_btn( 'preview', 'all', 'Create preview drafts for all pages', 'button button-primary' ); // phpcs:ignore ?></p>
  <table class="widefat striped"><thead><tr><th>Page</th><th>Address</th><th>Status</th><th>Actions</th></tr></thead><tbody>
  <?php foreach ( sbd_layouts() as $l ) :
		$p    = sbd_find_by_path( $l['path'] );
		$prev = get_page_by_path( 'sbd-preview-' . $l['key'], OBJECT, 'page' );
		$bak  = $p ? get_post_meta( $p->ID, '_sbd_backup', true ) : '';
		?>
    <tr>
      <td><b><?php echo esc_html( $l['title'] ); ?></b></td>
      <td><code><?php echo esc_html( $l['path'] ); ?></code></td>
      <td><?php echo $p ? ( $bak ? 'New layout applied' : 'Current layout' ) : '<em>Page not found</em>'; ?><?php echo $prev ? ' · <a href="' . esc_url( get_preview_post_link( $prev ) ) . '" target="_blank">Open preview draft</a> · <a href="' . esc_url( admin_url( 'post.php?post=' . $prev->ID . '&action=elementor' ) ) . '">Edit draft in Elementor</a>' : ''; ?></td>
      <td>
        <?php echo $p ? sbd_btn( 'apply', $l['key'], 'Apply to live page', 'button', 'Replace the content of ' . $l['title'] . ' with the new layout? The old version is backed up.' ) : ''; // phpcs:ignore ?>
        <?php echo $bak ? sbd_btn( 'restore', $l['key'], 'Restore old version', 'button-link' ) : ''; // phpcs:ignore ?>
      </td>
    </tr>
  <?php endforeach; ?>
  </tbody></table>

  <h2>3. SEO titles and meta descriptions (Yoast)</h2>
  <p>Current Yoast values next to the new ones. Titles up to 60 characters and descriptions up to 160 so Google shows them in full. Applying keeps a backup.</p>
  <p><?php echo sbd_btn( 'seo_apply', 'all', 'Apply all new titles and descriptions', 'button button-primary', 'Update the Yoast title and meta description on these pages? The current values are backed up.' ); // phpcs:ignore ?>
     <?php echo sbd_btn( 'seo_restore', 'all', 'Restore previous values', 'button' ); // phpcs:ignore ?></p>
  <table class="widefat striped"><thead><tr><th style="width:18%">Address</th><th>Current (Yoast)</th><th>New</th></tr></thead><tbody>
  <?php foreach ( sbd_seo_rows() as $r ) :
		$p = sbd_find_by_path( $r['path'] );
		$t = $p ? get_post_meta( $p->ID, '_yoast_wpseo_title', true ) : '';
		$d = $p ? get_post_meta( $p->ID, '_yoast_wpseo_metadesc', true ) : '';
		?>
    <tr>
      <td><code><?php echo esc_html( $r['path'] ); ?></code><?php echo $p ? '' : '<br><em>not found</em>'; ?></td>
      <td><b><?php echo esc_html( $t ? $t : '(Yoast default)' ); ?></b> <small>(<?php echo (int) mb_strlen( $t ); ?>)</small><br><?php echo esc_html( $d ); ?> <small>(<?php echo (int) mb_strlen( $d ); ?>)</small></td>
      <td><b><?php echo esc_html( $r['title'] ); ?></b> <small>(<?php echo (int) mb_strlen( $r['title'] ); ?>)</small><br><?php echo esc_html( $r['desc'] ); ?> <small>(<?php echo (int) mb_strlen( $r['desc'] ); ?>)</small></td>
    </tr>
  <?php endforeach; ?>
  </tbody></table>
</div>
	<?php
}

/* Preview drafts never get indexed even if someone shares the link. */
add_filter( 'wpseo_robots', function ( $r ) {
	if ( is_singular( 'page' ) && 0 === strpos( (string) get_post_field( 'post_name', get_queried_object_id() ), 'sbd-preview-' ) ) {
		return 'noindex, nofollow';
	}
	return $r;
}, 30 );
