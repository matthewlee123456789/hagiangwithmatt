# Ha Giang With Matt — website

Static website (HTML, CSS, a little JavaScript). No build step is needed to publish it: upload the files as they are.

- `index.html` – homepage; tour pages: `classic-loop.html`, `off-the-map.html`, `cao-bang.html`, `forest-and-stone.html`
- `css/site.css`, `js/site.js` – shared style and script
- `img/`, `video/` – optimised photos and the hero video
- `sitemap.xml`, `robots.txt` – for Google (they assume the site runs at https://hagiangwithmatt.com/)
- `build/` – the Python script that generates the pages from `content_en.py` (edit text there, then run `python3 build/build.py`)
