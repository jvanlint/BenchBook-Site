# BenchBook website

The BenchBook website: a showcase page and a step-by-step tutorial. Plain HTML and CSS: no framework, no build step and no external requests. It also serves the update feeds both apps read.

```
index.html      the showcase page
tutorial.html   the tutorial: five stages, twelve steps, from configuring kits and paints to the show table
styles.css      layout, colours (from the app icon), light and dark mode, for both pages
appcast.xml     the Mac app's Sparkle feed, written by the app's release.sh
appcast-windows-*.xml  the Windows app's feeds (x64 and arm64), each with its .signature
assets/         app icon, favicon, screens/ (app screenshots), videos/ (tutorial thumbnails)
                and paints/ (paint lists and their manifest, read by the app)
tools/          paint-lists.py, which checks the paint lists and rebuilds paint-lists.json
```

## Paint lists

BenchBook offers the lists in `assets/paints/` when a library is new and from Paints › Add Paint Lists…, reading `paint-lists.json` to know what's there. Each list is one brand, with exactly the columns `Brand,Range,Code,Name,Type,Standard,Colour`. After adding or changing a list, run `python3 tools/paint-lists.py`: it reports problems, or rewrites the manifest. Then update the list cards in `index.html`. The format is in the app's spec, behaviour.md › Paint lists.

## Preview

Open `index.html` in a browser. Or serve the folder, so links behave as they will online:

```sh
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Before publishing

- **Screenshots** in `assets/screens/` are captures of BenchBook's own windows (`screencapture -l <window id> -o`), so the corners stay transparent and the page adds the shadow. Some photos in them carry third-party watermarks (JetPhotos); replace those shots if anyone objects. Retake a shot by capturing the same window at a similar size and overwriting the file.
- **Tutorial page.** Steps 10 (Build Photos tab) and 11 (Entry Sheet window) show placeholders, marked with a comment, until screenshots are taken. The steps name menu items and shortcuts from the app, so check them when the app changes. Its menu links back to sections of `index.html`.
- **Support.** The support address, support@deadfrogstudios.com, is in the Support section and both footers.
- **Videos** link to YouTube instead of embedding players, so the page loads nothing from YouTube. Each card's thumbnail is a 640×360 copy of the video's YouTube thumbnail, saved in `assets/videos/`. To add a video, copy a card in the Videos section (`#tutorials`) and add its thumbnail.
- **Download link.** Buttons point to `github.com/jvanlint/BenchBook/releases/latest`, which always serves the newest release.
- **Wording.** Check the footer credit and the "Free" and "Signed and notarised by Apple" claims still hold.

## Publishing

This folder is its own git repository, kept out of the app's repository by `/website/` in the app's `.gitignore`. GitHub Pages can serve it straight from the repository's `main` branch: Settings › Pages › Deploy from a branch › `main` / root.
