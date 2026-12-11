<?php
/**
 * SEO, AEO and GEO helpers. Yoast stays in charge of titles, descriptions, canonicals,
 * sitemaps and the base schema graph; this file adds what Yoast does not do on its own.
 * Everything here can be switched off in Settings > Simpliigence ("SEO helpers").
 */
defined( 'ABSPATH' ) || exit;

function sbd_seo_on() {
	return (bool) get_option( 'sbd_seo', 1 );
}

/* ---------- Schema: richer Organization, services, people, page types ---------- */
function sbd_services() {
	return array(
		'enterprise-by-design' => array( 'Enterprise By Design', 'Go to market faster and manage enterprise complexity with Salesforce implementation services designed for faster turnaround, global scale, and sustained performance. Complementary to your own teams managing Salesforce integration services and Salesforce ERP integration across regions and functions.', 'Enterprise Salesforce consulting' ),
		'concierge-by-design'  => array( 'Concierge By Design', 'Enhance your CRM without overextending your team or compromising quality. Our Salesforce managed services cover strategic planning, system optimization, reporting, and day-to-day operations – end to end.', 'Salesforce managed services' ),
		'placement-by-design'  => array( 'Placement By Design', 'Access talent exactly when and how you need it, with professionals who understand both technology and your business context. Certified talent deployed with precision. Embedded, fractional, or full-delivery to support mission-critical initiatives.', 'Enterprise IT staffing' ),
		'salesforce-by-design' => array( 'Salesforce By Design', 'Transform your business with our Salesforce implementation services and architecture expertise that evolves with your ambitions. A trusted Salesforce implementation partner that designs for speed and focus — backed by end-to-end Salesforce integration services capabilities.', 'Salesforce implementation' ),
	);
}

function sbd_service_node( $slug ) {
	$s   = sbd_services()[ $slug ];
	$url = home_url( '/expertise/' . $slug . '/' );
	$n   = array(
		'@type'       => 'Service',
		'@id'         => $url . '#service',
		'name'        => $s[0],
		'serviceType' => $s[2],
		'description' => $s[1],
		'url'         => $url,
		'provider'    => array( '@id' => home_url( '/#organization' ) ),
		'areaServed'  => array( 'US', 'CA' ),
		'category'    => 'Salesforce Consulting',
	);
	if ( 'concierge-by-design' === $slug ) {
		$n['offers'] = array(
			array( '@type' => 'Offer', 'name' => 'Pay-As-You-Go', 'price' => '99', 'priceCurrency' => 'USD', 'priceSpecification' => array( '@type' => 'UnitPriceSpecification', 'price' => '99', 'priceCurrency' => 'USD', 'unitText' => 'hour' ) ),
			array( '@type' => 'Offer', 'name' => 'Unlimited Lite', 'price' => '1999', 'priceCurrency' => 'USD', 'priceSpecification' => array( '@type' => 'UnitPriceSpecification', 'price' => '1999', 'priceCurrency' => 'USD', 'unitText' => 'month' ) ),
			array( '@type' => 'Offer', 'name' => 'Unlimited Full', 'price' => '2999', 'priceCurrency' => 'USD', 'priceSpecification' => array( '@type' => 'UnitPriceSpecification', 'price' => '2999', 'priceCurrency' => 'USD', 'unitText' => 'month' ) ),
		);
	}
	return $n;
}

function sbd_people() {
	return array(
		array( 'Raghu Seetharam', 'Founder & CEO' ),
		array( 'Vivin Deshpande', 'Co-founder & CTO' ),
		array( 'Sudha R', 'Co-founder' ),
		array( 'Anupama B', 'Senior Director, Technical Architect' ),
		array( 'Scott Murray', 'Senior Director' ),
		array( 'Manjunath Tadahal', 'Director, India Operations' ),
		array( 'Ankit Kedia', 'VP Sales, Global' ),
	);
}

