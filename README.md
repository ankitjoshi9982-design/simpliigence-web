# Simpliigence website: homepage layout

Homepage layout for the simpliigence.com redesign. Two options: **Option 2** is in the repo root, and **Option 1** is in `option-1/`. Screenshots of each are in `previews/option-1/` and `previews/option-2/`.
prototype that maps one-to-one onto Elementor containers, so it can be reviewed
in a browser first and then rebuilt in WordPress + Elementor.

**All copy, links, client logos and insight images are taken from the live simpliigence.com homepage.** Only the layout and visual design are new.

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

## Homepage sections (v3)

The section order and the text match the current simpliigence.com homepage.

1. **Header:** logo, Expertise and About Simpliigence dropdowns, Customers, Insights, a theme toggle, "Talk to a Solution Architect", and a menu that opens the About Us and Contact Info panel
2. **Hero:** centred headline over a soft blueprint grid, two buttons, and a "blueprint" panel that connects the four By Design models to one Salesforce core, with the rhythm-of-delivery steps underneath
3. **Our Customers Define Us:** one large editorial statement
4. **Salesforce Services, By Design:** sticky intro on the left; the four engagement models as numbered cards on the right, all visible (no tabs, so all of the text is crawlable)
5. **Our Valued Clients:** a monochrome logo marquee that follows the theme
6. **Simpliigence By Design:** a deep brand-blue band with the "intentional" statement and a four-step timeline for the rhythm of delivery
7. **Deep Expertise, Driving the Salesforce Economy:** a bento grid of the four proof points
8. **All Insights:** topic chips, one featured article and the next four in a list
9. **Closing call to action:** a brand-blue panel with a gold button
10. **Footer:** quick links, services, contact, socials and a large "By Design." wordmark

Brand colours and fonts are listed in `BRAND.md`.

## What this improves over the current homepage

- **Light by day, dark by night**, instead of always dark, using only the brand palette.
- **Same sections, stronger proof.** "Our customers define us" now has numbers and a client story, where the live page has a heading and one line of text.
- **Each engagement model shows what it delivers:** checkpoints and a small status visual, instead of a paragraph and an abstract graphic.
- **Every section is visible without scrolling animations.** On the live site, sections below the hero render blank until a scroll animation runs.
- **The H1 is not repeated** as the closing banner heading.
- **No jQuery.** The behaviour is about 4 KB of vanilla JS.
