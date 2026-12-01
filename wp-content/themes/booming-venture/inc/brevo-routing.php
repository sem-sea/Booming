<?php
/**
 * Brevo routing for the Contact Form 7 forms.
 *
 * The three forms (Growth Guide, Newsletter, Contact) are shared by the
 * English and Dutch pages. This file sends each submission to the right
 * Brevo list and email template for its language:
 *
 *   Growth Guide  EN list 2,  NL list 10  · email EN 17, NL 12
 *                 + tips list (EN 12, NL 11) only when the visitor ticks
 *                   the consent box; the Brevo workflow on that list sends
 *                   the day 3 and day 7 emails.
 *   Newsletter    EN list 3,  NL list 13  · email EN 20, NL 15
 *   Contact       list 4 (both)           · email EN 21, NL 16
 *
 * It also sends the confirmation email itself. Contact Form 7 only sends it
 * when Brevo returns a new contact id, so visitors who were already in Brevo
 * never got their guide.
 *
 * IDs can be changed without a release via the bv_brevo_map option
 * (same shape as bv_brevo_map_defaults()) or the bv_brevo_map filter.
 *
 * @package BoomingVenture
 */

defined( 'ABSPATH' ) || exit;

const BV_BREVO_TIPS_FIELD = 'bv-tips';

function bv_brevo_map_defaults(): array {
	return [
		108 => [
			'en' => [ 'lists' => [ 2 ], 'tips' => 12, 'template' => 17 ],
			'nl' => [ 'lists' => [ 10 ], 'tips' => 11, 'template' => 12 ],
		],
		110 => [
			'en' => [ 'lists' => [ 3 ], 'template' => 20 ],
			'nl' => [ 'lists' => [ 13 ], 'template' => 15 ],
		],
		107 => [
			'en' => [ 'lists' => [ 4 ], 'template' => 21 ],
			'nl' => [ 'lists' => [ 4 ], 'template' => 16 ],
		],
	];
}

function bv_brevo_map(): array {
	$map = bv_brevo_map_defaults();
	$opt = get_option( 'bv_brevo_map' );
	if ( is_array( $opt ) ) {
		$map = array_replace_recursive( $map, $opt );
	}
	return (array) apply_filters( 'bv_brevo_map', $map );
}

/** Route for the current submission, or null when this form is not mapped. */
function bv_brevo_route(): ?array {
	if ( ! class_exists( 'WPCF7_Submission' ) ) return null;
	$submission = WPCF7_Submission::get_instance();
	if ( ! $submission ) return null;
	$form = $submission->get_contact_form();
	if ( ! $form ) return null;
	$map  = bv_brevo_map();
	$id   = (int) $form->id();
	if ( empty( $map[ $id ] ) ) return null;
	$lang = ( function_exists( 'bv_cf7_is_nl' ) && bv_cf7_is_nl() ) ? 'nl' : 'en';
	$route = $map[ $id ][ $lang ] ?? null;
	return is_array( $route ) ? $route + [ 'lang' => $lang, 'form' => $id ] : null;
}

function bv_brevo_tips_consent(): bool {
	// phpcs:ignore WordPress.Security.NonceVerification.Missing -- CF7 verifies the submission.
	return ! empty( $_POST[ BV_BREVO_TIPS_FIELD ] );
}

/* Lists: language list, plus the tips list only with explicit consent. */
add_filter( 'wpcf7_sendinblue_contact_parameters', static function ( $params ) {
	$route = bv_brevo_route();
	if ( ! $route || ! is_array( $params ) ) return $params;

	$lists = array_map( 'intval', (array) ( $route['lists'] ?? [] ) );
	if ( ! empty( $route['tips'] ) && bv_brevo_tips_consent() ) {
		$lists[] = (int) $route['tips'];
	}
	if ( $lists ) {
		$params['listIds'] = array_values( array_unique( array_filter( $lists ) ) );
	}

	$attrs = (array) ( $params['attributes'] ?? [] );
	unset( $attrs['BV-TIPS'], $attrs['TIPS'] );
	$params['attributes'] = (object) $attrs;

	return $params;
}, 20 );

/* Email: language template, sent right away (also for returning contacts). */
add_filter( 'wpcf7_sendinblue_email_parameters', static function ( $email ) {
	$route = bv_brevo_route();
	if ( ! $route || empty( $route['template'] ) || ! is_array( $email ) || empty( $email['to'] ) ) {
		return $email;
	}

	$params = (array) ( $email['params'] ?? [] );
	$email['templateId'] = (int) $route['template'];
	$email['params']     = (object) array_intersect_key( $params, array_flip( [ 'EMAIL', 'FIRSTNAME', 'LASTNAME' ] ) );
	$email['tags']       = [ 'Contact Form 7', 'bv-' . $route['lang'] ];

	if ( class_exists( 'WPCF7_Sendinblue' ) ) {
		$service = WPCF7_Sendinblue::get_instance();
		if ( $service && $service->is_active() ) {
			$sent = $service->send_email( $email );
			update_option( 'bv_brevo_last_send', [
				'time'     => current_time( 'mysql' ),
				'form'     => $route['form'],
				'lang'     => $route['lang'],
				'template' => $email['templateId'],
				'ok'       => (bool) $sent,
			], false );
			if ( $sent ) {
				return []; // Contact Form 7 skips its own send when this is empty.
			}
		}
	}

	return $email; // Fallback: let Contact Form 7 try with the mapped template.
}, 20 );

/* Consent box on the Growth Guide form, unticked by default. */
add_filter( 'wpcf7_form_elements', static function ( $html ) {
	if ( ! class_exists( 'WPCF7_ContactForm' ) ) return $html;
	$form = WPCF7_ContactForm::get_current();
	if ( ! $form ) return $html;
	$map = bv_brevo_map();
	if ( empty( $map[ (int) $form->id() ]['en']['tips'] ) ) return $html;

	$nl    = function_exists( 'bv_lang' ) && 'nl' === bv_lang();
	$label = $nl
		? 'Stuur me de komende week ook 2 mails met tips en aanbod van Booming Venture. Afmelden kan altijd.'
		: 'Also send me 2 emails with tips and offers from Booming Venture over the next week. Unsubscribe anytime.';
	$box = sprintf(
		'<p class="bv-consent"><label><input type="checkbox" name="%1$s" value="1"> <span>%2$s</span></label></p>',
		esc_attr( BV_BREVO_TIPS_FIELD ),
		esc_html( $label )
	);

	// Before the submit button, with or without a wrapping <p> (autop is off).
	$out = preg_replace( '/((?:<p>\s*)?<input[^>]*type="submit")/', $box . '$1', $html, 1 );
	return ( is_string( $out ) && $out !== $html ) ? $out : $html . $box;
}, 25 );