add_filter( 'wpseo_schema_graph', function ( $graph ) {
	if ( ! sbd_seo_on() ) {
		return $graph;
	}
	$co   = sbd_company();
	$org  = home_url( '/#organization' );
	$path = trailingslashit( (string) wp_parse_url( get_permalink(), PHP_URL_PATH ) );

	// If Yoast is not set to "Organization" (Yoast > Settings > Site representation), add the node ourselves.
	if ( ! in_array( $org, array_column( $graph, '@id' ), true ) ) {
		$graph[] = array(
			'@type' => 'Organization',
			'@id'   => $org,
			'name'  => $co['name'],
			'url'   => home_url( '/' ),
			'logo'  => array( '@type' => 'ImageObject', '@id' => home_url( '/#logo' ), 'url' => SBD_URL . 'assets/img/logo-color.webp', 'caption' => $co['name'] ),
		);
		foreach ( $graph as &$n ) {
			if ( isset( $n['@type'] ) && 'WebSite' === $n['@type'] ) {
				$n['publisher'] = array( '@id' => $org );
			}
		}
		unset( $n );
	}

	foreach ( $graph as &$node ) {
		if ( isset( $node['@id'] ) && $node['@id'] === $org ) {
			$node['@type']        = array( 'Organization', 'ProfessionalService' );
			$node['sameAs']       = array( $co['linkedin'], $co['youtube'], $co['appexchange'] );
			$node['slogan']       = 'Transformation, By Design.';
			$node['description']  = 'Simpliigence is an architecture-first accredited Salesforce consulting partner. We help high-growth companies design, implement, and manage scalable Salesforce solutions, with integration, automation, and AI built in from day one.';
			$node['foundingDate'] = '2020';
			$node['email']        = $co['email'];
			$node['telephone']    = '+1-973-218-4840';
			$node['address']      = array( '@type' => 'PostalAddress', 'streetAddress' => '100 Franklin Square Dr, 4th Floor', 'addressLocality' => 'Somerset', 'addressRegion' => 'NJ', 'postalCode' => '08873', 'addressCountry' => 'US' );
			$node['areaServed']   = array( 'US', 'CA' );
			$node['founder']      = array( '@id' => home_url( '/about-simpliigence/#raghu-seetharam' ) );
			$node['knowsAbout']   = array( 'Salesforce implementation', 'Salesforce managed services', 'Salesforce integration', 'Agentforce', 'Sales Cloud', 'Service Cloud', 'Field Service', 'Revenue Cloud (CPQ)', 'Marketing Cloud', 'MuleSoft', 'Salesforce data migration', 'Salesforce architecture', 'Enterprise IT staffing' );
			$node['contactPoint'] = array(
				array( '@type' => 'ContactPoint', 'telephone' => '+1-973-218-4840', 'email' => $co['email'], 'contactType' => 'sales', 'areaServed' => 'US' ),
				array( '@type' => 'ContactPoint', 'telephone' => '+1-548-325-8910', 'email' => $co['email'], 'contactType' => 'sales', 'areaServed' => 'CA' ),
			);
		}
	}
	unset( $node );

	if ( is_front_page() || '/expertise/' === $path ) {
		$items = array();
		$i     = 0;
		foreach ( array_keys( sbd_services() ) as $slug ) {
			$graph[] = sbd_service_node( $slug );
			$items[] = array( '@type' => 'ListItem', 'position' => ++$i, 'item' => array( '@id' => home_url( '/expertise/' . $slug . '/#service' ) ) );
		}
		$graph[] = array( '@type' => 'ItemList', '@id' => home_url( '/#services' ), 'name' => 'Salesforce Services, By Design', 'itemListElement' => $items );
	}
	if ( preg_match( '#^/expertise/([a-z-]+)/$#', $path, $m ) && isset( sbd_services()[ $m[1] ] ) ) {
		$graph[] = sbd_service_node( $m[1] );
	}
	if ( '/about-simpliigence/' === $path ) {
		foreach ( sbd_people() as $p ) {
			$graph[] = array( '@type' => 'Person', '@id' => home_url( '/about-simpliigence/#' . sanitize_title( $p[0] ) ), 'name' => $p[0], 'jobTitle' => $p[1], 'worksFor' => array( '@id' => $org ) );
		}
		$graph[] = array( '@type' => 'AboutPage', '@id' => home_url( '/about-simpliigence/#aboutpage' ), 'url' => home_url( '/about-simpliigence/' ), 'name' => 'About Simpliigence', 'about' => array( '@id' => $org ) );
	}
	if ( '/talk-to-a-solution-architect/' === $path ) {
		$graph[] = array( '@type' => 'ContactPage', '@id' => home_url( '/talk-to-a-solution-architect/#contactpage' ), 'url' => home_url( '/talk-to-a-solution-architect/' ), 'name' => 'Talk to a Solution Architect', 'description' => 'A 20-minute conversation is designed to help you evaluate: Prioritization clarity, Roadmap alignment, Governance structure, Technical debt exposure, AI readiness foundations.', 'about' => array( '@id' => $org ) );
	}
	return $graph;
}, 20 );

