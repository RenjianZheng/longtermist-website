# Longtermist website

A static, English-language website. No npm dependencies, server, analytics or forms. The `docs/` directory is the generated public website; source templates, assets and configuration are outside it. The visual previews contain invented example tracking data, not personal records.

## Preview on your Mac

Open `docs/index.html` in Safari or Chrome. All four pages work locally. Alternatively, in Terminal, `cd` into this folder, run `python3 -m http.server 8000 --directory docs`, and open http://localhost:8000/. Press Control+C to stop the server.

## Before publishing

1. Open `site-config.json` in a text editor. Enter the legal developer name, a real monitored support email, the actual hosting provider, and legal effective date (`YYYY-MM-DD`). Leave `app_store_url` blank until there is a real listing. No email or ID is invented.
2. Review `templates/privacy.html`, `templates/terms.html`, `templates/index.html`, and `templates/support.html` against the production app and policies. The current app source uses RevenueCat Test Store only; production billing is not enabled. Notes/restore entitlement rules also need final verification. Confirm actual billing IDs, SDK data collection, diagnostics, hosting logs, support retention, lawful bases, rights/contact disclosures and applicable jurisdictions. Obtain legal review if needed. Remove pre-release wording from the templates once it is accurate to do so. This website does not certify legal compliance.
3. Only after completing legal review, set `legal_reviewed` to `true`. When the real listing URL is available and all launch content is correct, set `release_ready` to `true` (requires the other fields). Run `python3 build.py` to regenerate all four pages. The generated preview has noindex and disabled download CTA; noindex is not access control. Do not use draft pages for App Review. If the public listing is not available yet but you need legal URLs for submission, you can publish reviewed legal/support pages with `release_ready` false, then enable it at launch.
4. Preview the generated pages again. Confirm the contact address works and any App Store links are correct.

## Publish with GitHub Pages

Create a NEW public repository named `longtermist-website` (not the existing app repo). Upload this website folder's contents to it, including `docs/.nojekyll` if using Git. In GitHub go to Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save. Use the URL GitHub displays once it is published. You can optionally connect your own domain. Enable HTTPS. Check all pages in a private browser window.

If your base URL is `https://YOUR-USERNAME.github.io/longtermist-website/`, the paths for app integration are:

- Support: `support/`
- Privacy: `privacy/`
- Terms: `terms/`

App Store Connect needs public URLs, and in-app Settings and Pro purchase screen will need corresponding links. For Rate the App, use the actual App Store ID and append `?action=write-review` to the listing URL (or add the parameter if there is already a query). This package does not modify the mobile app or create a remote repo.

## Maintenance

Edit `templates/` for page content, `static/assets/style.css` for design, `site-config.json` for contact and launch details, then run `python3 build.py`. Commit the generated `docs/` together with source changes. Only `docs/` is published. Do not commit secrets, app source, API keys or personal tracking records.

References reviewed for the draft:
- https://developer.apple.com/app-store/review/guidelines/
- https://developer.apple.com/app-store/app-privacy-details/
- https://developer.apple.com/app-store/subscriptions/
- https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy
- https://www.apple.com/legal/internet-services/itunes/dev/stdeula/
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
