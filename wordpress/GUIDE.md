# Simpliigence website: WordPress + Elementor package

This package turns the approved time-of-day design into the real simpliigence.com WordPress site.
It covers all 12 pages, every article and category page, the header and footer, the time-of-day
theme, and the SEO / AEO / GEO setup.

It is built for the site as it runs today: Hello Elementor theme, Elementor (free) and Yoast SEO.
Elementor Pro is not needed.

## What is in the zip

| Item | What it is |
|---|---|
| `simpliigence-by-design.zip` | The WordPress plugin. Install it like any plugin. |
| `elementor-templates/` | The 12 page layouts as Elementor templates. Only needed for the manual method (step 9). |
| `seo-meta.csv` | Every page and article: current SEO title and description next to the new one, with lengths. |
| `CONTENT-REVIEW.md` | New text written for the build (FAQs and a few section headings) to approve. |
| `GUIDE.md` | This guide. |

## What the plugin does

- **Header and footer** for the whole site: menus, mobile menu, sun/moon button, footer links and contact details.
- **Time-of-day theme**: follows the visitor's real sunrise and sunset, blends nine moments, and shows each office's local time. This is the same behaviour as the approved Netlify version.
- **12 page layouts** built section by section with normal Elementor widgets: Heading, Text Editor, Accordion, Shortcode and HTML.
  - Pages: Home, Expertise, the four By Design pages, Simpliigence By Design, About, Customers, Insights, Talk to a Solution Architect, Privacy Policy.
  - Headings and text are edited by clicking them in Elementor.
  - Diagrams, pricing cards and logo grids are HTML widgets; to change their wording you edit the text inside the widget's code.
- **Articles and category pages** get the new look automatically: hero, reading time, author and date, related articles and a call to action. All 26 articles change without editing each one.
- **SEO, AEO and GEO**:
  - Richer schema added to Yoast's: Organization/ProfessionalService, the four services with Concierge pricing, leadership, About and Contact pages.
  - FAQPage schema from every FAQ section.
  - Category pages with fewer than 3 articles are set to noindex and left out of the sitemap.
  - Missing image alt text is filled in.
  - `llms.txt` and AI-crawler rules in robots.txt. Existing ones are left alone if you already have them.
- **Speed**:
  - Self-hosted fonts with size-matched fallbacks, so nothing jumps while they load.
  - One minified stylesheet; all scripts deferred.
  - Emoji, embed and jQuery Migrate scripts removed.
  - Background images not hidden behind lazy-loading.
- **Backups built in**: every page that receives a new layout, and every SEO value, is backed up first and can be restored with one click.

## How it was tested

