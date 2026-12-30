# rockslop-site

Public site for [rockslop.jayd.ml](https://rockslop.jayd.ml), the homepage of
the rockslop project (a Rockbox flasher for cheap MP3 players).

Jekyll + [Just the Docs](https://just-the-docs.com), deployed with GitHub
Pages. The look (quiet dark theme with a chequered strip and a yellow button) is
mostly colors: `_sass/color_schemes/rockslop.scss` and `_sass/custom/custom.scss`.

## Working on it

```
make setup    # install gems into vendor/bundle
make dev      # live-reload server on http://127.0.0.1:4000
make check    # production build + html-proofer
make drafts   # list every WRITE ME placeholder still left
make help
```

## Where things live

- **Prose**: all of it is filler. Every `{% include todo.html text="..." %}`
  renders a dashed "WRITE ME" box saying what belongs there; delete the
  include when you've written the real text.
- **Players**: one file each, `players/<id>.md`, and that file is the single
  place for everything about the player: identity, prose, hardware values,
  download mode and USB IDs, battery runs, feature states and the status
  table. `_layouts/player.html` renders the page from it, and the comparison
  tables read the same files. Missing prose becomes a "Write me" box. To add
  a player, copy `players/yp3.md`. (Failed players live in
  `players/failed/` with `failed: true`, a `chip` and a `why:` table; extra
  prose goes in the body.)
- **Comparison tables**: `_data/hardware.yml` and `_data/features.yml` hold
  only the row names and their order. The values are in each player's file.
  States are defined in `_data/states.yml`.
- **Known firmware versions**: `_data/firmware.yml`. Before a push, run
  `tools/check_firmware.py ROCKSLOP_REPO`: it lists the builds rockslop knows
  and the table lacks.
- **Features and ports**: `features/index.md` lists what we added. The apps and
  demos are in `_data/plugins/native.yml`; each port family (Arduboy, Pokitto,
  Flipper Zero, ...) is described in `_data/plugin_families.yml`, with every
  game in `_data/plugins/<family>.yml` (name, author, source URL, commit,
  license) and one page per family in `features/`. The game lists were
  generated from the credits in the rockbox tree's plugin sources
  (`apps/plugins/<family>/`), so re-check them against the source when the
  tree changes.
- **Announcements**: blog posts in `_posts/` (`YYYY-MM-DD-title.md`, with a
  `title` and a one-line `description`). They list on `/announcements/`, the
  home page and the Atom feed at `/feed.xml`. The welcome post is filler.
- **Photos**: the carousel at the top of each player page shows whatever is in
  `assets/images/<id>/`, picked up by file name (`<id>_<view>.jpg`, e.g.
  `yp3_front.jpg`) and shown in this order of views:
  `marketing, colors, front_rockbox, front_stock, front, back, left, right, top, bottom,
  packaging_front, packaging_back, packaging_left, packaging_right,
  packaging_top, packaging_bottom, manual` (`.jpg`, 1000 px on the long side
  at quality 80; `<id>_marketing.jpg` cropped to the player, 640 px at 82;
  `<id>_colors.jpg`, a listing photo of the colors on sale, likewise).
  Originals live in `pics/` (not committed).
- **The call to action**: `releases_url` in `_config.yml`, used by every
  button.

The numbers in `_data/` were drafted from the rockbox-yp3 repo's docs on
2026-11-19. Check them before publishing.

## Deployment

GitHub Actions builds, validates and deploys `_site/` on every push to
`main`. In **Settings > Pages** set **Source** to **GitHub Actions**, and set
`rockslop.jayd.ml` as the custom domain (the `CNAME` file alone doesn't
configure it).