/* ---------- Thin category pages (fewer than 3 articles): noindex, and out of the sitemap ---------- */
function sbd_thin_term_ids() {
	$ids = array();
	foreach ( get_terms( array( 'taxonomy' => 'category', 'hide_empty' => false ) ) as $t ) {
		if ( $t->count < 3 ) {
			$ids[] = $t->term_id;
		}
	}
	return $ids;
}
add_filter( 'wpseo_robots', function ( $robots ) {
	if ( sbd_seo_on() && is_category() && in_array( get_queried_object_id(), sbd_thin_term_ids(), true ) ) {
		return 'noindex, follow';
	}
	return $robots;
} );
add_filter( 'wpseo_exclude_from_sitemap_by_term_ids', function ( $ids ) {
	return sbd_seo_on() ? array_merge( (array) $ids, sbd_thin_term_ids() ) : $ids;
} );

/* ---------- Images in articles without an alt attribute get the image's own alt or title ---------- */
add_filter( 'wp_content_img_tag', function ( $tag, $context, $attachment_id ) {
	if ( ! sbd_seo_on() || preg_match( '/\salt=/', $tag ) ) {
		return $tag;
	}
	$alt = $attachment_id ? get_post_meta( $attachment_id, '_wp_attachment_image_alt', true ) : '';
	if ( ! $alt && $attachment_id ) {
		$alt = get_the_title( $attachment_id );
	}
	if ( ! $alt ) {
		$alt = get_the_title();
	}
	return str_replace( '<img ', '<img alt="' . esc_attr( wp_strip_all_tags( $alt ) ) . '" ', $tag );
}, 10, 3 );

/* ---------- llms.txt (only used when there is no llms.txt file on the server) ---------- */
add_action( 'parse_request', function ( $wp ) {
	if ( ! sbd_seo_on() || 'llms.txt' !== trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' ) ) { // phpcs:ignore
		return;
	}
	header( 'Content-Type: text/plain; charset=utf-8' );
	header( 'X-Robots-Tag: noindex' );
	echo sbd_llms_txt(); // phpcs:ignore
	exit;
} );

function sbd_llms_txt() {
	$l   = array();
	$l[] = '# Simpliigence';
	$l[] = '';
	$l[] = '> Simpliigence is an architecture-first accredited Salesforce consulting partner offering Salesforce implementation, managed services, integration and enterprise IT staffing.';
	$l[] = '';
	$l[] = 'Simpliigence helps high-growth companies design, implement, and manage scalable Salesforce solutions, with integration, automation, and AI built in from day one. Founded in 2020. Teams across the US, Canada and India with 24x7x365 delivery. Contact: bydesign@simpliigence.com, +1 (973) 218-4840 (USA), +1 (548) 325-8910 (CA).';
	$l[] = '';
	$l[] = '## Services';
	foreach ( sbd_services() as $slug => $s ) {
		$l[] = '- [' . $s[0] . '](' . home_url( '/expertise/' . $slug . '/' ) . '): ' . $s[1];
	}
	$l[] = '';
	$l[] = '## Key pages';
	foreach ( array( 'Expertise' => '/expertise/', 'Simpliigence By Design' => '/simpliigence-by-design/', 'Customers' => '/customers/', 'Insights' => '/insights/', 'About Simpliigence' => '/about-simpliigence/', 'Talk to a Solution Architect' => '/talk-to-a-solution-architect/' ) as $t => $p ) {
		$l[] = '- [' . $t . '](' . home_url( $p ) . ')';
	}
	$l[] = '';
	$l[] = '## Insights';
	foreach ( get_posts( array( 'numberposts' => 15, 'post_status' => 'publish' ) ) as $p ) {
		$l[] = '- [' . html_entity_decode( get_the_title( $p ), ENT_QUOTES ) . '](' . get_permalink( $p ) . ')';
	}
	return implode( "\n", $l ) . "\n";
}

/* ---------- robots.txt: allow AI search crawlers (only used when there is no robots.txt file) ---------- */
add_filter( 'robots_txt', function ( $txt ) {
	if ( ! sbd_seo_on() || false !== stripos( $txt, 'GPTBot' ) ) {
		return $txt;
	}
	$bots = array( 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'PerplexityBot', 'Google-Extended', 'Applebot-Extended', 'Bingbot' );
	$add  = "# AI assistants and answer engines\n";
	foreach ( $bots as $b ) {
		$add .= "User-agent: {$b}\nAllow: /\nDisallow: /wp-admin/\n\n";
	}
	return $add . '# LLM summary: ' . home_url( '/llms.txt' ) . "\n\n" . $txt;
}, 20 );
