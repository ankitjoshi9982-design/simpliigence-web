<?php
/**
 * Front end: assets, the sun engine, header, footer.
 */
defined( 'ABSPATH' ) || exit;

/* ---------- Hello Elementor: hand header and footer to this plugin ---------- */
add_filter( 'hello_elementor_header_footer', function ( $show ) {
	return sbd_design_on() ? false : $show;
} );
// Yoast writes the meta description, so the theme must not add a second one.
add_filter( 'hello_elementor_description_meta_tag', '__return_false' );
add_filter( 'hello_elementor_page_title', function ( $show ) {
	return sbd_design_on() && ( is_singular( 'post' ) || is_archive() || is_home() || is_search() || is_404() ) ? false : $show;
} );

add_filter( 'body_class', function ( $c ) {
	if ( sbd_design_on() ) {
		$c[] = 'sbd';
	}
	return $c;
} );

/* ---------- Assets ---------- */
add_action( 'wp_enqueue_scripts', function () {
	if ( ! sbd_design_on() ) {
		return;
	}
	// The old core plugin's files are not needed once this design is on.
	wp_dequeue_style( 'sg-core' );
	wp_dequeue_script( 'sg-core' );
	// Theme CSS from Hello Elementor is replaced by ours.
	wp_dequeue_style( 'hello-elementor' );
	wp_dequeue_style( 'hello-elementor-theme-style' );
	wp_dequeue_style( 'hello-elementor-header-footer' );

	$deps = wp_style_is( 'elementor-frontend', 'registered' ) ? array( 'elementor-frontend' ) : array();
	wp_enqueue_style( 'sbd', SBD_URL . 'assets/css/sbd.css', $deps, SBD_VER );
	wp_enqueue_script( 'sbd-site', SBD_URL . 'assets/js/site.js', array(), SBD_VER, array( 'strategy' => 'defer', 'in_footer' => false ) );
	wp_enqueue_script( 'sbd-scene', SBD_URL . 'assets/js/scene.js', array(), SBD_VER, array( 'strategy' => 'defer', 'in_footer' => false ) );
}, 20 );

/* The sun engine runs inline in <head>, before paint, so the right light shows on first frame. */
add_action( 'wp_head', function () {
	if ( ! sbd_design_on() ) {
		return;
	}
	$js = file_get_contents( SBD_DIR . 'assets/js/sun.js' );
	echo "<script id=\"sbd-sun\">" . $js . "</script>\n"; // phpcs:ignore
	foreach ( array( 'inter-var-latin.woff2', 'source-sans-3-400.woff2' ) as $f ) {
		printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( SBD_URL . 'assets/fonts/' . $f ) );
	}
	echo '<meta name="theme-color" content="#2A63C4">' . "\n";
	// Hide the old core plugin's header and footer if it is still active during preview.
	echo '<style id="sbd-hide-core">#sg-hdr,#sg-ftr,.sg-tabbar,.sg-oc,.sg-oc-bg{display:none!important}</style>' . "\n";
}, 1 );

/* ---------- Icons ---------- */
function sbd_icon( $name, $class = 'ico' ) {
	return '<svg class="' . esc_attr( $class ) . '" aria-hidden="true"><use href="#i-' . esc_attr( $name ) . '"/></svg>';
}

function sbd_sprite() {
	return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
	. '<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></symbol>'
	. '<symbol id="i-chev" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>'
	. '<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h10"/></symbol>'
	. '<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>'
	. '<symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></symbol>'
	. '<symbol id="i-download" viewBox="0 0 24 24"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></symbol>'
	. '<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>'
	. '<symbol id="i-moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></symbol>'
	. '<symbol id="i-sunmoon" viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 0 18z" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="9"/></symbol>'
	. '<symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></symbol>'
	. '<symbol id="i-headset" viewBox="0 0 24 24"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></symbol>'
	. '<symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6.5 6.5-6.5s6.5 2.9 6.5 6.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20c0-2.8-1.7-5.1-4.2-6"/></symbol>'
	. '<symbol id="i-cloud" viewBox="0 0 24 24"><path d="M7 18a5 5 0 0 1-.6-10A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/></symbol>'
	. '<symbol id="i-layers" viewBox="0 0 24 24"><path d="M12 3 2 8l10 5 10-5z"/><path d="m2 13 10 5 10-5"/></symbol>'
	. '<symbol id="i-badge" viewBox="0 0 24 24"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/></symbol>'
	. '<symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></symbol>'
	. '<symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></symbol>'
	. '<symbol id="i-scale" viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></symbol>'
	. '<symbol id="i-flex" viewBox="0 0 24 24"><path d="M4 7h11M4 17h7"/><circle cx="18" cy="7" r="2.5"/><circle cx="14" cy="17" r="2.5"/><path d="M21 17h-4.5"/></symbol>'
	. '<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></symbol>'
	. '<symbol id="i-plug" viewBox="0 0 24 24"><path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/></symbol>'
	. '<symbol id="i-flow" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/><path d="M10 6.5h4a3 3 0 0 1 3 3V14"/></symbol>'
	. '<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/></symbol>'
	. '<symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></symbol>'
	. '<symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></symbol>'
	. '<symbol id="i-in" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></symbol>'
	. '<symbol id="i-yt" viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z"/></symbol>'
	. '<symbol id="i-sf" viewBox="0 0 24 24"><path d="M7 18a5 5 0 0 1-.6-10A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9z"/><path d="M9.5 13.5h5"/></symbol>'
	. '<symbol id="i-quote" viewBox="0 0 24 24"><path d="M9 7H6a2 2 0 0 0-2 2v3h5v5H4M20 7h-3a2 2 0 0 0-2 2v3h5v5h-5"/></symbol>'
	. '<symbol id="i-cloudfill" viewBox="0 0 64 44"><circle cx="17" cy="28" r="11"/><circle cx="32" cy="19" r="16"/><circle cx="48" cy="27" r="12"/><rect x="17" y="24" width="31" height="15"/><rect x="6" y="28" width="54" height="11" rx="5.5"/></symbol>'
	. '</defs></svg>';
}

