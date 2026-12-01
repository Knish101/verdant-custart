# Unlock Home with Gary

A rebuilt site for Gary Rollins, a real estate agent. It's plain static HTML and CSS with no build step needed to host it.

Pages: Home, About Gary, Buy, Sell (with a free home valuation form), Reviews, Contact.

## Filling in Gary's details
Text highlighted in yellow (`<span class="ph">…</span>`) is a placeholder for real information from the original site: phone, email, brokerage, license, bio, reviews, photos.

The pages are generated from `build.py`, which holds the shared header, footer and all page copy. Edit it, then run:

    python3 build.py .

## Forms
The contact and valuation forms use Netlify Forms. They work automatically when the site is deployed on Netlify.
