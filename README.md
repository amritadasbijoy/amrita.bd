# amrita.bd — portfolio site

Portfolio and lead-capture site for **Amrita Chandra Das**, Camtasia and screencast
video editor. Plain HTML, CSS and JavaScript — no framework, no build step.

## Run it locally

```bash
python3 -m http.server 8092
```

Then open <http://localhost:8092>. Any static file server works; there is nothing to compile.

## Layout

| Path | What it is |
|---|---|
| `index.html` | The whole site — one page |
| `privacy.html` | Privacy policy |
| `css/style.css` | All styles |
| `js/script.js` | Showreel player, tabs, FAQ, compare slider, form, analytics events |
| `assets/` | Web-optimised video, poster frames, photo, logos, share image |
| `robots.txt`, `sitemap.xml` | Search engine directives |
| `_source/` | Original full-size media — **not committed**, not deployed |

## Before deploying

- [ ] Replace `YOUR-CLOUDFLARE-TOKEN` in `index.html` with the real Cloudflare Web
      Analytics token. The beacon stays inert until you do, so nothing breaks if you forget.
- [ ] Confirm `me@amrita.bd` actually receives mail — it is printed publicly and is
      the contact form's fallback path.
- [ ] Exclude `_source/` from the upload (it is gitignored, so a git-based deploy
      handles this automatically).
- [ ] Force HTTPS, and pick either `amrita.bd` or `www.amrita.bd` and 301-redirect the
      other. The canonical URL is `https://amrita.bd/` — the live site must match.
- [ ] Submit `sitemap.xml` in Google Search Console.

## Notes

- The contact form posts to **Web3Forms**; the recipient inbox is configured in the
  Web3Forms dashboard, deliberately not in this markup.
- Analytics is **Cloudflare Web Analytics** — cookieless, so no consent banner is
  needed. It records pageviews only; the `track()` calls in `js/script.js` are
  vendor-neutral and will start reporting if Umami or Plausible is added later.
- The site is built to survive JavaScript failing: content renders without it, and
  the tabbed section falls back to showing every panel.
