# SOP: Building and updating a rank-and-rent site

This is the standard flow for every local lead-gen site on this account. It is based on how
lakehavasufence.com was built (this repo). Use this repo as the template for new sites.

**Who's who:** "the owner" is the account owner who asks Claude for the work and approves merges.
**Mike** is the reviewer the owner sends previews to.

Sister repos that follow the same pattern: `norwalk-mobile-mechanic-staging`, `hesperia-handyman`.

---

## 1. How a site is put together

| Piece | Where | What it does |
|---|---|---|
| Content | `site/content.py` | Business name, phone, email, address, hours, services, cities, blog posts, photo IDs, form key. **Almost every change happens here.** |
| Layout | `site/build.py` | Turns the content into HTML pages, schema, sitemap and robots.txt. Also holds `STAGING_URL` and `PROD_URL`. |
| Styles and JS | `site/assets/` | CSS, `main.js`, favicon. |
| Build output | `site/docs/` | Generated. Never edit or commit it (it is in `.gitignore`). |
| Redirects | `functions/_middleware.js` | Sends the bare domain and the pages.dev address to `www`. |
| Backup host | `.github/workflows/pages.yml` | Lake Havasu only: publishes the bare domain on GitHub Pages and forwards to `www`. New sites delete it (section 3). |

Build commands:

```bash
python3 site/build.py          # staging build: noindex, robots blocked (no visible bar)
python3 site/build.py --prod   # live build: indexable, sitemap points at PROD_URL
```

The build prints `WARNING: placeholders still set: ...` while `FORM_KEY` or `ROC_LICENSE` are empty,
and refuses a `--prod` build while the phone, email or domain are still placeholders.

---

## 2. The golden rule: branch, PR, preview, OK, merge

**A push to `main` is a live deploy** (Cloudflare Pages for `www`, GitHub Pages for the bare domain).
So nothing goes straight to `main`.

1. Create a branch, e.g. `photos-service-cards` or `form-key`.
2. Make the change, then run `python3 site/build.py --prod` locally to make sure it builds with no errors.
3. Open a pull request. Cloudflare Pages comments on the PR with a **preview link**: use the
   **Branch Preview URL** (`https://<branch-name>.<project>.pages.dev`), which updates with every push.
4. **Always** send the owner the PR link **and** the preview link. Check the changed pages on the preview, on mobile too.
5. **Merge only after the owner says OK.** Merging deploys to the live site within a couple of minutes.
6. After merge, check the live page and hard refresh (or open in a private window) to beat the cache.

---

## 3. Building a new site from this template

**Step 0, before anything else: license check, reported to the owner first.**
Before a city is picked, a domain is recommended or anything is built, look up whether that state requires a
contractor license or registration number on the website/ads for that trade (from the state licensing board),
and **tell the owner the answer upfront**, with the source:
- **Required** (so far: CA, OR, WA, NV, and AZ for licensed trades): the site can be built as a preview, but it
  **can't go live** without a licensed renter's number. Say this before the owner buys a domain.
- **Not required** (so far: TX foundation repair; CO, NC, VA as far as checked): no number needed, go ahead.
- **Unclear** (so far: MT, NM): say it's unclear and what's missing before going further.
State findings are kept in Claude's project notes (market-research.md); re-check, rules change.

