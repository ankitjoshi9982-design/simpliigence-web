# Building this homepage in Elementor

Target stack: WordPress, Hello Elementor theme, Elementor Pro, Yoast SEO, plus one
cache plugin. Target score: 90+ on PageSpeed Insights for mobile and desktop.
simpliigence.com already runs Hello Elementor, Elementor 4.4.2 and Yoast, so no theme change is needed.

## 1. Time-of-day theme

1. **Elementor → Custom Code → Add New**
   - Location: `<head>`, Priority: `1`, Display: Entire site
   - Paste the contents of `assets/js/theme-boot.js` between `<script>` and `</script>`.
   - Tell the cache plugin not to delay or defer this snippet. In WP Rocket, add `sg-theme` to *Excluded JavaScript* under Delay JS. It is tiny, and it has to run before the page paints.
2. **Site Settings → Custom CSS**: paste the token blocks from the top of `assets/css/site.css`. That is `:root`, the four `html[data-phase=…]` blocks and the `prefers-color-scheme` fallback.
3. **Global Colors**: create Global Colors that point at the tokens, so widgets switch automatically. Elementor Global Colors accept `var()` values through custom CSS. The simplest route is to give each widget a CSS class and style it with `var(--text)`, `var(--surface)` and so on. Alternatively, set colors in widget Custom CSS:
   ```css
   selector { background: var(--surface); color: var(--text); border-color: var(--line); }
   ```
4. **Theme toggle button**: add an HTML widget in the header template containing the `<button class="theme-t" data-theme-toggle>…</button>` markup and the icon sprite. Then add `assets/js/site.js` through Custom Code, location `</body>`, as `<script defer src=".../site.js">`, or paste it inline.
5. **Logos and images**: anything that only works on one background needs both versions. Show the right one with `html[data-mode="dark"] .logo-light{display:none}` and its opposite.

## 2. Section to container mapping

Use Flexbox Containers only. Do not use legacy sections or columns.

| Section | Elementor build |
| --- | --- |
| Header | Theme Builder → Header. Container (row): Site Logo, Nav Menu (with a Mega Menu for Services), HTML widget (theme toggle), two Buttons. Sticky: top, with an effects offset |
| Hero | Container grid (2 columns, 1 on tablet). Left: Heading (H1), Text Editor, Buttons, Icon List. Right: HTML widget containing the programme card markup, or a static SVG/WebP for the simplest build |
| Logo strip | Container with Image widgets, or the HTML marquee. Respect reduced motion |
| Stats | Container grid (4 / 2). Counter widget × 3 plus a Heading |
| Services tabs | Tabs widget (vertical on desktop, horizontal on mobile). Each tab is a nested container with Heading, Text, Icon List and two inner boxes |
| Capabilities | Container grid (6 columns) with spans 4/2/2/2/2. Icon Box widgets |
| Process | Container grid (4 / 1) with Icon Box widgets and a connector line via CSS `::before` |
| Industries | Loop Grid or a 3 / 2 / 1 container grid of Icon Boxes, each linking to an industry page |
| Case study | Container grid (2 columns). Left: content. Right: Testimonial widget on a gradient |
| Testimonials | Loop Carousel or Testimonial Carousel (no autoplay) |
| Comparison | Container grid or HTML table widget |
| Insights | Posts / Loop Grid widget (3 latest posts, first one larger) |
| FAQ | **Accordion** widget with "FAQ Schema" switched on, or Yoast's FAQ block on a block-editor page |
| Call to action | Saved global template with an Elementor **Form** widget, placed on every page |
| Footer | Theme Builder → Footer |

## 3. Yoast SEO

- One H1 per page, from the hero heading. Do not repeat the H1 text in another heading.
- Title format: `%%title%% %%sep%% %%sitename%%`. Write a unique meta description (155 characters or fewer) for each page.
- Fill in Organization, logo and social profiles under Site representation. Yoast then outputs the schema graph.
- Keep the existing URLs (`/expertise/...`, `/customers/`, `/insights/`, `/talk-to-a-solution-architect/`). Add 301 redirects for anything that changes.
- Turn breadcrumbs on and set noindex on tag, author and date archives.
- Submit `/sitemap_index.xml` in Google Search Console.

## 4. Getting to 90+ on PageSpeed

- **Elementor → Settings → Features:** turn on Optimized DOM output, Improved CSS loading, Inline font icons and Lazy load background images. Load Google Fonts locally; the live site already does this.
- **Cache plugin:** page cache, remove unused CSS, delay JS (except the theme boot script), and preload Inter for the hero H1.
- **Hero:** no slider or video. The programme card is HTML/SVG, so it costs almost nothing. If you use an image instead, make it WebP or AVIF, do not lazy-load it, and set `fetchpriority="high"`.
- **Third-party scripts** (analytics, chat, tag manager): delay them until the visitor interacts.
- **Content must be visible without JS.** Do not use Elementor "entrance animations" that start at opacity 0 on sections. They hide content and hurt LCP.
- **jQuery:** remove jQuery Migrate and jQuery UI if no plugin needs them.
- **Test:** run every template in PageSpeed Insights on both mobile and desktop before launch.
