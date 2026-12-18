# Lake Havasu Fence

Live site: https://www.lakehavasufence.com (Cloudflare Pages, HTTPS). Static, SEO-ready site for fence installation, block walls and gates in Lake Havasu City, AZ.

- Edit business details, copy, services, cities, photos and blog posts in `site/content.py`; layout in `site/build.py`.
- Every push to `main` rebuilds the site on Cloudflare Pages and the GitHub Pages backup.
- Local build: `python3 site/build.py --prod` (live) or `python3 site/build.py` (noindex staging). Output goes to `site/docs/`.
- **How we build and update these sites:** see [SOP.md](SOP.md).

## Business details (site/content.py)
- Lake Havasu Fence, 60 Acoma Blvd #1610, Lake Havasu City, AZ 86403
- (928) 589-4246, admin@lakehavasufence.com

## Still to do
1. **Web3Forms key:** create a free access key for admin@lakehavasufence.com at web3forms.com and set `FORM_KEY`. Until then, the estimate boxes show call/email buttons instead of a form.
2. **ROC license:** Arizona generally requires a contractor's ROC license number on its advertising. Set `ROC_LICENSE` (e.g. `"ROC 123456"`) once a licensed renter is in place; it shows in the footer. Confirm the rules at roc.az.gov.
3. **Photos:** free Pexels photos (IDs in `IMG`). Swap in real job photos from the renter when you have them.

## Hosting
- **Cloudflare Pages** (main site, www): project `lake-havasu-fence`, connected to this repo, production branch `main`, build command `python3 site/build.py --prod`, output directory `site/docs`. Custom domain `www.lakehavasufence.com`.
- **GitHub Pages** (backup, bare domain): `.github/workflows/pages.yml` publishes to `lakehavasufence.com` and forwards visitors to www. Settings > Pages: Source = GitHub Actions, custom domain `lakehavasufence.com`, Enforce HTTPS on.
- **DNS (Namecheap):** `CNAME www -> lake-havasu-fence.pages.dev`; `A @ -> 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153` (GitHub Pages).
- `functions/_middleware.js` sends lakehavasufence.com and the pages.dev address to www if they ever reach Cloudflare.
