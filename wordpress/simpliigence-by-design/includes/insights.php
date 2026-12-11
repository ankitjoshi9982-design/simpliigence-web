<?php
/**
 * Insights: listings (shortcode), article page extras, archive template.
 * Listings always read the latest posts, so new articles appear everywhere automatically.
 */
defined( 'ABSPATH' ) || exit;

function sbd_post_card( $post_id, $size = 'medium_large', $heading = 'h3', $show_excerpt = false ) {
	$link  = get_permalink( $post_id );
	$title = get_the_title( $post_id );
	$cats  = get_the_category( $post_id );
	$cat   = $cats ? $cats[0]->name : '';
	$img   = get_the_post_thumbnail( $post_id, $size, array( 'loading' => 'lazy', 'alt' => '' ) );
	$out   = '<article class="card-post"><a class="cp-link" href="' . esc_url( $link ) . '">';
	$out  .= '<span class="cp-img">' . ( $img ? $img : '' ) . '</span>';
	$out  .= '<span class="cp-body">';
	$out  .= '<span class="cp-meta">' . ( $cat ? '<span class="cp-cat">' . esc_html( $cat ) . '</span>' : '' ) . '<time datetime="' . esc_attr( get_the_date( 'c', $post_id ) ) . '">' . esc_html( get_the_date( 'M j, Y', $post_id ) ) . '</time></span>';
	$out  .= '<' . $heading . ' class="cp-title">' . esc_html( $title ) . '</' . $heading . '>';
	if ( $show_excerpt ) {
		$out .= '<span class="cp-ex">' . esc_html( wp_trim_words( get_the_excerpt( $post_id ), 24 ) ) . '</span>';
	}
	$out .= '<span class="link">Read insight ' . sbd_icon( 'arrow' ) . '</span>';
	$out .= '</span></a></article>';
	return $out;
}

/**
 * [sbd_insights layout="feature|cards|archive" count="3" heading="h3"]
 * feature : one large card plus a list (homepage)
 * cards   : a row of cards (service pages, article page)
 * archive : grid with pagination (Insights page)
 */
add_shortcode( 'sbd_insights', function ( $a ) {
	$a     = shortcode_atts( array( 'layout' => 'cards', 'count' => 3, 'exclude' => 0, 'cat' => '' ), $a );
	$paged = max( 1, (int) get_query_var( 'paged' ), (int) get_query_var( 'page' ) );
	$args  = array(
		'post_type'           => 'post',
		'post_status'         => 'publish',
		'posts_per_page'      => (int) $a['count'],
		'ignore_sticky_posts' => true,
		'no_found_rows'       => 'archive' !== $a['layout'],
	);
	if ( 'archive' === $a['layout'] ) {
		$args['paged'] = $paged;
	}
	if ( $a['exclude'] ) {
		$args['post__not_in'] = array( (int) $a['exclude'] );
	}
	if ( $a['cat'] ) {
		$args['cat'] = (int) $a['cat'];
	}
	$q = new WP_Query( $args );
	if ( ! $q->have_posts() ) {
		return '';
	}
	$ids = wp_list_pluck( $q->posts, 'ID' );
	$out = '';
	if ( 'feature' === $a['layout'] ) {
		$first = array_shift( $ids );
		$out  .= '<div class="ins-grid"><a class="feat" href="' . esc_url( get_permalink( $first ) ) . '">'
			. get_the_post_thumbnail( $first, 'medium_large', array( 'loading' => 'lazy', 'alt' => '' ) )
			. '<div class="feat-body"><time datetime="' . esc_attr( get_the_date( 'c', $first ) ) . '">' . esc_html( get_the_date( 'M j, Y', $first ) ) . '</time>'
			. '<h3>' . esc_html( get_the_title( $first ) ) . '</h3><span class="link">Read insight ' . sbd_icon( 'arrow' ) . '</span></div></a><ul class="ins-list">';
		foreach ( $ids as $id ) {
			$out .= '<li><a href="' . esc_url( get_permalink( $id ) ) . '">' . get_the_post_thumbnail( $id, 'medium', array( 'loading' => 'lazy', 'alt' => '' ) )
				. '<span><time datetime="' . esc_attr( get_the_date( 'c', $id ) ) . '">' . esc_html( get_the_date( 'M j, Y', $id ) ) . '</time><b>' . esc_html( get_the_title( $id ) ) . '</b></span></a></li>';
		}
		$out .= '</ul></div>';
	} elseif ( 'archive' === $a['layout'] ) {
		$out .= '<div class="post-grid">';
		foreach ( $ids as $i => $id ) {
			$out .= sbd_post_card( $id, 'medium_large', 'h2', true );
		}
		$out .= '</div>';
		$links = paginate_links( array(
			'total'     => $q->max_num_pages,
			'current'   => $paged,
			'prev_text' => '&larr;<span class="screen-reader-text"> Previous</span>',
			'next_text' => '<span class="screen-reader-text">Next </span>&rarr;',
		) );
		if ( $links ) {
			$out .= '<nav class="pager" aria-label="Insights pages">' . $links . '</nav>';
		}
	} else {
		$out .= '<div class="post-row">';
		foreach ( $ids as $id ) {
			$out .= sbd_post_card( $id );
		}
		$out .= '</div>';
	}
	wp_reset_postdata();
	return $out;
} );

