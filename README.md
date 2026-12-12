# simonhooi.com

The personal landing page served at https://simonhooi.com. It is a static page (`index.html` plus images and icons)
served by Caddy from `/srv/site` on the Lightsail server.

Split out of the `pfin` repo (its `site/` folder) with its history kept.

To publish a change, copy the files to `/srv/site` on the server.

## CV and link preview

`simon-hooi-cv.pdf` (the Download CV button) and `og.png` (the picture shown when the link is shared) are built from
`tools/cv.html` and `tools/og.html` by `python tools/build.py`. Edit the HTML, rebuild, then publish all three files.
The `tools/` folder itself doesn't need to go to the server.
