<?php
/**
 * Front-end speed, from the November 2026 PageSpeed audit.
 *
 *  1. Minified WordPress core assets even when SCRIPT_DEBUG is on.
 *     The live site loaded jquery.js (279 KiB) instead of jquery.min.js.
 *  2. Inline more small block stylesheets, fewer render-blocking files.
 *  3. Browser cache for static files via a marked block in .htaccess
 *     (mod_expires, supported on STRATO). Written once on upgrade and
 *     removed again if the site does not answer cleanly afterwards.
 *
 * @package BoomingVenture
 */

defined( 'ABSPATH' ) || exit;

/* ------------------------------------------------------------------
 * 1. Core .min swap. Only on the front end, only for files under
 *    wp-includes, only when the .min file exists on disk.
 * ------------------------------------------------------------------ */
function bv_core_min_src( $src ) {
	if ( ! defined( 'SCRIPT_DEBUG' ) || ! SCRIPT_DEBUG || is_admin() ) return $src;
	if ( ! is_string( $src ) || false === strpos( $src, '/' . WPINC . '/' ) ) return $src;
	if ( ! preg_match( '#/' . preg_quote( WPINC, '#' ) . '/(.+?)(?<!\.min)\.(js|css)(\?.*)?$#', $src, $m ) ) return $src;
	$min_rel = $m[1] . '.min.' . $m[2];
	if ( ! file_exists( ABSPATH . WPINC . '/' . $min_rel ) ) return $src;
	return str_replace( '/' . WPINC . '/' . $m[1] . '.' . $m[2], '/' . WPINC . '/' . $min_rel, $src );
}
add_filter( 'script_loader_src', 'bv_core_min_src', 20 );
add_filter( 'style_loader_src', 'bv_core_min_src', 20 );
add_filter( 'script_module_loader_src', 'bv_core_min_src', 20 );

/* ------------------------------------------------------------------
 * 2. Inline block styles up to 50 KB in total (core default 20 KB).
 * ------------------------------------------------------------------ */
add_filter( 'styles_inline_size_limit', static fn() => 50000 );

/* ------------------------------------------------------------------
 * 3. .htaccess browser cache.
 * ------------------------------------------------------------------ */
function bv_htaccess_cache_rules(): array {
	return [
		'<IfModule mod_expires.c>',
		'ExpiresActive On',
		'ExpiresByType text/css "access plus 1 years"',
		'ExpiresByType application/javascript "access plus 1 years"',
		'ExpiresByType text/javascript "access plus 1 years"',
		'ExpiresByType application/x-javascript "access plus 1 years"',
		'ExpiresByType font/woff2 "access plus 1 years"',
		'ExpiresByType application/font-woff2 "access plus 1 years"',
		'ExpiresByType image/svg+xml "access plus 6 months"',
		'ExpiresByType image/webp "access plus 6 months"',
		'ExpiresByType image/avif "access plus 6 months"',
		'ExpiresByType image/jpeg "access plus 6 months"',
		'ExpiresByType image/png "access plus 6 months"',
		'ExpiresByType image/gif "access plus 6 months"',
		'ExpiresByType image/x-icon "access plus 6 months"',
		'</IfModule>',
	];
}

/**
 * Write the cache block, then check the site still answers. Any doubt
 * (error, timeout, 5xx) removes the block again. Returns the outcome.
 */
