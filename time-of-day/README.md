# Simpliigence homepage: light that follows the visitor's sun

Built from the manager's feedback, on top of Option 2 with the exact simpliigence.com content.

## What changes, and what never does

- **Follows the visitor's real sun.** The sun's height comes from the visitor's time zone and today's date (no location popup). 7 pm in Bengaluru in December is dark; 7 pm in New Jersey in June is still light.
- **Nine moments that blend:** before dawn, dawn, morning, midday, afternoon, golden hour, dusk, evening, night. The page re-checks every minute and fades between states.
- **The light changes:** sky gradient, sun and moon position, stars, warmth of the page at golden hour, shadow direction and length under cards, office windows lighting up after dusk, the page background.
- **The brand never changes:** logo, brand navy, blue and gold, layout, readable text. Night is deep navy (#102548), not black.
- **The time means something:** a greeting ("Working late? So is our Bengaluru team, just starting their day.") and a strip with each office's local time and whether that team is in the office.

## Review links

Add these to the address:

| Link | Shows |
| --- | --- |
| `?time=dawn` | any moment: `before-dawn`, `dawn`, `morning`, `midday`, `afternoon`, `golden`, `dusk`, `evening`, `night` |
| `?at=19:40` | an exact time |
| `?tz=Asia/Kolkata` | a visitor in another time zone (for example `America/New_York`, `Europe/London`) |
| `?review` | a slider to scrub through the day, buttons for each moment and a city picker |

Combine them, for example `?tz=Asia/Kolkata&time=golden`.

The sun-and-moon button in the header cycles **follow the sun → day → night**. The choice is saved in the browser.

## Files

| File | What it does |
| --- | --- |
| `index.html` | The homepage |
| `assets/js/sun.js` | Sun position, the nine moments and all colours. Runs in `<head>` before the page paints |
| `assets/js/scene.js` | Draws the skyline, sun, moon and stars; greeting; office times; toggle; review bar |
| `assets/css/sun.css` | Sky hero, office strip and review bar styles |
| `assets/css/site.css`, `assets/js/site.js` | The Option 2 layout and interactions |

Offices are listed once at the top of `assets/js/sun.js` (`OFFICES`). Edit that list to add or remove one.

## Publish on Netlify (free)

1. Go to https://app.netlify.com/drop and sign in.
2. Drag this `time-of-day` folder onto the page.
3. Netlify gives you a link such as `https://something.netlify.app`. Rename it under **Site configuration → Change site name**.

The page has `noindex` set, so the review link will not show up in Google.

## On WordPress later

`sun.js` goes in Elementor → Custom Code (`<head>`, priority 1, excluded from the cache plugin's delay JS). `scene.js` goes in before `</body>`. The hero becomes an HTML widget. It all runs in the visitor's browser, so GoDaddy's server time and page caching do not affect it.
