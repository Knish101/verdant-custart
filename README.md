# Unlock Home with Gary

A rebuild of unlockhomewithgary.com for Gary Rollins II, Weichert Realtors. It's a plain static site (HTML and CSS), ready to host on Netlify.

- **23 pages** carried over from the original site, with the copy rewritten. Every page keeps its original address (for example `/about-gary-rollins/`), so existing links and search rankings keep working.
- **All 145 blog posts** were migrated as-is, keeping their original `/YYYY/MM/DD/slug/` addresses. Their images now live in `assets/blog/`.
- New pages: `/contact/` and `/404.html`. The build also generates `sitemap.xml`, `robots.txt` and `_redirects`.

## Editing
Page copy, menus, contact details and links are all in `build.py`. Blog posts are in `data/posts.json`. After editing, rebuild:

    python3 build.py

## Forms
The contact, home search, valuation and checklist forms use Netlify Forms, which work automatically on Netlify. After a checklist form is submitted, the visitor goes to the thank-you page, where the PDF in `assets/docs/` can be downloaded.
