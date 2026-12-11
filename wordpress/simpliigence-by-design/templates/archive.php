<?php
/**
 * Category / author / tag archive in the Simpliigence design.
 */
defined( 'ABSPATH' ) || exit;
get_header();
$title = is_category() ? single_cat_title( '', false ) : ( is_author() ? get_the_author_meta( 'display_name', (int) get_query_var( 'author' ) ) : get_the_archive_title() );
$desc  = get_the_archive_description();
?>
<main class="site-main" id="content">
<section class="phero">
  <div class="wrap ph-in">
    <?php echo sbd_breadcrumbs( array( array( 'Home', home_url( '/' ) ), array( 'Insights', home_url( '/insights/' ) ), array( wp_strip_all_tags( $title ) ) ) ); // phpcs:ignore ?>
    <p class="eyebrow"><?php echo is_author() ? 'Author' : 'Insights'; ?></p>
    <h1><?php echo esc_html( wp_strip_all_tags( $title ) ); ?></h1>
    <?php if ( $desc ) : ?><div class="lede"><?php echo wp_kses_post( $desc ); ?></div><?php endif; ?>
  </div>
</section>
<section class="sec sec-tight">
  <div class="wrap">
    <?php if ( have_posts() ) : ?>
    <div class="post-grid">
      <?php while ( have_posts() ) : the_post(); echo sbd_post_card( get_the_ID(), 'medium_large', 'h2', true ); endwhile; // phpcs:ignore ?>
    </div>
    <?php
	$links = paginate_links( array( 'prev_text' => '&larr;', 'next_text' => '&rarr;' ) );
	if ( $links ) {
		echo '<nav class="pager" aria-label="Pages">' . $links . '</nav>'; // phpcs:ignore
	}
	?>
    <?php else : ?>
    <p>No insights yet.</p>
    <?php endif; ?>
  </div>
</section>
</main>
<?php
get_footer();