function sbd_logo( $class = 'logo' ) {
	return '<a class="' . esc_attr( $class ) . '" href="' . sbd_url( '/' ) . '" aria-label="Simpliigence home">'
		. '<img class="l-navy" src="' . esc_url( SBD_URL . 'assets/img/logo-color.webp' ) . '" alt="Simpliigence" width="140" height="30">'
		. '<img class="l-white" src="' . esc_url( SBD_URL . 'assets/img/logo-white.webp' ) . '" alt="Simpliigence" width="140" height="30">'
		. '</a>';
}

function sbd_is_current( $path ) {
	$req = trailingslashit( wp_parse_url( add_query_arg( array() ), PHP_URL_PATH ) );
	return $path === $req || ( '/' !== $path && 0 === strpos( $req, $path ) );
}

/* ---------- Header ---------- */
add_action( 'wp_body_open', function () {
	if ( ! sbd_design_on() ) {
		return;
	}
	$co = sbd_company();
	echo sbd_sprite(); // phpcs:ignore
	?>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr" id="hdr">
  <div class="wrap hdr-in">
    <?php echo sbd_logo(); // phpcs:ignore ?>
    <nav class="nav-wrap" aria-label="Main">
      <ul class="nav">
        <?php foreach ( sbd_menu() as $item ) :
			list( $label, $path, $sub ) = $item;
			$cur = sbd_is_current( $path ) ? ' aria-current="page"' : '';
			?>
        <li<?php echo $sub ? ' class="has-sub"' : ''; ?>><a href="<?php echo sbd_url( $path ); ?>"<?php echo $cur; ?>><?php echo esc_html( $label ); ?><?php echo $sub ? ' ' . sbd_icon( 'chev', 'ico chev' ) : ''; // phpcs:ignore ?></a>
          <?php if ( $sub ) : ?>
          <ul class="sub">
            <?php foreach ( $sub as $s ) : ?>
            <li><a href="<?php echo sbd_url( $s[1] ); ?>"><?php echo sbd_icon( $s[2] ); // phpcs:ignore ?><?php echo esc_html( $s[0] ); ?></a></li>
            <?php endforeach; ?>
          </ul>
          <?php endif; ?>
        </li>
        <?php endforeach; ?>
      </ul>
    </nav>
    <div class="hdr-cta">
      <button class="icon-btn theme-t" type="button" data-sun-toggle aria-label="Light follows the sun where you are" title="Light follows the sun where you are">
        <?php echo sbd_icon( 'sunmoon', 'ico t-auto' ) . sbd_icon( 'sun', 'ico t-light' ) . sbd_icon( 'moon', 'ico t-dark' ); // phpcs:ignore ?>
      </button>
      <a class="btn btn-primary btn-sm hide-sm" href="<?php echo sbd_url( $co['contact'] ); ?>">Talk to a Solution Architect</a>
      <button class="icon-btn" type="button" data-panel-open aria-expanded="false" aria-controls="panel" aria-label="Open menu"><?php echo sbd_icon( 'menu' ); // phpcs:ignore ?></button>
    </div>
  </div>
</header>
<div class="panel-bg" data-panel-close hidden></div>
<aside class="panel" id="panel" aria-label="Menu" hidden>
  <div class="panel-top">
    <?php echo sbd_logo(); // phpcs:ignore ?>
    <button class="icon-btn" type="button" data-panel-close aria-label="Close menu"><?php echo sbd_icon( 'x' ); // phpcs:ignore ?></button>
  </div>
  <nav class="nav-mobile" aria-label="Mobile">
    <ul>
      <?php foreach ( sbd_menu() as $item ) : ?>
      <li><a href="<?php echo sbd_url( $item[1] ); ?>"><?php echo esc_html( $item[0] ); ?></a>
        <?php if ( $item[2] ) : ?><ul><?php foreach ( $item[2] as $s ) : ?><li><a href="<?php echo sbd_url( $s[1] ); ?>"><?php echo esc_html( $s[0] ); ?></a></li><?php endforeach; ?></ul><?php endif; ?>
      </li>
      <?php endforeach; ?>
    </ul>
  </nav>
  <div><p class="panel-h">About Us</p><p><?php echo esc_html( $co['about'] ); ?></p></div>
  <div><p class="panel-h">Contact Info</p>
    <ul class="contact">
      <li><?php echo sbd_icon( 'pin' ); // phpcs:ignore ?><?php echo esc_html( $co['address'] ); ?></li>
      <li><?php echo sbd_icon( 'phone' ); // phpcs:ignore ?><a href="tel:<?php echo esc_attr( $co['phones'][0]['tel'] ); ?>"><?php echo esc_html( $co['phones'][0]['display'] ); ?></a></li>
      <li><?php echo sbd_icon( 'mail' ); // phpcs:ignore ?><a href="mailto:<?php echo esc_attr( $co['email'] ); ?>"><?php echo esc_html( $co['email'] ); ?></a></li>
    </ul>
  </div>
  <a class="btn btn-primary" href="<?php echo sbd_url( $co['contact'] ); ?>">Talk to a Solution Architect <?php echo sbd_icon( 'arrow' ); // phpcs:ignore ?></a>
</aside>
<div id="main">
	<?php
}, 5 );