**Where the site is built depends on the license answer** (owner's rule, 2026-12-30):
- **Strict license states** (CA, OR, WA and any other state that requires the number in ads): build and publish
  in **SitePanda**. Claude's part is the Namecheap DNS records for SitePanda, plus the same content rules below.
- **All other states**: this template, on **GitHub + Cloudflare Pages** (everything below).
All the content and design rules in this SOP (quote form, footer-only marketing line, no draft bars or "not
connected" notes, clean design check) apply to **both**.

**Every site that goes live, SitePanda or GitHub + Cloudflare, always gets these two steps right after launch**
(owner's rule, repeated 2026-12-31; details under "Hosting setup" below). A site isn't done until both pass:
1. **Live form test:** send one real quote request on the live domain and confirm the thank-you message and
   the email in the inbox.
2. **Google Search Console:** verify the domain, submit the sitemap, request indexing of the homepage, and
   fill in the masterlist's GSC columns.

**Order for a new site (the owner's rule):**

1. **GitHub first.** Build the site and push it to its own private GitHub repo. If there's no NAP yet,
   use placeholders (below). The owner gets a preview to send to Mike for review (step 10).
   **Do not connect Cloudflare yet.**
2. **NAP arrives.** Put the real name, address, phone (and email) into `content.py` and push.
3. **Then connect Cloudflare Pages** (see "Hosting setup" below) with the `--prod` build. Send the owner the
   `pages.dev` link, then add the domain.

1. **Create the repo** (private) on the account, named after the domain, e.g. `city-trade`.
   Copy in everything from this repo except `.git` and `site/docs/`.
2. **`site/content.py`**: replace every business detail:
   `BRAND`, `LOGO_*`, `TRADE`, `PHONE`, `PHONE_TEL`, `EMAIL`, `HOURS`, `STREET`, `ZIP`, `CITY/STATE`,
   `HOME_ZIPS`, `GEO`, `REGION`, `COUNTY`, then rewrite `SERVICES`, `CITIES` and `BLOG` for the new trade and area.
   Leave `FORM_KEY = ""` until the inbox exists (see section 5).
   **No NAP (name, address, phone) yet?** Build the site anyway with placeholders, then follow step 10:
   - Phone: `PHONE = "(555) 555-5555"`, `PHONE_TEL = "+15555555555"`. The build flags it and **refuses a
     `--prod` build** until the real number is in, so a site can't go live with 555. That's also why
     Cloudflare waits until the NAP is in.
   - Address: `STREET = "ADDRESS TBD"` and the city's main ZIP. The build does **not** check this one, so it
     must be on the step 10 list.
   - Email: `admin@<domain>` once the inbox exists; until then `info@example.com` (the build flags it).
   - Name: use the domain-based brand (e.g. "Lake Havasu Fence"); it rarely needs a placeholder.
3. **`site/build.py`**: set `STAGING_URL` to the Cloudflare Pages address and `PROD_URL` to `https://www.<domain>`.
   Search the file for any wording that is specific to the old trade (e.g. "fence") and update it.
4. **`functions/_middleware.js`**: set `CANONICAL`. Keep `REDIRECT_HOSTS` **empty** while the site lives only on
   pages.dev; fill it in (bare domain + pages.dev address) once the real domain is live.
5. **`.github/workflows/pages.yml`**: **delete it** for new sites. It's the GitHub Pages backup for the bare
   domain, which only works on a public repo (Lake Havasu's repo is public; new source repos are private, and the
   free GitHub plan doesn't host Pages from private repos). The bare domain uses a Namecheap redirect instead.
6. **`README.md`**: update the business details, hosting notes and "Still to do" list.
7. **Photos**: pick Pexels photos (section 4).
8. **Licensing**: already checked in step 0 (above) and reported to the owner before the build. Apply it here:
   - **No number required** (e.g. Texas foundation repair): launch without one and don't ask for it.
   - **Number required** (see step 0): the site
     **stays a preview** until a licensed renter's number is in `ROC_LICENSE` (or the equivalent). Ask for it in
     the draft message to Mike. Being a rank-and-rent site doesn't change this: the ad is for a contractor, so
     the state's advertising rule still applies.
9. Build with `python3 site/build.py` and click through every page before going live.
10. **After every build, Claude's reply always starts with the preview link** so the owner can check it and send it to Mike for review:
    - New site, **no NAP yet** (no Cloudflare): a **GitHub Pages preview** Mike can open directly:
      `https://vegasrankandrent-alt.github.io/<repo>-preview/` (e.g. `laredo-foundation-repair-preview`).
      How it's set up:
      1. The source repo (`<repo>`) stays **private**.
      2. Set `STAGING_URL` in `build.py` to the github.io preview address (so the 404 page and form redirect point
         there), then run the **staging** build (`python3 site/build.py`: noindex, robots blocked,
         placeholders in; no visible bar). Switch `STAGING_URL` to the pages.dev address when Cloudflare is connected.
      3. **Claude creates the public repo in the owner's Chrome** (the API here only makes private repos): open
         `https://github.com/new?name=<repo>-preview&visibility=public` and press Create. Push only the built
         `site/docs/` output to it. Then, also in Chrome (the API refuses this step): repo **Settings > Pages >
         Deploy from a branch > `main`, `/ (root)` > Save**. GitHub Pages is free on public repos; only built HTML
         is public, never the source. The preview is kept out of Google by noindex, not by a visible banner.
      4. Open the github.io link and check the home page, a service page, a city page and the nav links load
         before sending it. Re-push the preview repo after every change.
      5. Once the NAP is in and Cloudflare is connected, the `pages.dev` link replaces it; archive or delete the
         `-preview` repo then.
    - New site, **NAP in and Cloudflare connected**: `https://<project>.pages.dev`.
    - Any change on a branch/PR: the **Branch Preview URL** from the Cloudflare bot comment on the PR,
      `https://<branch-name>.<project>.pages.dev` (it always shows the branch's latest push).
      Example: `https://add-site-sop.lake-havasu-fence.pages.dev`.
    If any NAP detail is still a placeholder, the reply then also includes:
    - a **list for the owner** of exactly what is still missing (phone, address, email, license number,
      Web3Forms key) and where each one goes in `content.py`;
    - a **draft message to Mike** the owner can copy and send, with the preview link in it. Template:

      > Hi Mike, the [Brand] site is built and ready for your review:
      > Preview: [github.io preview link]
      > Before it can go live I still need:
      > 1. The phone number customers should call (or a tracking number that forwards to the renter)
      > 2. The business address to show on the site and Google (or say if it should be hidden)
      > 3. The email address where quote requests should go
      > 4. The [state] contractor license number, if one is needed
      > 5. 3 real customer reviews (name or initials, town, a few sentences, star rating)
      > Recommended domain to buy on Namecheap: [domain] ([first-year price], renews at [renewal price]).
      > Backups if it's gone: [backup 1], [backup 2].
      > Once I have these I'll connect Cloudflare and send the live preview link. Thanks!

    Drop the lines that aren't missing. Nothing goes live until every placeholder is replaced.

### Hosting setup (one time per site, only after the real NAP is in)

**Every site is hosted on GitHub + Cloudflare** (owner's rule, 2026-12-28):
GitHub repo `<repo>` (the code) -> Cloudflare Pages builds it on every push to `main` -> live at
`https://www.<domain>` via Namecheap DNS. Claude does all three steps below at launch.

- **Cloudflare Pages**: Create project, connect the GitHub repo, production branch `main`,
  build command `python3 site/build.py --prod`, output directory `site/docs`. Add custom domain `www.<domain>`:
  **Custom domains > My DNS provider > Begin CNAME setup**, then after the DNS step, **Check DNS records**.
  (Laredo: www went Active with SSL in about 40 minutes.)
- **DNS (Namecheap): Claude always does this itself at launch**, in the owner's Chrome (owner's rule,
  2026-12-28), starting from the Namecheap dashboard **https://ap.www.namecheap.com/** > Domain List >
  the domain > **Manage > Advanced DNS**. Check that the domain is in
  the signed-in Namecheap account first; if it isn't, ask the owner which account it's in. Namecheap's two
  default parking records (CNAME www -> parkingpage, URL Redirect @) can be **edited in place**:
  - `CNAME www -> <project>.pages.dev`
  - **Bare domain** (worked for Laredo, 2026-12-29): serve it from the public `<repo>-preview` repo on GitHub Pages.
    1. At launch, replace everything in `<repo>-preview` with small **forwarder pages**: one per site path plus
       `404.html`. Each has a canonical link to the www page, a JavaScript `location.replace` that keeps the path,
       and a meta refresh to www. Add a `CNAME` file holding the bare domain (pushing it sets the custom domain),
       an empty `.nojekyll`, and an allow-all `robots.txt`. Remove the sitemap and assets.
       (After this, the github.io preview link no longer shows the site; the pages.dev/www site replaces it.)
    2. Namecheap Advanced DNS: make the `@` record an **ALIAS Record** with value `vegasrankandrent-alt.github.io`
       (edit the existing `@` row in place). Leave the www CNAME on pages.dev. Don't use a URL Redirect record: it
       doesn't serve `https://<domain>`.
    3. Wait: GitHub's DNS check passed within about 35 minutes; the HTTPS certificate took up to about 2.5 hours.
    4. `<repo>-preview` Settings > Pages: try ticking **Enforce HTTPS**. On Laredo it would not save (red X,
       twice) and GitHub started re-issuing the certificate; https forwarding worked without it, so don't block on it.
    5. Check `https://<domain>/` and a deep path both land on the same page on www. Also check `http://<domain>`.
       (Laredo: https forwarding confirmed; http:// not yet confirmed.)
  - Lake Havasu only (public repo): `A @ -> 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153`
    to the GitHub Pages backup, with repo Settings > Pages: Source = GitHub Actions, custom domain `<domain>`,
    Enforce HTTPS on.
- **Always test the form and email once the live site is up, SitePanda sites included** (owner's rule, 2026-12-28). First confirm the site's
  inbox receives mail (section 5, step 1). Then, on `https://www.<domain>`,
  send one real quote request (name "TEST - please ignore") and confirm: the thank-you page loads on the live
  domain, the submission shows in the Web3Forms **Submissions** tab, and the owner confirms the "New estimate
  request" email reached their inbox (check spam) with every field filled in. Report the result to the owner. If the email doesn't arrive, the site isn't done.
- **Google Search Console + sitemap: REQUIRED for every site, as soon as it goes live** (owner's rule, 2026-12-29),
  in the owner's Chrome, for **SitePanda sites and GitHub + Cloudflare sites alike**, once the live form test
  passes and before the masterlist. (SitePanda: use the sitemap URL SitePanda publishes; check it opens first.)
  1. Check the live site first: `robots.txt` allows everything and names the sitemap, every sitemap URL returns
     200, none is noindex, and each canonical matches its URL.
  2. Search Console (the owner's Chrome is signed in to the account the masterlist calls "our GSC"):
     property menu > Add property > Add a website > **Domain**, enter the bare domain (`<domain>`).
  3. Copy the full TXT value. The box cuts it off on screen, so read the field itself.
  4. Namecheap > Advanced DNS > Add New Record: **TXT Record**, host `@`, value `google-site-verification=...`,
     TTL Automatic, Save. It sits fine next to the ALIAS `@` record. (If Namecheap has signed out, the owner signs in.)
  5. Click **Verify**. On Laredo it passed first try, about a minute after saving. If you must leave, use Verify
     Later: the domain then waits under "Not verified" in the property menu with the same TXT value.
  6. Sitemaps > submit the full `https://www.<domain>/sitemap.xml`; it should show **Success** with the page count.
  7. URL Inspection > `https://www.<domain>/` > **Request indexing** (about a minute).
  8. Masterlist: GSC Status "Verified (our GSC)", Sitemap "Submitted - Success (<N> pages)",
     GSC Checked = the date (MM/DD/YYYY).
  (Proven on Laredo, 2026-12-29.)
- **Last step: update the masterlist** (owner's rule, 2026-12-28), only after the live form test passes.
  Sheet: the masterlist (link in Claude's private project notes; not written here because this repo is public).
  Find the site's **existing row** (match Name / City / State; don't add a duplicate) and fill in what's known:
  Site (`https://www.<domain>`), Phone Number, Email Forms (the inbox the form sends to), Address, and
  **Status = "Published"**. Fill GBP, GBP Link, # of Reviews, BL Spreadsheet, GSC Status, Sitemap and
  GSC Checked only with facts you've checked; leave them blank otherwise. Tell the owner what you changed.
- After DNS is live, fill in `REDIRECT_HOSTS` in the middleware (in the same PR as `FORM_KEY`; pages.dev then
  redirects to www with the path kept).

---

## 4. Photos

- Photos are free **Pexels** photos, hotlinked from images.pexels.com. Each entry in `IMG` is
  `"key": (pexels_id, "alt text")`. The ID is the number at the end of the Pexels URL,
  e.g. `pexels.com/photo/white-fence-8677183/` -> `8677183`.
- Each service has an `"art"` key that picks its photo. That photo shows on the **service card**
  (home page and services page) and on the **service page** itself. Blog posts use `"img"`.
- To change a photo: add or edit the `IMG` entry, point the service's `"art"` at it, then PR + preview as usual.
- The owner can send their own Pexels links; just take the ID from each link.
- Always write real alt text that describes the photo (it helps SEO and accessibility).
- Swap in real job photos from the renter when available (put them in `site/assets/img/` and adjust `img()`/`px()` in `build.py`).

---

## 5. Contact form (Web3Forms)

**Every site and every preview always shows the full Web3Forms quote form** (name, phone, service, city,
project details, submit button) in every estimate box: home page, service pages, city pages and contact page.
A call/email box on its own is not acceptable, even on a preview with no NAP yet.

- **The form is always connected, from the first preview** (owner's rule, 2026-12-30). Never show a dead form,
  and never show these (the owner rejected them on the Victorville draft):
  - "Online requests open soon. For now, please call ..." under the button;
  - a "This form is not connected yet, so nothing was sent. Please call." box after submitting.
- Until the site has its own inbox and key, set `FORM_KEY` to a **holding Web3Forms form** whose recipient is
  the owner's own inbox (address in Claude's project notes, not written here because this repo is public).
  Leads from previews then still reach the owner. Swap in the site's own key at launch ("Turning the form on").
- The template's `quote_form()` falls back to a call/email box when `FORM_KEY` is empty; with the holding key
  set, that fallback never shows. Don't add a "not connected" note to the fallback.
- SitePanda sites: use the builder's form or the Web3Forms embed, connected to the same inbox; same rules.
- Check the preview: open the home page and the contact page, confirm the form fields are visible, and submit
  one test to confirm it says thank you (not "not connected") before sending the link.

### Turning the form on

1. **First, make sure the site's inbox (e.g. `admin@<domain>`) can actually receive mail.** A new domain has
   no mailbox or forwarder, so the Web3Forms key (and every lead) would never arrive. In Namecheap:
   Domain List > the domain > **Manage > Domain tab > Redirect Email**. Check there's a forwarder for
   `admin@<domain>`; if not, add one: **always forward `admin@<domain>` to the owner's own inbox** (owner's rule,
   2026-12-28; the address is in Claude's project notes, not written here because this repo is public).
   Then send a plain test email to `admin@<domain>` and confirm it arrives before requesting the key.
2. **Web3Forms > Linked Emails**: add `admin@<domain>`. The owner clicks the verification email that arrives in
   their inbox (this also proves the forwarder works).
3. **Web3Forms > Create New Form**: **change the recipient** to `admin@<domain>` (it defaults to the Lake Havasu
   address), then copy the access key.
4. In **one PR**: set `FORM_KEY = "<the key>"` in `site/content.py`, fill `REDIRECT_HOSTS`, and delete
   `.github/workflows/pages.yml`. (The key is public by design; it sits in the page HTML.)
5. **Free plan limits:** 2 extra linked emails and 250 submissions a month **across all forms**. Check the
   count before adding a new site; tell the owner when it's close.

### Testing the form (required before merging)

1. Open the PR's pages.dev preview and go to **/contact/**. Confirm the form shows name, phone,
   service, city and project fields (not just call/email buttons).
2. Submit **one** real test: name `TEST - please ignore`, a real phone number, any service and city.
3. Confirm:
   - the browser lands on the **/thank-you/** page (on the live domain, since the redirect uses `PROD_URL`);
   - the email **"New estimate request - <Brand>"** arrives in the inbox within a few minutes (check spam too);
   - every field you filled in is in the email.
4. Try submitting with a required field empty: the browser should block it.
5. Note the result on the PR, get the owner's OK, merge, then **always** repeat one test on the live site
   (see "Hosting setup": the live email test is required after every launch).
6. Re-test the form any time the form code, the inbox or the key changes, and after the site is rented
   (form email should forward to the renter, or the renter's inbox gets its own key).

Spam protection: a hidden `botcheck` honeypot field is already in the form.

---

## 6. Domain recommendation

Every new-site handover includes a **recommended domain for Mike to buy on Namecheap** (Mike buys it;
Claude never purchases). It goes in the draft message to Mike (section 3, step 10).

1. **Pick names** in this order of preference:
   - exact match `<city><trade>.com` (e.g. `lakehavasufence.com`), then
   - `<trade><city>.com`, `<city><trade>pros.com`, `<city><trade>co.com`, or with the state (`<city><trade>az.com`).
   - **.com only.** No hyphens, no numbers, short, easy to say on the phone. No brand or trademark names.
2. **Check each one on Namecheap's domain search** (namecheap.com, in the browser). Only recommend a name that is:
   - **available** to register now (not "Make offer", not an aftermarket listing, not already registered);
   - **not marked Premium**, at a normal .com price (roughly $15 or less the first year). Note both the
     **first-year price and the renewal price** Namecheap shows, since promos can renew higher.
3. Give **one recommended domain plus 2 available backups**, with prices, and the date checked
   (availability can change before Mike buys).
4. After Mike buys it: set `PROD_URL` and `CANONICAL`, then DNS per "Hosting setup".

If the exact-match .com is taken, say who holds it if WHOIS shows anything useful (e.g. registered but no site),
in case it's worth asking about, but still recommend an available backup.

---

## 7. Reviews

Every site gets a **reviews section with room for 3 reviews**. They must be **real reviews from real customers**.

- **Never write made-up reviews**, even as placeholders. Fake reviews mislead homeowners, break FTC rules
  (the FTC's 2024 rule on fake reviews allows civil penalties), and get sites and Google listings penalized.
- **No reviews yet:** the reviews section stays hidden. The "why choose us" / trust block (free estimates,
  written quotes, hours, etc.) fills that spot, using only true statements.
- **Getting reviews:** the draft message to Mike (section 3, step 10) asks for 3 real customer reviews:
  name or initials, town, a few sentences and the star rating, with the customer's OK to post them.
  Reviews copied from the business's Google profile are fine with the business's permission; link to the profile.
- **Where they go:** `REVIEWS` in `site/content.py`, as `(name, town, stars, text)`. The section renders
  only when the list has entries. (Template to-do: this list and section aren't in `build.py` yet;
  add them on the next site build.)
- **Schema:** don't add `AggregateRating`/`Review` schema for reviews the business shows about itself;
  Google ignores self-serving review stars for local businesses and it can trigger a manual action.

---

## 8. SEO standards

What the template already does on every page (keep it that way on every new site):

- **Unique `<title>` and meta description** per page, with the service + city keyword
  (e.g. "Fence Installation Lake Havasu City AZ | Free Estimates"), title under ~60 characters,
  description under ~155.
- **One H1 per page** that matches the page's keyword; H2s for sections.
- **Canonical URL**, Open Graph tags, and `index, follow` on the live build (`noindex` on staging and the
  thank-you page).
- **Schema (JSON-LD):** LocalBusiness with NAP, hours, geo and map; BreadcrumbList; FAQPage on pages with FAQs.
- **Page structure:** one page per service, one page per nearby city, a services hub, a service-areas hub,
  and blog posts that link back to service pages (internal links with descriptive anchor text).
- **NAP identical everywhere:** header, footer, contact page, schema and the Google Business Profile.
- **Images:** descriptive alt text, width/height set, lazy loading below the fold, responsive `srcset`.
- **`sitemap.xml` and `robots.txt`** generated on every build; submit the sitemap in Google Search Console at launch.
- **Fast and mobile-first:** static HTML, no heavy scripts; check every new site on a phone.

Content rules for new sites:

- Write for the local area: real neighborhoods, ZIPs, climate and local issues (e.g. desert heat, monsoon wind),
  not generic text. No copy-pasted text between sites.
- Each service page: ~400+ words, a "signs you need it" list, what's included, and 3 FAQs.
- Each city page: unique intro about that town, its ZIPs, and links to the main services.
- At least 3 blog posts answering real local questions, each linking to 1–2 service pages.
- Don't stuff keywords; one clear target phrase per page.

### No draft clutter, marketing line in the footer only (owner's rule, 2026-12-30)

- **No yellow (or any) draft/review/staging bar** in the header or anywhere on the page, on previews too.
  Previews stay out of Google with `noindex` and a blocking `robots.txt`, which visitors don't see.
- **No "not connected" / "opening soon" form notes** (section 5).
- **The marketing/referral disclaimer** ("This is a marketing and referral website, not a contractor ...")
  goes in the **footer only**: not in the hero, not under buttons, not next to the form.
- Every page keeps the quote form.

### Clean design check (owner's rule, 2026-12-30)

Do this on every site, whichever builder made it (this template, SitePanda or anything else), **before showing
the owner a preview link**. A Victorville SitePanda draft showed bullet dots above every menu item and
dropdown entry; that must never reach the owner again.

- **No stray list bullets** anywhere in the header menu, dropdowns or footer (fix with `list-style: none` on the
  menu lists, or the builder's equivalent setting).
- **Menu lined up** with the logo and the phone button (same vertical center, nothing pushed down).
- **Dropdowns tight and even:** same spacing between every item, no big gaps, no empty rows.
- **One consistent font** across the menu, buttons and body (no mix of builder default and site font).
- Check it on **desktop and phone**, with each **dropdown open** and the phone menu open. Take a quick look at
  the footer too.
- If anything fails, fix it first, then send the preview.

---

## 9. Pre-launch checklist

- [ ] Real NAP in place: no 555 phone, no "ADDRESS TBD", no example.com email. Phone, email, address and hours are correct on every page (header, footer, contact page, schema).
- [ ] Phone links dial the right number on a phone.
- [ ] Quote form visible on every page with an estimate box, and tested end to end (section 5).
- [ ] After launch: test email sent from the live site and received in the inbox.
- [ ] Search Console verified, sitemap submitted, homepage indexing requested (required: a site isn't done without it).
- [ ] Masterlist row updated (Status = Published, GSC columns filled).
- [ ] License number set if the state requires it.
- [ ] License number shown if the state requires one (section 3, step 8); otherwise none needed.
- [ ] Every service and city page has a photo, title, meta description and FAQs.
- [ ] Reviews section shows only real reviews (or is hidden); no review schema.
- [ ] No draft/staging bar, no "not connected"/"opening soon" notes; marketing disclaimer in the footer only (section 8).
- [ ] Form connected (holding key or the site's own key) and a test submission says thank you.
- [ ] `--prod` build: robots allows crawling, sitemap uses the real domain.
- [ ] Clean design check passed on desktop and phone, dropdowns open: no stray bullets, menu aligned, tight even spacing, one font (section 8).
- [ ] `www` loads over HTTPS; bare domain and pages.dev forward to `www`.
- [ ] Sitemap submitted in Google Search Console; Google Business Profile links to the site.

## 10. Routine updates

| Change | Edit | Then |
|---|---|---|
| Phone / email / hours | `site/content.py` | PR, preview, OK, merge |
| Service or city copy | `SERVICES` / `CITIES` in `content.py` | PR, preview, OK, merge |
| New blog post | add to `BLOG` in `content.py` | PR, preview, OK, merge |
| Photo | `IMG` + `"art"`/`"img"` key | PR, preview, OK, merge |
| Form key | `FORM_KEY` | PR, **form test**, OK, merge, live test |
| Layout / design | `site/build.py`, `site/assets/` | PR, preview on mobile and desktop, OK, merge |
