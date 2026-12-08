<?php
/**
 * SEO, JSON-LD schema, OpenGraph fallbacks, meta description.
 * Plays nicely with Rank Math / Yoast (they win when present).
 *
 * @package BoomingVenture
 */

defined( 'ABSPATH' ) || exit;

function bv_seo_active_plugin_handles_meta(): bool {
	return defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' );
}

/**
 * Organization and founder nodes, shared by the theme graph and the Yoast
 * graph (1.21.0). No private e-mail address or phone number in the Person node.
 */
/** Logo for schema: custom logo, else the site icon, else the brand mark the theme uses as favicon. */
function bv_schema_logo_url(): string {
	$logo_id = (int) get_theme_mod( 'custom_logo' );
	$url     = $logo_id ? (string) wp_get_attachment_image_url( $logo_id, 'full' ) : '';
	if ( ! $url && function_exists( 'get_site_icon_url' ) ) {
		$url = (string) get_site_icon_url( 512 );
	}
	return $url ?: home_url( (string) apply_filters( 'bv_site_icon_url', '/wp-content/uploads/2026/05/icon-booming-venture.png' ) );
}

function bv_schema_identity_nodes(): array {
	$site_url = home_url( '/' );
	$logo_url = bv_schema_logo_url();

	$graph = [];

	$graph[] = [
		'@type'         => 'Organization',
		'@id'           => $site_url . '#organization',
		'name'          => 'Booming Venture',
		'legalName'     => 'Booming Venture',
		'url'           => $site_url,
		'logo'          => $logo_url,
		'description'   => 'AI-powered marketing strategies and business consulting from Rotterdam. We help premium brands grow with performance marketing that delivers results.',
		'email'         => 'info@boomingventure.com',
		'taxID'         => 'NL005211648B76',
		'vatID'         => 'NL005211648B76',
		'identifier'    => [
			[ '@type' => 'PropertyValue', 'propertyID' => 'KvK', 'value' => '96442018' ],
			[ '@type' => 'PropertyValue', 'propertyID' => 'VAT', 'value' => 'NL005211648B76' ],
		],
		'address'       => [
			'@type'           => 'PostalAddress',
			'streetAddress'   => 'Breedveldsingel 1',
			'postalCode'      => '3055 PG',
			'addressLocality' => 'Rotterdam',
			'addressCountry'  => 'NL',
		],
		'contactPoint'  => [
			'@type'       => 'ContactPoint',
			'contactType' => 'customer support',
			'email'       => 'info@boomingventure.com',
			'areaServed'  => [ 'NL', 'BE', 'DE', 'EU' ],
			'availableLanguage' => [ 'English', 'Dutch' ],
		],
		'sameAs'        => apply_filters( 'bv_organization_sameas', [
			'https://www.linkedin.com/company/booming-venture/',
			/* Add Wikipedia, Wikidata, Crunchbase, GitHub, X/Twitter when they exist. */
		] ),
		'knowsAbout'    => [ 'AI marketing', 'Performance marketing', 'Conversion rate optimization', 'Growth strategy', 'Marketing automation', 'B2B growth marketing' ],
		'areaServed'    => [
			[ '@type' => 'Country', 'name' => 'Netherlands' ],
			[ '@type' => 'AdministrativeArea', 'name' => 'European Union' ],
		],
		'foundingDate'  => '2024',
		'foundingLocation' => [ '@type' => 'Place', 'name' => 'Rotterdam, Netherlands' ],
		'founder'       => [ '@id' => $site_url . '#person-ben-verschuur' ],
	];

	/* Person schema for the founder. LLMs and search engines use this
	 * to attribute authority, biography, and credentials to a named
	 * human, which materially lifts citation rate for shortlist queries. */
	$graph[] = [
		'@type'         => 'Person',
		'@id'           => $site_url . '#person-ben-verschuur',
		'name'          => 'Ben Verschuur',
		'givenName'     => 'Ben',
		'familyName'    => 'Verschuur',
		'jobTitle'      => 'Founder and AI Marketing Strategist',
		'description'   => 'Ben Verschuur is the founder of Booming Venture and a hands-on AI marketing strategist based in Rotterdam, the Netherlands. He helps B2B companies and premium brands turn AI into a working operating system for growth, with 15+ years of experience leading performance and growth marketing at Zeelander Yachts, DPDK Digital Agency, Knab, Aegon, and Hallmark Cards.',
		'url'           => $site_url . 'about/',
		'image'         => $site_url . 'wp-content/uploads/2026/05/Ben.png',
		'nationality'   => [ '@type' => 'Country', 'name' => 'Netherlands' ],
		'homeLocation'  => [ '@type' => 'Place', 'name' => 'Rotterdam, the Netherlands' ],
		'worksFor'      => [ '@id' => $site_url . '#organization' ],
		/* No "founderOf": schema.org has no such property on Person, and the
		 * validator flagged every page for it (Ahrefs audit, 8 December 2026).
		 * The founder link runs the valid way: Organization.founder. */
		'alumniOf'      => [
			[ '@type' => 'EducationalOrganization', 'name' => 'Erasmus University Rotterdam', 'url' => 'https://www.eur.nl/' ],
		],
		'knowsAbout'    => [
			'AI marketing', 'Enterprise AI', 'AI Governance', 'AI Agents',
			'Performance marketing', 'Growth marketing', 'Conversion rate optimization',
			'Marketing automation', 'Generative Engine Optimization', 'B2B growth marketing',
			'Premium brand strategy', 'EU AI Act compliance',
		],
		'hasOccupation' => [
			'@type'             => 'Occupation',
			'name'              => 'AI Marketing Strategist',
			'occupationLocation'=> [ '@type' => 'City', 'name' => 'Rotterdam' ],
			'skills'            => 'AI strategy, performance marketing, growth marketing, CRO, marketing automation, GEO, AI governance',
		],
		'award'         => [
			'#1 Digital Excellence Sales / Online Marketing',
			'Platinum MarCom Award , Product Launch',
			'Platinum MarCom Award , Digital Marketing',
			'AVA Digital Awards Platinum Winner 2022 , Best Performance Team Achievement',
		],
		'sameAs'        => [
			'https://www.linkedin.com/in/benverschuur',
			'https://boomingventure.com/about/',
			'https://verantwoordai.nl/',
		],
	];

	return $graph;
}