/* ---------- Footer (printed just before the theme's footer template) ---------- */
add_action( 'get_footer', function () {
	if ( ! sbd_design_on() ) {
		return;
	}
	$co = sbd_company();
	?>
</div><!-- #main -->
<footer class="ftr">
  <div class="wrap">
    <div class="ftr-grid">
      <div class="ftr-brand">
        <a href="<?php echo sbd_url( '/' ); ?>" aria-label="Simpliigence home"><img src="<?php echo esc_url( SBD_URL . 'assets/img/logo-white.webp' ); ?>" alt="Simpliigence" width="150" height="32" loading="lazy"></a>
        <p class="ftr-tag"><?php echo esc_html( $co['tagline'] ); ?></p>
        <p><?php echo esc_html( $co['about'] ); ?></p>
        <div class="social">
          <a href="<?php echo esc_url( $co['linkedin'] ); ?>" aria-label="Simpliigence on LinkedIn" rel="noopener"><?php echo sbd_icon( 'in' ); // phpcs:ignore ?></a>
          <a href="<?php echo esc_url( $co['youtube'] ); ?>" aria-label="Simpliigence on YouTube" rel="noopener"><?php echo sbd_icon( 'yt' ); // phpcs:ignore ?></a>
          <a href="<?php echo esc_url( $co['appexchange'] ); ?>" aria-label="Simpliigence on Salesforce AppExchange" rel="noopener"><?php echo sbd_icon( 'sf' ); // phpcs:ignore ?></a>
        </div>
      </div>
      <nav aria-label="Quick Links"><p class="ftr-h">Quick Links</p><ul>
        <li><a href="<?php echo sbd_url( '/about-simpliigence/' ); ?>">About Us</a></li>
        <li><a href="<?php echo sbd_url( '/customers/' ); ?>">Customers</a></li>
        <li><a href="<?php echo sbd_url( '/insights/' ); ?>">Insights</a></li>
        <li><a href="<?php echo esc_url( $co['careers'] ); ?>" rel="noopener">Careers</a></li>
        <li><a href="<?php echo sbd_url( '/privacy-policy/' ); ?>">Privacy Policy</a></li>
        <li><a href="<?php echo sbd_url( $co['contact'] ); ?>">Talk to a Solution Architect</a></li>
      </ul></nav>
      <nav aria-label="Our Services"><p class="ftr-h">Our Services</p><ul>
        <li><a href="<?php echo sbd_url( '/expertise/enterprise-by-design/' ); ?>">Enterprise By Design</a></li>
        <li><a href="<?php echo sbd_url( '/expertise/concierge-by-design/' ); ?>">Concierge By Design</a></li>
        <li><a href="<?php echo sbd_url( '/expertise/salesforce-by-design/' ); ?>">Salesforce By Design</a></li>
        <li><a href="<?php echo sbd_url( '/expertise/placement-by-design/' ); ?>">Placement By Design</a></li>
      </ul></nav>
      <div><p class="ftr-h">Contact Us</p><ul class="contact">
        <?php foreach ( $co['phones'] as $p ) : ?>
        <li><?php echo sbd_icon( 'phone' ); // phpcs:ignore ?><a href="tel:<?php echo esc_attr( $p['tel'] ); ?>"><?php echo esc_html( $p['display'] ); ?> <small>(<?php echo esc_html( $p['label'] ); ?>)</small></a></li>
        <?php endforeach; ?>
        <li><?php echo sbd_icon( 'mail' ); // phpcs:ignore ?><a href="mailto:<?php echo esc_attr( $co['email'] ); ?>"><?php echo esc_html( $co['email'] ); ?></a></li>
      </ul></div>
    </div>
    <div class="ftr-bot">
      <span>&copy; <?php echo esc_html( wp_date( 'Y' ) ); ?> Simpliigence. All rights reserved.</span>
    </div>
  </div>
</footer>
	<?php
}, 5 );