- **Test install:** a local WordPress copy with the same versions as the live site (Elementor 4.4.3, Yoast, Fluent Forms, Hello Elementor), with all 26 articles and 14 categories copied in.
- **Screens:** every page was checked on desktop (1440px) and phone (390px), in the day and night themes.
- **Lighthouse (Google's PageSpeed engine)**, with files compressed as normal hosting does:

  | | Performance | Accessibility | Best practices | SEO |
  |---|---|---|---|---|
  | Mobile | 96–98 | 100 | 100 | 100 |
  | Desktop | 100 | 100 | 100 | 100 |

  The real score depends on GoDaddy's server speed and on scripts added to the live site, such as analytics, chat and HubSpot. Check it again on the live site (step 8).

## Before you start

1. **Take a full backup** of simpliigence.com. In GoDaddy: My Products → your WordPress site → Backups → Back up now. Or use a plugin such as UpdraftPlus.
2. **Check which plugins are active.** The live site uses a custom plugin called **Simpliigence Core** for its current header and footer. Leave it on for now. The new plugin hides its header and footer while the new design is on, and you switch it off only at the end.
3. **The contact form** on Talk to a Solution Architect is the existing Fluent Forms form `[fluentform id="3"]`. Nothing changes in the form itself, only its styling.

No staging site is needed. The plugin has a **preview mode**: logged-in admins and editors see the new design while visitors keep seeing the current site.

## Step by step

### 1. Install the plugin (visitors see no change)
WordPress → Plugins → Add New → Upload Plugin → choose `simpliigence-by-design.zip` → Install → Activate.

The plugin starts in **"Admins and editors only"** mode. While you are logged in you see the new header, footer and theme; visitors still see the current site. Check this in a private browser window.

### 2. Create preview drafts of all 12 pages
Settings → **Simpliigence** → section 2 → **Create preview drafts for all pages**.

This creates 12 draft pages titled `[Preview] Home`, `[Preview] Expertise` and so on. They are not public and are marked noindex. Open each one from the list on that screen to review it. The real pages are not touched.

### 3. Review with your manager
- Review the drafts, and also `CONTENT-REVIEW.md` (new FAQ answers and headings) and `seo-meta.csv` (new titles and descriptions).
- To change text: Pages → the preview draft → **Edit with Elementor** → click the text.
- If you change a preview draft, copy those changes into the real page after step 4. The plugin applies its own built-in layout, not the edited draft.
- **Shortcut:** apply the layout first (step 4), then make the edits on the real page in Elementor.

### 4. Apply the layouts to the real pages
Settings → Simpliigence → section 2: click **Apply to live page** for each page.

- The current Elementor content of that page is saved as a backup first.
- **Restore old version** puts it back at any time.
- The page URL, title, slug and Yoast settings stay the same.

Visitors still don't see anything yet, because the plugin is in admin-only mode.

### 5. Apply the SEO titles and descriptions
Settings → Simpliigence → section 3 → **Apply all new titles and descriptions**.

- This covers 12 pages and 11 articles.
- The current values are backed up first; **Restore previous values** brings them back.
- The new titles are 60 characters or fewer and descriptions are 110–160 characters, so Google doesn't cut them off.

### 6. Go live
Settings → Simpliigence → section 1 → choose **Everyone (the new design is live)** → Save.

Then check, in a private window and on your phone:
- the homepage, one service page, one article and the contact form (send one test enquiry);
- the menus on mobile;
- the sun/moon button.

### 7. Tidy up
- **Simpliigence Core plugin:** once you're happy, deactivate it; don't delete it for a few weeks.
  - The new plugin already replaces its header, footer and schema.
  - Before deactivating, check whether it does anything else on the site.
- **Preview drafts:** Pages → filter by Drafts → move the 12 pages whose titles start with `[Preview]` to the bin.
- **Caches:**
  - Elementor → Tools → **Regenerate files & data**.
  - Clear any caching plugin, and the GoDaddy cache (My Products → WordPress → Settings → Flush cache).

### 8. Check speed and search
- **PageSpeed Insights** (pagespeed.web.dev): test the homepage, one service page and one article on mobile and desktop.
  - If mobile is under 90, the usual cause is a third-party script (chat, analytics, HubSpot). Load those after the visitor interacts, for example with a "delay JavaScript" option in a cache plugin such as LiteSpeed Cache or WP Rocket.
- **Google Search Console:**
  - Sitemaps → resubmit `sitemap_index.xml`.
  - Use URL inspection on the homepage, and request indexing.
- **Rich Results Test** (search.google.com/test/rich-results): test the homepage. It should find Organization, FAQ and Breadcrumbs.

### 9. Manual method (only if you can't use the plugin's buttons)
1. Elementor → Templates → **Import Templates** → import the files in `elementor-templates/`.
2. Open a page → Edit with Elementor → folder icon → **My Templates** → insert the matching template.
3. Page settings → Page Layout → **Elementor Full Width**.

The plugin must still be installed and active: it provides the styles, header, footer, time-of-day script and SEO features.

## Undo everything
- **One page:** Settings → Simpliigence → **Restore old version**.
- **SEO values:** **Restore previous values**.
- **Hide the new design from visitors:** set mode back to **Admins and editors only**.
- **Remove it completely:** deactivate the plugin, reactivate Simpliigence Core, then restore pages if needed, or restore the backup from "Before you start".

## Editing later
- **Office list and greeting:** the times shown and the greeting text live in `assets/js/sun.js`, in the "Offices" block at the top.
- **Company details** (phones, address, email, social links) and the **menu**: `includes/settings.php`.
- **Styles:** the source files are in the Git repository (`simpliigence-by-design/assets/css/src/`). Edit them, then run `build-assets.sh` to rebuild `sbd.css`. Or ask a developer.
- **Page layouts** are generated from the Python files in `builder/` (in the Git repository). Edits made directly in Elementor are kept, unless someone clicks "Apply to live page" again.
- **Previewing a moment:** add `?time=dusk` (or dawn, morning, midday, afternoon, golden, evening, night) to any URL. `?review` shows the time slider.