/* JSON-LD: Organization + WebSite + per-page graph.
 * Yoast and Rank Math both emit their own Organization/WebSite/Article graphs,
 * so when either is active we step back to avoid duplicate-schema warnings in
 * Google Search Console. Override with `add_filter( 'bv_emit_jsonld', '__return_true' )`. */
add_action( 'wp_head', function () {
	if ( is_admin() ) return;
	if ( apply_filters( 'bv_emit_jsonld', ! bv_seo_active_plugin_handles_meta() ) === false ) return;

	$site_url = home_url( '/' );
	$logo_url = bv_schema_logo_url();
	$graph    = bv_schema_identity_nodes();

	$graph[] = [
		'@type'           => 'WebSite',
		'@id'             => $site_url . '#website',
		'url'             => $site_url,
		'name'            => 'Booming Venture',
		'description'     => 'Performance. Personality. Powered by AI.',
		'publisher'       => [ '@id' => $site_url . '#organization' ],
		'inLanguage'      => get_bloginfo( 'language' ),
		'potentialAction' => [
			'@type'       => 'SearchAction',
			'target'      => [
				'@type'       => 'EntryPoint',
				'urlTemplate' => $site_url . '?s={search_term_string}',
			],
			'query-input' => 'required name=search_term_string',
		],
	];

	if ( is_singular( 'post' ) ) {
		global $post;

		$author_id  = (int) $post->post_author;
		$author_url = get_author_posts_url( $author_id );
		$author_name = get_the_author_meta( 'display_name', $author_id );

		$author_node = [
			'@type'    => 'Person',
			'@id'      => $author_url . '#person',
			'name'     => $author_name,
			'url'      => $author_url,
			'jobTitle' => get_the_author_meta( 'description', $author_id ) ? null : 'Marketing Consultant',
			'worksFor' => [ '@id' => $site_url . '#organization' ],
		];

		/* Person sameAs: from user_meta keys (linkedin, twitter, github, scholar). */
		$person_sameas = array_filter( [
			get_the_author_meta( 'linkedin', $author_id ) ?: get_the_author_meta( 'user_url', $author_id ),
			get_the_author_meta( 'twitter', $author_id ),
			get_the_author_meta( 'github', $author_id ),
			get_the_author_meta( 'scholar', $author_id ),
		] );
		if ( $person_sameas ) $author_node['sameAs'] = array_values( $person_sameas );
		$author_node = array_filter( $author_node );

		$graph[] = $author_node;

		$body_words = str_word_count( wp_strip_all_tags( $post->post_content ) );

		$graph[] = [
			'@type'            => 'BlogPosting',
			'@id'              => get_permalink() . '#article',
			'mainEntityOfPage' => get_permalink(),
			'headline'         => get_the_title(),
			'description'      => get_the_excerpt(),
			'datePublished'    => get_the_date( 'c' ),
			'dateModified'     => get_the_modified_date( 'c' ),
			'image'            => get_the_post_thumbnail_url( $post, 'full' ) ?: $logo_url,
			'author'           => [ '@id' => $author_url . '#person' ],
			'publisher'        => [ '@id' => $site_url . '#organization' ],
			'inLanguage'       => get_bloginfo( 'language' ),
			'articleSection'   => wp_get_post_categories( $post->ID, [ 'fields' => 'names' ] ),
			'keywords'         => wp_get_post_tags( $post->ID, [ 'fields' => 'names' ] ),
			'wordCount'        => $body_words,
		];

		/* Breadcrumb */
		$home   = [ 'name' => 'Home', 'url' => $site_url ];
		$blog   = [ 'name' => 'Blog', 'url' => $site_url . 'blog/' ];
		$crumbs = [ $home, $blog, [ 'name' => get_the_title(), 'url' => get_permalink() ] ];
		$items  = [];
		foreach ( $crumbs as $i => $c ) {
			$items[] = [
				'@type'    => 'ListItem',
				'position' => $i + 1,
				'name'     => $c['name'],
				'item'     => $c['url'],
			];
		}
		$graph[] = [ '@type' => 'BreadcrumbList', 'itemListElement' => $items ];

		/* FAQPage schema, parse the post body's "Frequently asked questions"
		 * section, extracting H3 + paragraph pairs. */
		$faq_items = bv_extract_faq_from_content( $post->post_content );
		if ( count( $faq_items ) >= 2 ) {
			$graph[] = [
				'@type'      => 'FAQPage',
				'@id'        => get_permalink() . '#faq',
				'mainEntity' => array_map( function ( $qa ) {
					return [
						'@type'          => 'Question',
						'name'           => $qa[0],
						'acceptedAnswer' => [ '@type' => 'Answer', 'text' => $qa[1] ],
					];
				}, $faq_items ),
			];
		}

		/* HowTo schema, if the post is "How to X" or contains an Ordered list
		 * starting with "Step 1" style numbered headings. */
		$howto = bv_extract_howto_from_content( $post->post_content, get_the_title() );
		if ( $howto && count( $howto['step'] ) >= 3 ) {
			$graph[] = $howto;
		}
	}

	if ( is_singular( 'service' ) ) {
		$graph[] = [
			'@type'       => 'Service',
			'@id'         => get_permalink() . '#service',
			'name'        => get_the_title(),
			'description' => get_the_excerpt(),
			'provider'    => [ '@id' => $site_url . '#organization' ],
			'areaServed'  => 'Netherlands',
		];
	}

	/* SoftwareApplication schema for the on-site calculator pages. */
	if ( is_page( [ 'funnel-calculator', 'roi-forecaster' ] ) ) {
		$is_funnel = is_page( 'funnel-calculator' );
		$graph[] = [
			'@type'            => 'SoftwareApplication',
			'@id'              => get_permalink() . '#app',
			'name'             => $is_funnel ? 'Funnel Leak Calculator' : 'ROI Forecaster',
			'description'      => $is_funnel
				? 'Interactive calculator that identifies where revenue is leaking in your sales funnel by comparing each stage against B2B benchmarks.'
				: 'Interactive 12-month ROI forecaster that models cumulative revenue from a marketing programme based on traffic, conversion rate, AOV, and LTV inputs.',
			'applicationCategory' => 'BusinessApplication',
			'operatingSystem'  => 'Web',
			'url'              => get_permalink(),
			'offers'           => [ '@type' => 'Offer', 'price' => '0', 'priceCurrency' => 'EUR' ],
			'publisher'        => [ '@id' => $site_url . '#organization' ],
			'inLanguage'       => get_bloginfo( 'language' ),
			'isAccessibleForFree' => true,
		];
	}

	$graph = array_merge( $graph, bv_gi_schema_nodes() );

	$payload = [ '@context' => 'https://schema.org', '@graph' => $graph ];
	echo "\n<script type=\"application/ld+json\">" . wp_json_encode( $payload, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";
}, 5 );

/* OpenGraph / Twitter card fallbacks, skip if SEO plugin present. */
add_action( 'wp_head', function () {
	if ( bv_seo_active_plugin_handles_meta() ) return;
	if ( is_admin() ) return;

	$title = wp_get_document_title();
	$desc  = bv_meta_description();
	$url   = is_singular() ? get_permalink() : home_url( add_query_arg( null, null ) );
	$img   = is_singular() && has_post_thumbnail() ? get_the_post_thumbnail_url( get_the_ID(), 'bv-hero' ) : ( function_exists( 'bv_image' ) ? bv_image( 'service-1' ) : 'https://boomingventure.com/wp-content/uploads/2026/05/4e357139-5a7e-4336-8796-94013f33dc3d.png' );

	printf( "<meta name=\"description\" content=\"%s\">\n", esc_attr( wp_strip_all_tags( $desc ) ) );
	printf( "<meta property=\"og:type\" content=\"%s\">\n", is_singular( 'post' ) ? 'article' : 'website' );
	printf( "<meta property=\"og:title\" content=\"%s\">\n", esc_attr( $title ) );
	printf( "<meta property=\"og:description\" content=\"%s\">\n", esc_attr( wp_strip_all_tags( $desc ) ) );
	printf( "<meta property=\"og:url\" content=\"%s\">\n", esc_url( $url ) );
	printf( "<meta property=\"og:image\" content=\"%s\">\n", esc_url( $img ) );
	printf( "<meta property=\"og:site_name\" content=\"%s\">\n", esc_attr( get_bloginfo( 'name' ) ) );
	printf( "<meta name=\"twitter:card\" content=\"summary_large_image\">\n" );
	printf( "<meta name=\"twitter:title\" content=\"%s\">\n", esc_attr( $title ) );
	printf( "<meta name=\"twitter:description\" content=\"%s\">\n", esc_attr( wp_strip_all_tags( $desc ) ) );
	printf( "<meta name=\"twitter:image\" content=\"%s\">\n", esc_url( $img ) );
}, 6 );

/* FAQPage next to Yoast (1.11.0). Yoast builds the graph and the theme's
 * own graph stands down, so the FAQ piece is added to Yoast's graph from
 * the same "Frequently asked questions" / "Veelgestelde vragen" section. */
add_filter( 'wpseo_schema_graph', function ( $graph ) {
	if ( ! is_singular( [ 'post', 'page' ] ) || ! is_array( $graph ) ) return $graph;
	$post  = get_post();
	$items = $post ? bv_extract_faq_from_content( (string) $post->post_content ) : [];
	if ( count( $items ) < 2 ) return $graph;
	$url     = get_permalink( $post );
	$graph[] = [
		'@type'      => 'FAQPage',
		'@id'        => $url . '#faq',
		'isPartOf'   => [ '@id' => $url ],
		'inLanguage' => get_bloginfo( 'language' ),
		'mainEntity' => array_map( static function ( $qa ) {
			return [
				'@type'          => 'Question',
				'name'           => $qa[0],
				'acceptedAnswer' => [ '@type' => 'Answer', 'text' => $qa[1] ],
			];
		}, $items ),
	];
	return $graph;
} );

/*
 * Organization and founder in Yoast's graph (1.21.0). Without a site
 * representation set in Yoast, its graph had no Organization and no sameAs,
 * so search engines, AI systems and the GEO Index check saw no company.
 * An Organization that Yoast does output keeps its fields and gets ours
 * added where it has none (sameAs, KvK, address).
 */
add_filter( 'wpseo_schema_graph', static function ( $graph ) {
	if ( ! is_array( $graph ) ) return $graph;
	foreach ( bv_schema_identity_nodes() as $node ) {
		$found = false;
		foreach ( $graph as $i => $n ) {
			if ( is_array( $n ) && ( $n['@id'] ?? '' ) === $node['@id'] ) {
				$graph[ $i ] = $n + $node;
				$found       = true;
			}
		}
		if ( ! $found ) {
			$graph[] = $node;
		}
	}
	foreach ( $graph as $i => $n ) {
		if ( is_array( $n ) && 'WebSite' === ( $n['@type'] ?? '' ) && empty( $n['publisher'] ) ) {
			$graph[ $i ]['publisher'] = [ '@id' => home_url( '/' ) . '#organization' ];
		}
	}
	return $graph;
}, 5 );

/*
 * B2B GEO Index pages (1.16.0): Dataset (Google Dataset Search, with the CSV
 * downloads as distribution) and the top 10 of each list as ItemList, built
 * from the live measurements. Added to Yoast's graph, or to the theme graph
 * when no SEO plugin runs.
 */
function bv_gi_schema_nodes(): array {
	if ( ! is_singular( 'page' ) || ! function_exists( 'bv_gi_ranked' ) ) return [];
	$post = get_post();
	if ( ! $post || ! has_block( 'booming-venture/geo-index', $post ) || false !== strpos( (string) $post->post_content, '"mode":"check"' ) ) return [];
	$nl   = function_exists( 'bv_post_lang' ) && 'nl' === bv_post_lang( $post->ID );
	$t    = static fn( $a, $b ) => $nl ? $a : $b;
	$url  = get_permalink( $post );
	$org  = [ '@type' => 'Organization', '@id' => home_url( '/' ) . '#organization', 'name' => 'Booming Venture', 'url' => home_url( '/' ) ];
	$meta = (array) get_option( 'bv_gi_meta', [] );
	$ai   = (array) get_option( 'bv_gi_ai_results', [] );
	$done = max( (int) ( $meta['completed'] ?? 0 ), (int) ( $ai['completed'] ?? 0 ) );
	$data = [];
	foreach ( [ 'nl', 'intl' ] as $list ) {
		$data[] = [
			'@type'          => 'DataDownload',
			'name'           => 'nl' === $list ? $t( 'Top 200 Nederland (CSV)', 'Top 200 Netherlands (CSV)' ) : $t( 'Top 200 internationaal (CSV)', 'Top 200 international (CSV)' ),
			'encodingFormat' => 'text/csv',
			'contentUrl'     => add_query_arg( [ 'list' => $list, 'format' => 'csv' ], rest_url( 'bv/v1/geo-index' ) ),
		];
	}
	$dataset = [
		'@type'                => 'Dataset',
		'@id'                  => $url . '#dataset',
		'name'                 => $t( 'B2B GEO Index: AI-zichtbaarheid van 400 B2B-bedrijven', 'B2B GEO Index: AI visibility of 400 B2B companies' ),
		'description'          => $t(
			'Maandelijkse meting van 200 Nederlandse en 200 internationale B2B-bedrijven in dezelfde 20 sectoren (SBI 2025 en NACE Rev. 2.1): hoe vaak AI-assistenten ze noemen, met foutmarge, share of voice, toon en bronnen per sector, en hoe klaar hun websites zijn voor AI-zoekmachines, met zeven websitechecks en een score van 0 tot 100.',
			'Monthly measurement of 200 Dutch and 200 international B2B companies in the same 20 sectors (SBI 2025 and NACE Rev. 2.1): how often AI assistants name them, with margins of error, share of voice, tone and sources per sector, and how ready their websites are for AI search, with seven website checks and a score from 0 to 100.'
		),
		'url'                  => $url,
		'creator'              => $org,
		'publisher'            => $org,
		'isAccessibleForFree'  => true,
		'inLanguage'           => $nl ? 'nl-NL' : 'en',
		'keywords'             => [ 'GEO', 'generative engine optimization', 'AI search', 'B2B', 'ChatGPT', 'Claude', 'Gemini', 'Perplexity' ],
		'measurementTechnique' => $t(
			'Elke eerste werkdag van de maand: per categorie vijf koopvragen aan AI-assistenten via hun API, met de eigen zoekfunctie van elke assistent, een tweede ronde waar de uitkomst onzeker is en een foutmarge van 95% (Wilson), plus robots.txt, HTML zonder JavaScript, structured data, Wikidata, Wikipedia, sitemap-actualiteit, taalversies en llms.txt van elke website.',
			'On the first working day of every month: five buyer questions per category to AI assistants through their APIs, each using its own web search, a second round where the result is uncertain and a 95% margin of error (Wilson), plus robots.txt, HTML without JavaScript, structured data, Wikidata, Wikipedia, sitemap freshness, language versions and llms.txt of each website.'
		),
		'variableMeasured'     => [ 'GEO score', 'Margin of error', 'AI score', 'Visibility', 'Share of voice', 'First mention', 'Sentiment', 'Cited sources', 'Website score', 'AI crawler access', 'Text without JavaScript', 'Organization schema', 'Wikipedia article', 'Sitemap freshness', 'Language versions' ],
		'distribution'         => $data,
	];
	if ( $done ) {
		$dataset['dateModified'] = gmdate( 'c', $done );
	}
	if ( ! empty( $meta['first'] ) ) {
		$dataset['temporalCoverage'] = gmdate( 'Y-m-d', (int) $meta['first'] ) . '/..';
	}
	$nodes = [ $dataset ];
	foreach ( [ 'nl', 'intl' ] as $list ) {
		$rows = array_slice( bv_gi_ranked( $list ), 0, 10 );
		if ( ! $rows ) continue;
		$items = [];
		foreach ( $rows as $i => $r ) {
			$items[] = [ '@type' => 'ListItem', 'position' => $i + 1, 'item' => [ '@type' => 'Organization', 'name' => $r['name'], 'url' => 'https://' . $r['domain'] . '/' ] ];
		}
		$nodes[] = [
			'@type'           => 'ItemList',
			'@id'             => $url . '#top10-' . $list,
			'name'            => 'nl' === $list ? $t( 'B2B GEO Index: top 10 Nederland', 'B2B GEO Index: top 10 Netherlands' ) : $t( 'B2B GEO Index: top 10 internationaal', 'B2B GEO Index: top 10 international' ),
			'itemListOrder'   => 'https://schema.org/ItemListOrderDescending',
			'numberOfItems'   => count( $items ),
			'itemListElement' => $items,
		];
	}
	return $nodes;
}

add_filter( 'wpseo_schema_graph', static function ( $graph ) {
	return is_array( $graph ) ? array_merge( $graph, bv_gi_schema_nodes() ) : $graph;
} );

/* ==================================================================
 * Ahrefs Site Audit fixes (1.31.0, audit of 8 December 2026).
 * ================================================================== */

/**
 * Pages that read as articles: the B2B GEO Index with its sector and
 * method pages, UNIFY, cases, GEO pricing and the statistics page, in
 * both languages. Ahrefs classed 33 of them as "Article" without an
 * Article node.
 */
function bv_is_article_page( $post = null ): bool {
	$post = get_post( $post );
	if ( ! $post || 'page' !== $post->post_type ) return false;
	$content = (string) $post->post_content;
	if ( has_block( 'booming-venture/geo-sector', $post ) ) return true;
	if ( has_block( 'booming-venture/geo-index', $post ) && false === strpos( $content, '"mode":"check"' ) ) return true;
	$uri   = trim( (string) get_page_uri( $post ), '/' );
	$paths = apply_filters( 'bv_article_page_paths', [
		'b2b-geo-index', 'nl/b2b-geo-index',
		'unify-framework', 'nl/unify-framework',
		'cases', 'nl/cases',
		'geo-pricing-netherlands', 'nl/wat-kost-geo',
		'ai-search-b2b-statistics', 'nl/ai-zoeken-b2b-statistieken',
	] );
	if ( in_array( $uri, $paths, true ) ) return true;
	/* Every child of the index: sector pages, methodology and methode. */
	return (bool) preg_match( '#^(nl/)?b2b-geo-index/[^/]+$#', $uri );
}

/** Article node for an article-like page, linked to the Yoast graph by @id. */
function bv_page_article_node( WP_Post $post, array $graph ): array {
	$url  = get_permalink( $post );
	$site = home_url( '/' );
	$nl   = function_exists( 'bv_post_lang' ) && 'nl' === bv_post_lang( $post->ID );
	$desc = (string) get_post_meta( $post->ID, '_yoast_wpseo_metadesc', true );
	if ( '' === $desc && function_exists( 'bv_meta_description' ) ) $desc = bv_meta_description();
	$head = html_entity_decode( wp_strip_all_tags( get_the_title( $post ) ), ENT_QUOTES | ENT_HTML5, 'UTF-8' );
	$node = [
		'@type'            => 'Article',
		'@id'              => $url . '#article',
		'isPartOf'         => [ '@id' => $url ],
		'mainEntityOfPage' => [ '@id' => $url ],
		'headline'         => mb_substr( $head, 0, 110 ),
		'datePublished'    => get_post_time( 'c', true, $post ),
		'dateModified'     => get_post_modified_time( 'c', true, $post ),
		'author'           => [ '@id' => $site . '#person-ben-verschuur' ],
		'publisher'        => [ '@id' => $site . '#organization' ],
		'inLanguage'       => $nl ? 'nl-NL' : get_bloginfo( 'language' ),
	];
	if ( '' !== $desc ) $node['description'] = wp_strip_all_tags( $desc );
	$primary = $url . '#primaryimage';
	$has_img = (bool) array_filter( $graph, static fn( $n ) => is_array( $n ) && ( $n['@id'] ?? '' ) === $primary );
	/* A photo of 1024 px wide when the page has no featured image: Google
	 * wants a large image for an Article, the 160 px logo is too small. */
	$fallback      = function_exists( 'bv_image' ) ? bv_image( 'hero' ) : bv_schema_logo_url();
	$node['image'] = $has_img ? [ '@id' => $primary ] : ( get_the_post_thumbnail_url( $post, 'full' ) ?: $fallback );
	return $node;
}

add_filter( 'wpseo_schema_graph', static function ( $graph ) {
	if ( ! is_array( $graph ) ) return $graph;

	/* Article for article-like pages, once. */
	if ( is_singular( 'page' ) ) {
		$post = get_post();
		if ( $post && bv_is_article_page( $post ) ) {
			$id     = get_permalink( $post ) . '#article';
			$exists = (bool) array_filter( $graph, static fn( $n ) => is_array( $n ) && ( $n['@id'] ?? '' ) === $id );
			if ( ! $exists ) $graph[] = bv_page_article_node( $post, $graph );
		}
	}

	/* dateModified on every Article and WebPage. Yoast leaves it out when a
	 * post was never edited after publishing; then it equals datePublished. */
	foreach ( $graph as $i => $n ) {
		if ( ! is_array( $n ) || empty( $n['datePublished'] ) || ! empty( $n['dateModified'] ) ) continue;
		$types = (array) ( $n['@type'] ?? [] );
		if ( array_intersect( $types, [ 'Article', 'BlogPosting', 'WebPage', 'CollectionPage', 'AboutPage', 'ContactPage', 'FAQPage' ] ) ) {
			$graph[ $i ]['dateModified'] = $n['datePublished'];
		}
	}
	return $graph;
}, 20 );

/* article:modified_time for posts never edited after publishing (Yoast
 * leaves the tag out when it equals the publish time). */
add_action( 'wp_head', static function () {
	if ( ! defined( 'WPSEO_VERSION' ) || ! is_singular( 'post' ) ) return;
	$post = get_post();
	if ( ! $post || $post->post_date_gmt !== $post->post_modified_gmt ) return;
	printf( '<meta property="article:modified_time" content="%s" />' . "\n", esc_attr( get_post_modified_time( 'c', true, $post ) ) );
}, 2 );

/**
 * Titles over 70 characters (149 pages in the audit). Only titles that
 * are too long change; the rest stay as they are.
 *  1. Drop the " - Booming Venture" suffix.
 *  2. Sector pages: drop ": ranking and checks" / ": ranglijst en checks".
 *  3. Still too long: a written short title per slug.
 * The brand comes back when it still fits within 70 characters.
 */
function bv_short_titles(): array {
	return [
		'ai-crawler-checklist-b2b-website'                => 'Can ChatGPT read your website? 12-point AI crawler checklist',
		'checklist-ai-crawlers-b2b-website'               => 'Kan ChatGPT je website lezen? Checklist voor AI-crawlers',
		'gemini-ai-zoeken-b2b-citaties'                   => 'Welke bronnen Gemini citeert en wat B2B-merken moeten doen',
		'ai-visibility-check'                             => 'Free AI visibility check for your website | B2B GEO Index',
		'audit-ai-visibility-without-paying-profound'     => 'How to audit AI visibility without paying for Profound',
		'incrementality-testing-geo-holdout-playbook'     => 'Incrementality Testing on Meta and Google: Geo-Holdout Playbook',
		'what-premium-actually-means-d2c'                 => "What 'Premium' Actually Means in D2C Marketing",
		'killing-ad-fatigue-2026-refresh-cadence'         => 'Ad Fatigue: A 2026 Refresh Cadence for Meta, TikTok and YouTube',
		'ai-creative-100-variants-no-slop'                => 'AI Creative for D2C: 100 Ad Variants a Week Without AI Slop',
		'ai-replacing-marketing-hire-saas'                => 'Where AI Replaces a Marketing Hire in SaaS Teams Under 50',
		'advantage-plus-vs-performance-max-vs-pinterest'  => 'Advantage+ vs Performance Max vs Pinterest Performance+ (2026)',
		'b2b-saas-demand-gen-stack-2026'                  => 'The 2026 B2B SaaS Demand Gen Stack: What Generates Pipeline',
		'premium-pdp-audit-20-brands'                     => 'Premium D2C PDP: A Conversion Audit of 20 Brands',
		'get-cited-by-chatgpt-d2c-best-of'                => "How D2C Brands Get Mentioned by ChatGPT in 'Best Of' Answers",
		'scaling-premium-d2c-1m-to-10m'                   => 'The Real Cost of Scaling a Premium D2C Brand from 1M to 10M EUR',
		'product-led-content-saas-2026'                   => 'Product-Led Content: How SaaS Generates Demand Without Outbound',
		'ai-verordening-b2b-marketingteams'               => 'AI-verordening en B2B-marketing: wat geldt sinds 2 augustus 2026',
		'content-freshness-ai-search-b2b'                 => 'Content freshness and AI search: how often to update B2B pages',
		'ai-visibility-tools-compared-peec-otterly-profound' => 'AI visibility tools compared: Peec AI, Otterly.ai and Profound',
		'foute-ai-antwoorden-over-je-bedrijf'             => 'Als AI je bedrijf verkeerd beschrijft: correctieplan voor B2B',
		'g2-reddit-wikipedia-matter-more-than-blog'       => 'Why G2, Reddit and Wikipedia Beat Your Blog for LLM Citations',
		'pipeline-forecasting-ai-saas'                    => 'Pipeline Forecasting With AI for Sales Cycles of 90+ Days',
		'multi-touch-attribution-b2b-mostly-theatre'      => 'Multi-Touch Attribution for B2B SaaS Is Mostly Theatre',
		'schema-markup-ecommerce-2026'                    => 'Schema Markup for Premium Ecommerce in the AI Search Era',
		'geo-aeo-seo-definitions-2026'                    => 'GEO vs AEO vs SEO: A Working Definition for 2026',
		'prompt-library-performance-marketers'            => 'Prompt Libraries for Performance Marketers: 40 Tested Prompts',
		'linkedin-ai-citaties-b2b'                        => 'LinkedIn en AI-citaties: wat B2B-experts moeten posten',
		'eigen-onderzoek-leadmagneet-ai-citaties'         => 'Eigen onderzoek als leadmagneet: leads en AI-citaties tegelijk',
		'ai-agents-marketing-2026'                        => 'AI Agents in Marketing: What They Can Run Autonomously in 2026',
		'saas-pricing-page-patterns-2026'                 => 'Pricing Page Optimization for B2B SaaS: 12 Patterns That Work',
		'email-sms-premium-d2c-flows'                     => 'Email and SMS Retention Flows for Premium D2C Brands',
		'eu-ai-act-b2b-marketing-teams'                   => 'EU AI Act for B2B marketing teams: what applies since 2 August 2026',
		'ai-zichtbaarheid-tools-vergeleken'               => 'Tools voor AI-zichtbaarheid vergeleken: Peec AI, Otterly en Profound',
		'merkvermeldingen-vs-backlinks-ai-zichtbaarheid'  => 'Merkvermeldingen of backlinks: wat werkt voor AI-zichtbaarheid',
		'clv-modelling-premium-d2c-cohort'                => 'CLV Modelling for Premium D2C: A Cohort-Based Approach',
		'saas-lifecycle-email-14-sequences'               => 'Lifecycle Email Automation for SaaS Onboarding: 14 Sequences',
		'dark-social-dark-funnel-saas-2026'               => 'Dark Social and the Dark Funnel: How B2B SaaS Buyers Find You',
		'wholesale-retail-d2c-when-to-open'               => 'Wholesale and Retail for Premium D2C: When to Open Distribution',
		'mmm-d2c-under-20m-when-it-pays-off'              => 'Marketing Mix Modeling for D2C Brands Under 20M EUR',
		'verdiende-media-ai-zichtbaarheid-b2b'            => 'Verdiende media voor AI-zichtbaarheid van B2B-merken',
		'nrr-saas-marketing-influences'                   => "Net Revenue Retention: The SaaS Metric Marketing Doesn't Influence",
		'brand-building-performance-marketers-2026'       => 'Brand Building for Performance Marketers: Allocating 20% to Brand',
		'founder-thought-leadership-saas-pipeline-system' => 'Founder Thought Leadership That Generates SaaS Pipeline',
		'actuele-content-ai-zoekmachines-b2b'             => "Actuele content en AI-zoekmachines: hoe vaak pagina's bijwerken",
		'linkedin-ads-saas-2026-benchmarks'               => 'LinkedIn Ads for B2B SaaS: 2026 CPM, CTR and Conversion Benchmarks',
	];
}

function bv_shorten_title( string $title, string $slug = '' ): string {
	$max   = (int) apply_filters( 'bv_title_max_length', 70 );
	$plain = html_entity_decode( $title, ENT_QUOTES | ENT_HTML5, 'UTF-8' );
	if ( mb_strlen( $plain ) <= $max ) return $title;
	$brand = ' - Booming Venture';
	$t     = preg_replace( '/\s[-|]\sBooming Venture$/u', '', $plain );
	if ( mb_strlen( $t ) > $max ) {
		$t = preg_replace( '/: (?:ranking and checks|ranglijst en checks)( \| B2B GEO Index)$/u', '$1', $t );
	}
	$map = bv_short_titles();
	if ( mb_strlen( $t ) > $max && '' !== $slug && isset( $map[ $slug ] ) ) {
		$t = $map[ $slug ];
	}
	if ( mb_strlen( $t ) > $max ) {
		/* Last resort for titles written later: cut at a word boundary. */
		$t = rtrim( mb_substr( $t, 0, $max - 3 ) );
		$t = preg_replace( '/\s+\S*$/u', '', $t ) . '...';
	}
	if ( false === strpos( $t, '|' ) && mb_strlen( $t . $brand ) <= $max ) $t .= $brand;
	return $t;
}

add_filter( 'wpseo_title', static function ( $title ) {
	if ( ! is_string( $title ) || '' === $title ) return $title;
	$slug = is_singular() ? (string) get_post_field( 'post_name', get_queried_object_id() ) : '';
	return bv_shorten_title( $title, $slug );
}, 20 );

/* Form pages (/aanvraag/, /enquiry/): no content of their own and no
 * internal links, so out of the index and the sitemap. They keep working
 * for every link in mails and ads. */
function bv_form_page_ids(): array {
	$ids = [];
	foreach ( (array) apply_filters( 'bv_form_page_paths', [ 'aanvraag', 'enquiry' ] ) as $path ) {
		$p = get_page_by_path( $path );
		if ( $p ) $ids[] = (int) $p->ID;
	}
	return $ids;
}
add_filter( 'wpseo_robots', static function ( $robots ) {
	return ( is_page() && in_array( get_queried_object_id(), bv_form_page_ids(), true ) ) ? 'noindex, follow' : $robots;
} );
add_filter( 'wpseo_exclude_from_sitemap_by_post_ids', static function ( $ids ) {
	return array_values( array_unique( array_merge( array_map( 'intval', (array) $ids ), bv_form_page_ids() ) ) );
} );

/* Old "service" posts from the first site build: no links point to them
 * and /services/ has the current offer. 301 there, out of the sitemap. */
add_filter( 'wpseo_sitemap_exclude_post_type', static function ( $excluded, $post_type ) {
	return 'service' === $post_type ? true : $excluded;
}, 10, 2 );
add_action( 'template_redirect', static function () {
	if ( is_singular( 'service' ) ) {
		wp_safe_redirect( home_url( '/services/' ), 301 );
		exit;
	}
}, 2 );

/* Canonical for paged archives / search. */
add_action( 'wp_head', 'rel_canonical' );

/* Robots: keep WordPress' default sitemap (wp-sitemap.xml). */
add_filter( 'wp_sitemaps_max_urls', fn () => 1000 );


/* ============================================================
 * Helpers: extract FAQPage and HowTo entities from post content
 * so we can emit JSON-LD without authors hand-editing schema.
 * ============================================================ */

/**
 * Find the "Frequently asked questions" H2 and parse the following
 * H3 + paragraph pairs until the next H2 or end of content.
 *
 * @return array<int,array{0:string,1:string}>
 */
function bv_extract_faq_from_content( string $html ): array {
	if ( ! preg_match( '/<h2[^>]*>\s*(?:Frequently asked questions|Veelgestelde vragen)\s*<\/h2>(.*?)(?=<h2|\Z)/is', $html, $m ) ) {
		return [];
	}
	$section = $m[1];
	if ( ! preg_match_all( '/<h3[^>]*>(.*?)<\/h3>\s*<!--\s*\/wp:heading\s*-->\s*<!--\s*wp:paragraph\s*-->\s*<p[^>]*>(.*?)<\/p>/is', $section, $matches, PREG_SET_ORDER ) ) {
		/* Fallback: simpler H3 + P match without block-comment scaffolding. */
		preg_match_all( '/<h3[^>]*>(.*?)<\/h3>\s*<p[^>]*>(.*?)<\/p>/is', $section, $matches, PREG_SET_ORDER );
	}
	$out = [];
	foreach ( $matches as $m2 ) {
		/* Decode entities: "P&amp;L" in JSON-LD failed Google's rich results check. */
		$q = trim( html_entity_decode( wp_strip_all_tags( $m2[1] ), ENT_QUOTES | ENT_HTML5, 'UTF-8' ) );
		$a = trim( html_entity_decode( wp_strip_all_tags( $m2[2] ), ENT_QUOTES | ENT_HTML5, 'UTF-8' ) );
		if ( $q && $a ) $out[] = [ $q, $a ];
	}
	return $out;
}

/**
 * Treat ordered lists with explicit step language as a HowTo when the
 * post title starts with "How to" (or similar imperative pattern).
 */
function bv_extract_howto_from_content( string $html, string $title ): ?array {
	if ( ! preg_match( '/^(how to|how-to|step-by-step|guide to|tutorial)/i', trim( $title ) ) ) {
		return null;
	}

	if ( ! preg_match( '/<ol[^>]*class="[^"]*wp-block-list[^"]*"[^>]*>(.*?)<\/ol>/is', $html, $m ) ) {
		return null;
	}

	preg_match_all( '/<li[^>]*>(.*?)<\/li>/is', $m[1], $li_matches );
	if ( empty( $li_matches[1] ) || count( $li_matches[1] ) < 3 ) return null;

	$steps = [];
	foreach ( $li_matches[1] as $i => $li ) {
		$text = trim( wp_strip_all_tags( $li ) );
		if ( ! $text ) continue;
		/* If item starts with bold "Title.", use that as the step name. */
		$name = '';
		if ( preg_match( '/^([^.]+?)\.\s+(.*)$/', $text, $sm ) ) {
			$name = trim( $sm[1] );
			$text = trim( $sm[2] );
		}
		$steps[] = [
			'@type'    => 'HowToStep',
			'position' => $i + 1,
			'name'     => $name ?: ( 'Step ' . ( $i + 1 ) ),
			'text'     => $text,
		];
	}

	return [
		'@type'       => 'HowTo',
		'@id'         => get_permalink() . '#howto',
		'name'        => $title,
		'description' => get_the_excerpt(),
		'step'        => $steps,
	];
}