/* Shared building blocks that page layouts can call as shortcodes. */
add_shortcode( 'sbd_contact_card', function ( $a ) {
	$a  = shortcode_atts( array( 'pdf' => '', 'pdf_title' => '' ), $a );
	$co = sbd_company();
	ob_start();
	?>
<aside class="contact-card">
  <p class="cc-h">Talk to A Solution Architect</p>
  <ul class="contact">
    <?php foreach ( $co['phones'] as $p ) : ?>
    <li><?php echo sbd_icon( 'phone' ); // phpcs:ignore ?><a href="tel:<?php echo esc_attr( $p['tel'] ); ?>"><?php echo esc_html( $p['display'] ); ?> <small>(<?php echo esc_html( $p['label'] ); ?>)</small></a></li>
    <?php endforeach; ?>
    <li><?php echo sbd_icon( 'mail' ); // phpcs:ignore ?><a href="mailto:<?php echo esc_attr( $co['email'] ); ?>"><?php echo esc_html( $co['email'] ); ?></a></li>
  </ul>
  <a class="btn btn-primary" href="<?php echo sbd_url( $co['contact'] ); ?>">Contact us <?php echo sbd_icon( 'arrow' ); // phpcs:ignore ?></a>
  <?php if ( $a['pdf'] ) : ?>
  <a class="cc-pdf" href="<?php echo esc_url( home_url( $a['pdf'] ) ); ?>" download>
    <span class="cc-pdf-ic">PDF</span>
    <span><small>Resource Guide</small><b><?php echo esc_html( $a['pdf_title'] ); ?></b><em>Full capability overview, engagement models &amp; delivery framework</em></span>
    <?php echo sbd_icon( 'download' ); // phpcs:ignore ?>
  </a>
  <?php endif; ?>
</aside>
	<?php
	return ob_get_clean();
} );

// The live site shows no comment form on articles; keep it that way with the new design.
add_filter( 'comments_open', function ( $open ) {
	return ( ! is_admin() && sbd_design_on() && is_singular( 'post' ) ) ? false : $open;
} );


/*
 * FAQ accordions: the team edits questions in Elementor's normal Accordion widget (with FAQ schema on),
 * but on the public page each item is printed as a native <details> element. That keeps it working
 * without JavaScript, keyboard-accessible, and free of the link-without-address and ARIA warnings
 * that the default accordion markup triggers in Lighthouse.
 */
add_filter( 'elementor/widget/render_content', function ( $html, $widget ) {
	if ( 'accordion' !== $widget->get_name() || is_admin() ) {
		return $html;
	}
	if ( class_exists( '\Elementor\Plugin' ) && ( \Elementor\Plugin::$instance->editor->is_edit_mode() || \Elementor\Plugin::$instance->preview->is_preview_mode() ) ) {
		return $html;
	}
	$first = true;
	return preg_replace_callback(
		'#<div class="elementor-accordion-item">\s*<(h[1-6]|div|span|p)\b[^>]*class="elementor-tab-title"[^>]*>.*?<a class="elementor-accordion-title"[^>]*>(.*?)</a>\s*</\1>\s*<div [^>]*class="elementor-tab-content[^"]*"[^>]*>(.*?)</div>\s*</div>#s',
		function ( $m ) use ( &$first ) {
			$open  = $first ? ' open' : '';
			$first = false;
			$tag   = in_array( $m[1], array( 'h2', 'h3', 'h4', 'h5', 'h6' ), true ) ? $m[1] : 'span';
			return '<details class="faq-item"' . $open . '><summary class="faq-q"><' . $tag . ' class="faq-t">' . $m[2] . '</' . $tag . '><span class="faq-ic" aria-hidden="true"></span></summary><div class="faq-a">' . $m[3] . '</div></details>';
		},
		$html
	);
}, 10, 2 );