/* ---------- Article page: hero, author/date line, closing CTA, related insights ---------- */
function sbd_reading_minutes( $post_id ) {
	$words = str_word_count( wp_strip_all_tags( get_post_field( 'post_content', $post_id ) ) );
	return max( 1, (int) round( $words / 220 ) );
}

function sbd_breadcrumbs( $items ) {
	$out = '<nav class="crumbs" aria-label="Breadcrumb"><ol>';
	foreach ( $items as $i => $it ) {
		$out .= '<li>' . ( isset( $it[1] ) ? '<a href="' . esc_url( $it[1] ) . '">' . esc_html( $it[0] ) . '</a>' : '<span aria-current="page">' . esc_html( $it[0] ) . '</span>' ) . '</li>';
	}
	return $out . '</ol></nav>';
}

add_filter( 'the_content', function ( $content ) {
	if ( ! sbd_design_on() || ! is_singular( 'post' ) || ! in_the_loop() || ! is_main_query() ) {
		return $content;
	}
	$id    = get_the_ID();
	$cats  = get_the_category( $id );
	$cat   = $cats ? $cats[0] : null;
	$crumb = array( array( 'Home', home_url( '/' ) ), array( 'Insights', home_url( '/insights/' ) ) );
	if ( $cat ) {
		$crumb[] = array( $cat->name, get_category_link( $cat ) );
	}
	$crumb[] = array( get_the_title( $id ) );

	$head  = '<header class="art-hero"><div class="wrap art-head">' . sbd_breadcrumbs( $crumb );
	$head .= $cat ? '<p class="eyebrow">' . esc_html( $cat->name ) . '</p>' : '';
	$head .= '<h1>' . esc_html( get_the_title( $id ) ) . '</h1>';
	$head .= '<p class="art-meta"><span>By ' . esc_html( get_the_author_meta( 'display_name', (int) get_post_field( 'post_author', $id ) ) ) . '</span>'
		. '<time datetime="' . esc_attr( get_the_date( 'c', $id ) ) . '">' . esc_html( get_the_date( 'F j, Y', $id ) ) . '</time>';
	if ( get_the_modified_date( 'Ymd', $id ) > get_the_date( 'Ymd', $id ) ) {
		$head .= '<span>Updated <time datetime="' . esc_attr( get_the_modified_date( 'c', $id ) ) . '">' . esc_html( get_the_modified_date( 'F j, Y', $id ) ) . '</time></span>';
	}
	$head .= '<span>' . sbd_reading_minutes( $id ) . ' min read</span></p></div>';
	if ( has_post_thumbnail( $id ) ) {
		$head .= '<div class="wrap"><figure class="art-img">' . get_the_post_thumbnail( $id, 'large', array( 'loading' => 'eager', 'fetchpriority' => 'high' ) ) . '</figure></div>';
	}
	$head .= '</header>';

	$co    = sbd_company();
	$foot  = '<aside class="art-cta"><p class="eyebrow">Talk to A Solution Architect</p><p class="art-cta-h">Build What Matters, By Design.</p>'
		. '<a class="btn btn-gold btn-lg" href="' . sbd_url( $co['contact'] ) . '">Talk to a Solution Architect ' . sbd_icon( 'arrow' ) . '</a></aside>';
	$related = do_shortcode( '[sbd_insights layout="cards" count="3" exclude="' . $id . '"]' );
	$foot .= $related ? '<section class="art-related" aria-labelledby="rel-h"><h2 id="rel-h">More Insights</h2>' . $related . '</section>' : '';

	return $head . '<div class="wrap art-body"><div class="prose">' . $content . '</div></div><div class="wrap">' . $foot . '</div>';
}, 20 );

/* ---------- Category, author and blog archives use the same card grid ---------- */
add_filter( 'template_include', function ( $tpl ) {
	if ( sbd_design_on() && ( is_category() || is_author() || is_tag() || ( is_home() && ! is_front_page() ) ) ) {
		return SBD_DIR . 'templates/archive.php';
	}
	return $tpl;
}, 99 );
