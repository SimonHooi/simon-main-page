# simonhooi.com

The personal landing page served at https://simonhooi.com. It is a static page (`index.html` plus images and icons)
served by Caddy from `/srv/site` on the Lightsail server.

Split out of the `pfin` repo (its `site/` folder) with its history kept.

To publish a change, copy the files to `/srv/site` on the server.

## CV and link preview

`simon-hooi-cv.pdf` (the Download CV button) and `og.png` (the picture shown when the link is shared) are built from
`tools/cv.html` and `tools/og.html` by `python tools/build.py`. Edit the HTML, rebuild, then publish all three files.
The `tools/` folder itself doesn't need to go to the server.

## SEO

`robots.txt` and `sitemap.xml` go to the server with `index.html`; update the sitemap's `lastmod` when the page changes.
Caddy redirects `/index.html` to `/` and returns 404 for backup files (`*.bak*`), so a backup left in `/srv/site` can't show up as a duplicate page.
Content only starts hidden for the scroll-reveal animation when JavaScript runs (the `js` class on `<html>`); the hero heading and intro are never hidden.