function bv_apply_htaccess_cache(): string {
	if ( ! function_exists( 'insert_with_markers' ) ) require_once ABSPATH . 'wp-admin/includes/misc.php';
	if ( ! function_exists( 'get_home_path' ) ) require_once ABSPATH . 'wp-admin/includes/file.php';
	global $is_apache;
	if ( empty( $is_apache ) ) return 'skipped: not apache';
	$file = get_home_path() . '.htaccess';
	if ( ! file_exists( $file ) || ! wp_is_writable( $file ) ) return 'skipped: .htaccess not writable';

	if ( ! insert_with_markers( $file, 'BoomingVenture cache', bv_htaccess_cache_rules() ) ) return 'skipped: write failed';

	$probe = BV_THEME_URI . '/assets/fonts/OFL.txt?bvprobe=' . time();
	$res   = wp_remote_get( $probe, [ 'timeout' => 10, 'sslverify' => false, 'redirection' => 2 ] );
	$code  = is_wp_error( $res ) ? 0 : (int) wp_remote_retrieve_response_code( $res );
	$home  = wp_remote_get( home_url( '/?bvprobe=' . time() ), [ 'timeout' => 15, 'sslverify' => false, 'redirection' => 2 ] );
	$hcode = is_wp_error( $home ) ? 0 : (int) wp_remote_retrieve_response_code( $home );

	if ( 200 !== $code || $hcode >= 500 || 0 === $hcode ) {
		insert_with_markers( $file, 'BoomingVenture cache', [] );
		return "reverted: probe {$code}, home {$hcode}";
	}
	return 'applied';
}

/* ------------------------------------------------------------------
 * 3b. Gzip compression via mod_deflate (1.31.0). The Ahrefs audit of
 *     8 December 2026 found no compression on any page (143 KB HTML per
 *     page). STRATO and IONOS support DEFLATE in .htaccess. Both modules
 *     are checked with IfModule, so a server without them ignores the
 *     block. Written once from WP-Cron (never during a visit), then the
 *     site is checked and the block removed again on any doubt.
 * ------------------------------------------------------------------ */
const BV_HTACCESS_DEFLATE_VERSION = '1';

function bv_htaccess_deflate_rules(): array {
	return [
		'<IfModule mod_deflate.c>',
		'<IfModule mod_filter.c>',
		'AddOutputFilterByType DEFLATE text/html text/plain text/xml text/css text/javascript',
		'AddOutputFilterByType DEFLATE application/javascript application/x-javascript application/json application/ld+json',
		'AddOutputFilterByType DEFLATE application/xml application/xhtml+xml application/rss+xml application/atom+xml',
		'AddOutputFilterByType DEFLATE image/svg+xml image/x-icon font/ttf font/otf',
		'</IfModule>',
		'</IfModule>',
	];
}

function bv_apply_htaccess_deflate(): string {
	if ( ! function_exists( 'insert_with_markers' ) ) require_once ABSPATH . 'wp-admin/includes/misc.php';
	if ( ! function_exists( 'get_home_path' ) ) require_once ABSPATH . 'wp-admin/includes/file.php';
	global $is_apache;
	if ( empty( $is_apache ) ) return 'skipped: not apache';
	$file = get_home_path() . '.htaccess';
	if ( ! file_exists( $file ) || ! wp_is_writable( $file ) ) return 'skipped: .htaccess not writable';

	if ( ! insert_with_markers( $file, 'BoomingVenture compression', bv_htaccess_deflate_rules() ) ) return 'skipped: write failed';

	$probe = BV_THEME_URI . '/assets/fonts/OFL.txt?bvprobe=' . time();
	$res   = wp_remote_get( $probe, [ 'timeout' => 10, 'sslverify' => false, 'redirection' => 2 ] );
	$code  = is_wp_error( $res ) ? 0 : (int) wp_remote_retrieve_response_code( $res );
	$home  = wp_remote_get( home_url( '/?bvprobe=' . time() ), [ 'timeout' => 15, 'sslverify' => false, 'redirection' => 2, 'headers' => [ 'Accept-Encoding' => 'gzip' ] ] );
	$hcode = is_wp_error( $home ) ? 0 : (int) wp_remote_retrieve_response_code( $home );
	$body  = is_wp_error( $home ) ? '' : (string) wp_remote_retrieve_body( $home );

	/* WordPress decodes gzip itself, so a readable page means it works. */
	if ( 200 !== $code || 200 !== $hcode || false === stripos( $body, '</html>' ) ) {
		insert_with_markers( $file, 'BoomingVenture compression', [] );
		return "reverted: probe {$code}, home {$hcode}";
	}
	$enc = is_wp_error( $home ) ? '' : (string) wp_remote_retrieve_header( $home, 'content-encoding' );
	return 'applied' . ( $enc ? ", encoding {$enc}" : ', no encoding seen' );
}

