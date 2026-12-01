# Unlock Home with Gary

A rebuild of unlockhomewithgary.com for Gary Rollins II, Weichert Realtors. It's a plain static site (HTML and CSS), ready to host on Netlify.

- **23 pages** carried over from the original site, with the copy rewritten. Every page keeps its original address (for example `/about-gary-rollins/`), so existing links and search rankings keep working.
- **The blog isn't part of this site.** It stays exactly as it is on the existing site. The Blog menu item and all article links go to the original posts at unlockhomewithgary.com.
- New pages: `/contact/` and `/404.html`. The build also generates `sitemap.xml` and `robots.txt`.

## Editing
Page copy, menus, contact details and links are all in `build.py`. After editing, rebuild:

    python3 build.py

## Forms
The contact, home search, valuation and checklist forms use Netlify Forms, which work automatically on Netlify. After a checklist form is submitted, the visitor goes to the thank-you page, where the PDF in `assets/docs/` can be downloaded.
