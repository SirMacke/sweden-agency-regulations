# Municipal map

The [before and after comparison](site-2026-12-12-municipal-map.png) shows the deployed page at
`147d636` and the new default page at 1440 and 390 px, with Mora selected. The searchable map follows
the agency and county grids. It uses the layout and colours approved at `bd5978b` in
[plan item 28](../plan.md). The municipal records and map load from local files.

From the repository root run `python3 -m http.server 8792 --bind 127.0.0.1 --directory site`.
Open [the page](http://127.0.0.1:8792/) and select Kommuner or Municipalities, or go directly to
[the map](http://127.0.0.1:8792/#kommun-karta). No query parameters are needed.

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
only path geometry keyed by code and the map dimensions. The site joins these paths by code to the
[second-reviewed records](../../REPRODUCE.md#municipal-site) at runtime. If the geometry is unavailable
or the codes do not match, an alphabetical grid provides access to all 290 municipalities.

To reproduce from the saved archive, follow the repository's fetching rules in [AGENTS.md](../../AGENTS.md)
if a new download is needed. From the repository root run

```sh
python3 -I tools/build_municipal_map.py /path/to/shape_svenska_260225.zip
git diff --exit-code -- site/data/municipal-map.json
```