add_action( 'bv_apply_htaccess_deflate', static function () {
	$status   = bv_apply_htaccess_deflate();
	$attempts = (int) get_option( 'bv_htaccess_deflate_attempts', 0 ) + 1;
	update_option( 'bv_htaccess_deflate_status', $status . ' @ ' . gmdate( 'c' ), false );
	update_option( 'bv_htaccess_deflate_attempts', $attempts, false );
	/* A revert can be a busy moment on the host: try three times in all. */
	if ( 0 !== strpos( $status, 'reverted' ) || $attempts >= 3 ) {
		update_option( 'bv_htaccess_deflate_version', BV_HTACCESS_DEFLATE_VERSION, false );
	}
} );

add_action( 'init', static function () {
	if ( get_option( 'bv_htaccess_deflate_version' ) === BV_HTACCESS_DEFLATE_VERSION ) return;
	if ( ! wp_next_scheduled( 'bv_apply_htaccess_deflate' ) ) {
		wp_schedule_single_event( time() + 60, 'bv_apply_htaccess_deflate' );
	}
} );

/* ------------------------------------------------------------------
 * 4. The homepage has no images above the fold (the hero is text), so
 *    every image there may load lazily. Elsewhere keep the core default.
 * ------------------------------------------------------------------ */
add_filter( 'wp_omit_loading_attr_threshold', static function ( $threshold ) {
	return is_front_page() ? 0 : $threshold;
} );

/* ------------------------------------------------------------------
 * 5. Brevo plugin front-end files only where a Brevo form is used
 *    (1.31.1). The site sends its forms through Contact Form 7, so
 *    mailin-front.js, its CSS and jQuery (which only that script
 *    needs) blocked the first paint on every page for nothing
 *    (PageSpeed, 8 December 2026).
 * ------------------------------------------------------------------ */
function bv_drop_unused_brevo_assets(): void {
	if ( is_admin() || ! apply_filters( 'bv_drop_unused_brevo_assets', true ) ) return;
	$post = is_singular() ? get_post() : null;
	if ( $post && preg_match( '/sibwp_form|sib_signup_form|wp:mailin/', (string) $post->post_content ) ) return;
	/* Brevo enqueues late, so this runs again right before printing. */
	wp_dequeue_script( 'sib-front-js' );
	wp_dequeue_style( 'sib-front-css' );
}
add_action( 'wp_enqueue_scripts', 'bv_drop_unused_brevo_assets', PHP_INT_MAX );
add_action( 'wp_print_scripts', 'bv_drop_unused_brevo_assets', 1 );
add_action( 'wp_print_styles', 'bv_drop_unused_brevo_assets', 1 );

/* ------------------------------------------------------------------
 * 6. Cloudflare Turnstile on the first touch of a form (1.31.1).
 *    The homepage has four forms; each widget pulled in about 1.7 MB,
 *    7 MB in total before anyone typed a letter. Now the API loads when
 *    a visitor focuses, taps or types in a form, and only that form's
 *    widget renders; other forms follow when they are used. A submit
 *    before the token is ready waits for it (at most 4 seconds) and
 *    then goes through, so no lead is lost. The server-side check of
 *    the plugin is unchanged.
 * ------------------------------------------------------------------ */
add_filter( 'script_loader_tag', static function ( $tag, $handle ) {
	if ( 'cfturnstile' !== $handle || is_admin() || ! apply_filters( 'bv_lazy_turnstile', true ) ) return $tag;
	$tag = preg_replace_callback(
		'#<script\b([^>]*?)\ssrc=(["\'])(https://challenges\.cloudflare\.com/turnstile/[^"\']+)\2([^>]*)>\s*</script>#i',
		static function ( $m ) {
			$attrs = preg_replace( '#\s(?:defer|async|type=(["\'])[^"\']*\1|data-wp-strategy=(["\'])[^"\']*\2)#i', '', $m[1] . $m[4] );
			$GLOBALS['bv_turnstile_lazy'] = true;
			return '<script type="text/plain" data-bv-turnstile-src="' . esc_attr( html_entity_decode( $m[3] ) ) . '"' . $attrs . '></script>';
		},
		$tag,
		1
	);
	return $tag;
}, 20, 2 );

