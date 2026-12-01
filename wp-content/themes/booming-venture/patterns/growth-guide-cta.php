<?php
/**
 * Title: Growth Guide, lead magnet band (with 2x2 features grid)
 * Slug: booming-venture/growth-guide-cta
 * Categories: booming-venture/home, booming-venture/cta
 * Keywords: lead magnet, ebook, download
 * Viewport Width: 1400
 */
$theme = esc_url( BV_THEME_URI );
$img   = bv_image( 'growth-guide' );
?>
<!-- wp:group {"tagName":"section","gradient":"brand","textColor":"base","style":{"spacing":{"padding":{"top":"var:preset|spacing|60","bottom":"var:preset|spacing|60"}}},"layout":{"type":"constrained"}} -->
<section class="wp-block-group has-base-color has-brand-gradient-background has-text-color has-background" style="padding-top:var(--wp--preset--spacing--60);padding-bottom:var(--wp--preset--spacing--60)">

	<!-- wp:columns {"align":"wide","verticalAlignment":"center"} -->
	<div class="wp-block-columns alignwide are-vertically-aligned-center">

		<!-- wp:column {"verticalAlignment":"center","width":"42%"} -->
		<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:42%">
			<!-- wp:image {"sizeSlug":"large","style":{"border":{"radius":"1rem"}}} -->
			<figure class="wp-block-image size-large" style="border-radius:1rem"><img src="<?php echo $img; ?>" alt="Booming Venture Growth Strategy Guide booklets on a desk with notes" loading="lazy" decoding="async" width="800" height="600"/></figure>
			<!-- /wp:image -->
		</div>
		<!-- /wp:column -->

		<!-- wp:column {"verticalAlignment":"center"} -->
		<div class="wp-block-column is-vertically-aligned-center">

			<!-- wp:heading {"level":2,"fontSize":"4xl","textColor":"base"} -->
			<h2 class="wp-block-heading has-base-color has-text-color has-4-xl-font-size">Get Your Free Growth Strategy Guide</h2>
			<!-- /wp:heading -->
			<!-- wp:paragraph {"fontSize":"lg"} -->
			<p class="has-lg-font-size">The UNIFY growth playbook for B2B companies in one PDF: the frameworks, checklists and templates we use in client work, now with GEO for AI search.</p>
			<!-- /wp:paragraph -->

			<!-- wp:html -->
			<div class="bv-gg-features">
				<div class="bv-gg-feature">
					<span class="bv-gg-feature__icon" aria-hidden="true"><?php echo bv_icon( 'check', 16 ); ?></span>
					<div>
						<p class="bv-gg-feature__title">UNIFY Framework 2.0</p>
						<p class="bv-gg-feature__copy">Five phases for one growth engine</p>
					</div>
				</div>
				<div class="bv-gg-feature">
					<span class="bv-gg-feature__icon" aria-hidden="true"><?php echo bv_icon( 'check', 16 ); ?></span>
					<div>
						<p class="bv-gg-feature__title">ROI calculator</p>
						<p class="bv-gg-feature__copy">Work out CAC and payback in minutes</p>
					</div>
				</div>
				<div class="bv-gg-feature">
					<span class="bv-gg-feature__icon" aria-hidden="true"><?php echo bv_icon( 'check', 16 ); ?></span>
					<div>
						<p class="bv-gg-feature__title">GEO for AI search</p>
						<p class="bv-gg-feature__copy">Get named by ChatGPT, Claude and Perplexity</p>
					</div>
				</div>
				<div class="bv-gg-feature">
					<span class="bv-gg-feature__icon" aria-hidden="true"><?php echo bv_icon( 'check', 16 ); ?></span>
					<div>
						<p class="bv-gg-feature__title">25-point check</p>
						<p class="bv-gg-feature__copy">Find what slows your growth</p>
					</div>
				</div>
			</div>
			<!-- /wp:html -->

			<!-- wp:group {"className":"bv-leadmagnet-card","style":{"border":{"radius":"1rem"},"spacing":{"padding":{"top":"var:preset|spacing|40","right":"var:preset|spacing|40","bottom":"var:preset|spacing|40","left":"var:preset|spacing|40"}}},"backgroundColor":"base"} -->
			<div class="wp-block-group bv-leadmagnet-card has-base-background-color has-background" style="border-radius:1rem;padding:var(--wp--preset--spacing--40)">
				<!-- wp:heading {"level":3,"fontSize":"xl","textColor":"contrast"} -->
				<h3 class="wp-block-heading has-contrast-color has-text-color has-xl-font-size">Get the free Growth Strategy Guide</h3>
				<!-- /wp:heading -->
				<!-- wp:paragraph {"fontSize":"sm","textColor":"muted"} -->
				<p class="has-muted-color has-text-color has-sm-font-size">Frameworks, checklists and figures from the B2B GEO Index, in one PDF.</p>
				<!-- /wp:paragraph -->
				<!-- wp:group {"className":"bv-cf7-slot","layout":{"type":"default"}} -->
				<div class="wp-block-group bv-cf7-slot"><!-- wp:shortcode -->[contact-form-7 id="e46231e" title="Growth Guide"]<!-- /wp:shortcode --></div>
				<!-- /wp:group -->
				<!-- wp:html -->
				<form class="bv-form-fallback bv-form-fallback--inline" method="get" action="mailto:info@boomingventure.com?subject=Send%20me%20the%20free%20Growth%20Strategy%20Guide">
					<label class="bv-form-fallback__label" for="bv-ff-gg">Email address</label>
					<div class="bv-form-fallback__row">
						<input type="email" id="bv-ff-gg" name="email" required placeholder="you@company.com" autocomplete="email" inputmode="email">
						<button type="submit" class="bv-form-fallback__btn">Send me the guide</button>
					</div>
				</form>
				<!-- /wp:html -->
				<!-- wp:paragraph {"fontSize":"xs","textColor":"muted"} -->
				<p class="has-muted-color has-text-color has-xs-font-size">✓ No spam, unsubscribe anytime.</p>
				<!-- /wp:paragraph -->
			</div>
			<!-- /wp:group -->

		</div>
		<!-- /wp:column -->

	</div>
	<!-- /wp:columns -->

</section>
<!-- /wp:group -->
