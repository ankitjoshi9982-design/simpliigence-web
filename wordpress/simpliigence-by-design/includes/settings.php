<?php
/**
 * Company details used by the header, footer, schema and llms.txt. Edit here, in one place.
 */
defined( 'ABSPATH' ) || exit;

function sbd_company() {
	return apply_filters( 'sbd_company', array(
		'name'      => 'Simpliigence',
		'legal'     => 'Simpliigence Technologies Pvt. Ltd.',
		'tagline'   => 'By Design.',
		'about'     => 'We are your partners in innovation; delivering impact today and shaping advantage for tomorrow.',
		'address'   => '100 Franklin Square Dr, 4th Floor, Somerset, NJ 08873',
		'phones'    => array(
			array( 'label' => 'USA', 'display' => '+1 (973) 218-4840', 'tel' => '+19732184840' ),
			array( 'label' => 'CA', 'display' => '+1 (548) 325-8910', 'tel' => '+15483258910' ),
		),
		'email'     => 'bydesign@simpliigence.com',
		'linkedin'  => 'https://www.linkedin.com/company/simpliigence/',
		'youtube'   => 'https://www.youtube.com/@Simpliigence',
		'appexchange' => 'https://appexchange.salesforce.com/appxConsultingListingDetail?listingId=a0N4V00000GcIU2UAN',
		'careers'   => 'https://careers.simpliigence.com/jobs/Careers',
		'contact'   => '/talk-to-a-solution-architect/',
	) );
}

/** Main menu. Paths are relative to the site, so the same plugin works on staging and live. */
function sbd_menu() {
	return apply_filters( 'sbd_menu', array(
		array( 'Expertise', '/expertise/', array(
			array( 'Enterprise By Design', '/expertise/enterprise-by-design/', 'globe' ),
			array( 'Concierge By Design', '/expertise/concierge-by-design/', 'headset' ),
			array( 'Salesforce By Design', '/expertise/salesforce-by-design/', 'cloud' ),
			array( 'Placement By Design', '/expertise/placement-by-design/', 'users' ),
		) ),
		array( 'About Simpliigence', '/about-simpliigence/', array(
			array( 'Simpliigence By Design', '/simpliigence-by-design/', 'layers' ),
		) ),
		array( 'Customers', '/customers/', array() ),
		array( 'Insights', '/insights/', array() ),
	) );
}

function sbd_url( $path ) {
	return esc_url( home_url( $path ) );
}
