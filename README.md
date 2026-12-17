# Lake Havasu Fence & Wall

Static, SEO-ready rank-and-rent site for fence installation, block walls and gates in Lake Havasu City, AZ.

- Edit copy, services and cities in `site/content.py`; layout in `site/build.py`.
- Build: `python3 site/build.py` (staging, noindex) or `python3 site/build.py --prod` (indexable). Output goes to `site/docs/`.
- `--prod` refuses to build while the phone, email, form key or domain are still placeholders.

## Before going live
1. **Phone:** currently (555) 555-5555. Set `PHONE` / `PHONE_TEL` in `site/content.py` to the call-tracking number.
2. **Email + form:** set `EMAIL`, and `FORM_KEY` to the Web3Forms access key for that inbox.
3. **Domain:** set `PROD_URL` in `site/build.py`, `CANONICAL` / `REDIRECT_HOSTS` in `functions/_middleware.js`, and `DOMAIN` in `.github/workflows/pages.yml`.
4. **ROC license:** Arizona generally requires a contractor's ROC license number on its advertising. Once a licensed renter is in place, set `ROC_LICENSE` (e.g. `"ROC 123456"`) and it shows in the footer. Confirm the current rules with the Arizona Registrar of Contractors (roc.az.gov).
5. **Photos:** pages use free Pexels photos (IDs in `IMG` in `site/content.py`). Swap in real job photos from the renter when you have them.
6. **Cloudflare build command:** switch from `python3 site/build.py` to `python3 site/build.py --prod`.

## Hosting
- **Cloudflare Pages** (main site, `www`): build command `python3 site/build.py` (staging) and later `--prod`, output directory `site/docs`. Project name `lake-havasu-fence` gives `lake-havasu-fence.pages.dev`.
- **GitHub Pages:** `.github/workflows/pages.yml` runs on every push. While `DOMAIN` is the placeholder it publishes a noindex preview at https://vegasrankandrent-alt.github.io/lake-havasu-fence/. Once the domain is set, it becomes the bare-domain backup.

## Pages
Home (fence installation), blog (3 posts, edit `BLOG` in `site/content.py`), 7 service pages (fence installation, block walls, wrought iron, gates, pool fencing, vinyl, repair), 3 area pages (Desert Hills, Parker, Golden Shores), about, contact, legal pages, thank-you, 404, sitemap and robots.

There's no street address, map embed or reviews: it's a service-area site. Add a GBP and real reviews once a renter is in place.