function bv_turnstile_lazy_js(): string {
	return <<<'JS'
(function(w,d){var started=false,held=[];
function api(){var t=d.querySelector('script[data-bv-turnstile-src]');if(!t||started)return;started=true;var s=d.createElement('script');s.src=t.getAttribute('data-bv-turnstile-src');s.async=true;s.setAttribute('data-cfasync','false');d.head.appendChild(s);}
function inForm(f,id){var e=d.getElementById('cf-turnstile'+id);return !!(e&&f.contains(e));}
function wake(f){var q=w.cfturnstileQueue=w.cfturnstileQueue||[],i,add=false;
if(!started){for(i=q.length-1;i>=0;i--){if(!inForm(f,q[i])){held.push(q[i]);q.splice(i,1);}}api();return;}
for(i=held.length-1;i>=0;i--){if(inForm(f,held[i])){q.push(held[i]);held.splice(i,1);add=true;}}
if(add&&w.cfturnstileRender)w.cfturnstileRender();}
function formOf(e){var f=e.target&&e.target.closest?e.target.closest('form'):null;return f&&f.querySelector('.cf-turnstile')?f:null;}
function hit(e){var f=formOf(e);if(f)wake(f);}
['focusin','pointerdown','touchstart','keydown'].forEach(function(t){d.addEventListener(t,hit,{capture:true,passive:true});});
d.addEventListener('submit',function(e){var f=formOf(e);if(!f)return;
if(f.getAttribute('data-bv-pass')){f.removeAttribute('data-bv-pass');return;}
var box=f.querySelector('.cf-turnstile'),inp=box.querySelector('input[name="cf-turnstile-response"]');if(inp&&inp.value)return;
e.preventDefault();e.stopImmediatePropagation();if(f.getAttribute('data-bv-waiting'))return;
f.setAttribute('data-bv-waiting','1');wake(f);
var n=0,timer=setInterval(function(){var i2=box.querySelector('input[name="cf-turnstile-response"]');var ok=!!(i2&&i2.value);
if(ok||++n>16){clearInterval(timer);f.removeAttribute('data-bv-waiting');if(!ok)f.setAttribute('data-bv-pass','1');if(f.requestSubmit)f.requestSubmit();else f.submit();}},250);},true);
})(window,document);
JS;
}

add_action( 'wp_footer', static function () {
	if ( empty( $GLOBALS['bv_turnstile_lazy'] ) ) return;
	echo "<script id=\"bv-turnstile-lazy\">" . bv_turnstile_lazy_js() . "</script>\n"; // phpcs:ignore WordPress.Security.EscapeOutput -- static script
}, 100 );

/* Keep the widget's place free, so the form does not jump when it renders. */
add_action( 'wp_head', static function () {
	if ( ! function_exists( 'cfturnstile_field_show' ) ) return;
	echo "<style id=\"bv-turnstile-space\">.cf-turnstile[data-size=\"normal\"]:empty{min-height:65px}</style>\n";
}, 8 );

/* ------------------------------------------------------------------
 * 7. The mailto fallback under the growth guide form (1.31.1). It only
 *    serves when Contact Form 7 is missing and was hidden with CSS, but
 *    PageSpeed still counted it as an insecure form (mixed content).
 *    Left out of the page whenever Contact Form 7 is active.
 * ------------------------------------------------------------------ */
add_filter( 'render_block', static function ( $html, $block ) {
	if ( 'core/html' !== ( $block['blockName'] ?? '' ) || false === strpos( (string) $html, 'bv-form-fallback--inline' ) ) return $html;
	return shortcode_exists( 'contact-form-7' ) ? '' : $html;
}, 10, 2 );
