# Municipal map prototype · 12 December 2026

**Option 1 selected.** The larger map gives readers more room to tap their home municipality.
The [before and after comparison](site-2026-12-12-map-colours.png) shows the change from muted colours
to the agency and county palette at 1440 and 390 px, with Mora selected in both views.
This local prototype is based on PR #2 at `8c150a9`.

Run from the repository root with Python 3.

```sh
python3 -m http.server 8792 --bind 127.0.0.1 --directory site
```

1. [Larger map with a separate result](http://127.0.0.1:8792/?variant=1) gives the whole phone width to the map and search.
2. [List with a locator map](http://127.0.0.1:8792/?variant=2) remains available for comparison.

Switch with the arrows below the coverage note or the Left and Right keys. Both options keep the current selection.
[Without a variant](http://127.0.0.1:8792/#kommun-karta) the grid remains. The trial loads only on loopback.
No external map service, additional package, or live deployment is needed.

Try Mora, Sundbyberg or a four-digit code. Use Down and Enter to choose a search result,
or tap an outline. Zoom with + and −, drag while zoomed, and reset with ↺. Starting a zoom
after picking a municipality centres it. Use a nonzero local count to open the corresponding results,
or the links at the top for all municipalities. The existing agency and county figures stay separate.

The map and legend use the same red and green as the treemaps in both light and dark themes.
The legend counts municipalities. Red marks the 205 with confirmed outdated references.
Green and a check in the legend mark the 84 with zero confirmed findings in the texts examined.
They can still have misprints. Hatching marks Karlstad, which lacks source text and has no numerical result.
An outline and label identify the selection without replacing its fill. Select a municipality to see
its exact counts and open the records. The reviewed data in `site/data/kommuner.json` give 574 findings
and 88 misprints in total.

## Boundary source and rebuild

[Statistics Sweden, Digitala gränser](https://www.scb.se/hitta-statistik/regional-statistik-och-kartor/regionala-indelningar/digitala-granser/)
offers simplified boundaries for statistical maps under CC0. The
[ArcView archive shape_svenska_260225.zip](https://www.scb.se/contentassets/3443fea3fa6640f7a57ea15d9a372d33/shape_svenska_260225.zip)
retrieved on 11 December 2026 contains `Kommun_Sweref99TM.zip`. Its municipal layer files are dated
16 May 2023. These outlines are approximate. They are unsuitable for identifying legal boundaries.

The converter checks the archive SHA-256, reads each polygon and all its rings in SWEREF 99 TM
(EPSG:3006), translates to the north-west origin and rounds to 100 m for SVG. It matches all 290
distinct four-digit `KnKod` values to `kommunkod` and cross-checks `KnNamn`. The output contains
only path geometry keyed by code and the map dimensions. The reviewed figures come from PR #2 at runtime.

To reproduce from the saved archive, follow the repository's fetching rules in [AGENTS.md](../../AGENTS.md)
if a new download is needed. From the repository root run

```sh
python3 -I tools/build_map_prototype.py /path/to/shape_svenska_260225.zip
git diff --exit-code -- site/data/map-prototype.json
```
