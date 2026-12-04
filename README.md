# Simpliigence website: homepage layout

Homepage layout for the simpliigence.com redesign. It is a static HTML/CSS/JS
prototype that maps one-to-one onto Elementor containers, so it can be reviewed
in a browser first and then rebuilt in WordPress + Elementor.

**All copy, numbers, client names and contact details are placeholders.**

| Path | What it is |
| --- | --- |
| `index.html` | Homepage layout (open it in a browser) |
| `assets/css/site.css` | Design tokens for the four time-of-day phases, plus all section styles |
| `assets/js/theme-boot.js` | Time-of-day theme script. It must run in `<head>` before the CSS paints |
| `assets/js/site.js` | Theme toggle, mobile menu, tabs, carousel and count-up. Vanilla JS, loaded with `defer` |
| `ELEMENTOR.md` | How to build this in Elementor and keep PageSpeed at 90+ with Yoast |

## Preview

Open `index.html` directly in a browser, or serve the folder:

```bash
python3 -m http.server 8080
```

To check each theme without waiting for the clock, add `?phase=` to the URL:

- `index.html?phase=morning`
- `index.html?phase=day`
- `index.html?phase=evening`
- `index.html?phase=night`

The choice is saved, so click the clock/sun/moon button in the header to return to **auto**.

## Time-of-day theme

This works the same way as the simpliigence-AI site.

| Phase | Visitor's local time | Mode | Look |
| --- | --- | --- | --- |
| Morning | 06:00 to 11:00 | Light | White with a warm sunrise glow |
| Day | 11:00 to 17:00 | Light | Crisp white with brand blue |
| Evening | 17:00 to 20:00 | Dark | Deep brand blue (#0F2346) |
| Night | 20:00 to 06:00 | Dark | Near-black navy, close to the current site |

- The phase is set on `<html data-phase="…" data-mode="light|dark">` before first paint, so the page never flashes the wrong theme.
- The header button cycles **auto → light → dark → auto**. The choice is stored in `localStorage` under the key `sg-theme`.
- An open tab re-checks the time every minute, so it fades to dark at 17:00 without a reload.
- If JavaScript is off, the page follows the visitor's operating-system light/dark setting.
- The current phase is named in the footer ("Evening theme · follows your local time").

## Homepage sections

1. Announcement bar
2. Sticky header with a Services mega-menu, theme toggle and "Talk to an Architect" button; drawer menu on mobile
3. Hero: headline, two buttons, rating, and an interactive programme card (Implement / Integrate / Automate / Run tabs with an animated integration diagram)
4. Scrolling client-logo strip
5. Stats band with count-up numbers
6. Services: the four engagement models (Implementation, Enterprise Programs, Managed Services, Certified Talent) as tabs, each with outcome and "best for"
7. Capabilities bento grid, including an AI agent chat example
8. "Rhythm of delivery": four-step process timeline
9. Industries: six cards
10. Customers: featured case study, testimonial carousel and credential badges
11. Why us: comparison against a typical partner
12. Insights: three article cards
13. FAQ accordion (also outputs FAQ schema)
14. Closing call to action with a short form
15. Footer

## What this improves over the current homepage

- **Light by day, dark by night**, instead of always dark.
- **Service names say what they are.** "Salesforce Implementation" leads, and the "… By Design" name becomes a label underneath.
- **Every section is visible without scrolling animations.** On the live site, sections below the hero render blank until a scroll animation runs.
- **Real proof:** numbers, a case study with results, testimonials, credentials and a comparison table. The live homepage has client logos only.
- **Adds industries and an FAQ**, which give search engines more to rank.
- **The H1 is not repeated as an H2** in the closing banner.
- **No jQuery.** The behaviour is about 4 KB of vanilla JS.
