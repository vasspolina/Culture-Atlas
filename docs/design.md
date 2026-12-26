# Design and editing the page

How the page looks (the sheet), the layout underneath it, and how to change the page. Back to the [README](../README.md).

## Design

The design is `assets/sheet.css` and nothing else (the sheet, user, 10 Nov 2026; "delete the other design version so there is no confusion and all changes done to new design", 13 Nov 2026). The atlas is set as one sheet. The type is Times New Roman ("Atlas Serif", from the reader's machine, with Liberation Serif, Tinos and EB Garamond as fallbacks) in two sizes, black on white. A lime stone bar (#e2f86c) runs at the head and the foot, 1px grey rules separate the columns, and lists and actions open with an en dash. There are no boxes, corners, shadows or bold. The text line is the sheet's 19 on 15 less 15% (10 Nov 2026) plus 10% (user, 21 Nov 2026: "add 10% line height to all text"), which comes to 17.77 on 15; the large size's line has the same 10% added (`--sh-up`, `--sh-lead`, `--sh-l-lh`). Buttons, tabs, filter pills and the record's title bands keep their own heights. A word under the pointer turns blue (#59a0f1), and whatever is chosen (the open tab, a pressed toggle) is set in italic in that blue. Every rule in the file is inside `@layer sheet` and marked `!important`, so it beats `assets/atlas.css` whatever the selector.

The head bar takes a new colour on every load (user, 16 Nov 2026): a pale ground on the light sheet and a dark one on the dark sheet. A short script after the theme script in `index.html` picks it, and the "COLOUR ON LOAD" block at the end of `sheet.css` draws it. The filter pills have no ground and no dot; each is ink words inside an outline in that filter's own colour (user, 16 Nov 2026). Every name on the map (cities, spaces, the picked space, layer, funder and office names) is plain type on a halo of the map's ground, with no block, pill or frame, and is never truncated (user, 16 Nov 2026). No map dot glows (user, 16 Nov 2026): the halos that used to sit under flagged, Epstein, right-wing, propaganda, independent and open-books marks are gone.

`assets/atlas.css` holds the layout underneath: the panes, the map, the sheets on a phone, the order of things. Its own look (Jokker, the outlined buttons and corners, Serrif in the record, colour blocks) belongs to the earlier design, and nobody sees it, so do not add look to it or describe it as the design. Put every change to how the page looks in `sheet.css`. New pieces are drawn only there (the artists' images, the Images link and the load image have no rule in `atlas.css`). `index.html`, `studies.html`, `reports-admin.html` and `artists-images.html` all load `sheet.css`. `assets/maplibre-gl.css` styles the street map. No CSS or script comes from a CDN.

Contrast is measured against WCAG 2.2: 4.5:1 for text under 24px, and 3:1 for large text, UI components, focus rings and the marks that carry data. No mark relies on colour alone. A space's tier is a circle (clean), square (flagged) or triangle (unverified) on its pin and on its city and museum label. A funding grade is its letter inside the dot. On the money map, funders are squares (public funding), hexagons (companies) and triangles (foundations). Right-wing and Epstein-file marks are a shield and a star, and the key shows each one. On the white ground of light mode the pale layer colours are drawn one step deeper in the same hue (`LINE_LIGHT` in `assets/layers.js`); the pale originals remain as the fills of the name blocks, where the text on them is black. Around a space, each funder's name is a pill (fully rounded, a 1px edge, 10px of padding on either side) filled in its kind's colour. The kind (Public funding, Company, Foundation) sits beside it in an outlined pill, on the outer side, so the name stays next to its mark. The tip under the pointer is a stack of the same pills: the name in the mark's colour, what it is in outlined pills, and what a click does in a solid ink pill. The focus ring is `--focus` (cobalt on light, a lighter blue on dark).

Some behaviour holds whatever the look. Titles stay on one line and are never cut (`fitTitles` in `assets/typeset.js` sets a long one smaller). Only the top and bottom edges of the map are fogged. The selected space's label on the globe carries its whole name. The map has no hover cards (11 Nov 2026) except on the Artists' images layer, and those show only while that layer is on. On desktop the chat column can be dragged wider by its left edge, up to full screen; double-clicking the edge toggles it (`assets/chat-resize.js`).

The Details panel is the full record; desktop has no separate record page. Share information sits in the chat composer and opens the form for a whistleblower review, and the approved reviews of a place are listed at the foot of its record (see [Whistleblower reviews](api.md)). On desktop everything about a selected space, including what the building x-ray finds, appears in the right column rather than on the map.

## Editing the page

`index.html` is edited directly. No script regenerates it. The records are not
in it: they live in `assets/institutions.js`, which `tools/clean_data.py` and
then `tools/embed_data.py` rewrite from `institutions.json`.
`embed_data.py` also writes the hash of the file into its address
(`assets/institutions.js?h=…`, in `index.html` and `sw.js`). Do not edit that hash
by hand or replace it with a release number. The service worker keeps the records
in a cache of their own until the hash changes, so a release that leaves them
alone does not download them again. If a merge conflicts on the hash, take either
side and run `python3 tools/embed_data.py`. Everything else is changed in the
file itself.

A release is three numbers kept equal: `CACHE_NAME` in `sw.js`, `ATLAS_RELEASE`
in `index.html` and the `?v=` on the `sw.js` registration. If they drift apart,
every first visit reloads the page once before it draws.

The design tool's generator, patch and test scripts that used to sit in the
repository root were removed on 13 October 2026. The page had been edited
directly for a long time, and the generators would have overwritten it with
older text and fonts. The research they ingested is kept under `data/inputs/`
(the Consensus library export, the user research tables and the incoming
research notes). One of the removed scripts carried a working Anthropic API
key in base64 pieces; it is still in the git history and must be revoked.

The Academic Research Library window was removed on 14 October 2026. Its 183
studies and eight case studies are kept in `data/library/`, the Gossip Mode
research and the visual critique reference list stay in `data/`, and none of
them ships in the page. Anything that belongs to one institution now sits on
that institution's own record. `tools/attach_research.py` writes four fields,
and re-running it replaces them:

- `study_notes`: a line from a study's abstract that states something specific
  about that institution (9 lines from 7 studies). Each was checked three times
  and keeps the quote it rests on in `data/research_attach/study_findings.json`.
  The other 176 studies name no institution on the map, or name one only in
  passing as an example, and are not shown.
- `case_notes`: case study table rows that the record did not already state,
  copied word for word (74 rows, 88 record entries because a few museums have
  two pins). Rows the record already states are listed with the quote that
  shows it in `data/research_attach/case_decisions.json`.
- `case_study`: the MoMA and Whitney case studies, whole.
- `funder_links`: funders and trustees the map names at three or more
  institutions, only where the record's own text names them (230 links; 55
  where it does not are left out).

Three critical frames on cultural institutions sit beside the artists' critiques on the records they speak to: the museum as archive turned stage, philanthropy as the gift that follows the taking, and art the powerful should fear. They paraphrase published theory. By the editor's decision the page names no author and shows no citation; the works each frame rests on are listed under `rests_on` in `data/research_attach/institutional_critiques.json`. `tools/attach_critiques.py` writes them (as `visual_critiques` entries of kind `theory`) by the rules in that file: by name or focus and size, by funding transparency rating, or by host city. Re-running it replaces them. The chat answers "What do critics say?" and "What critics say about this space?".

The chat also answers "What do employees report?" with a summary of the 127 paraphrased accounts the records carry from Glassdoor, Kununu and Reddit (57 institutions, six countries): what staff praise, what they report against, what a few allege, and how to read the accounts. The summary is the constant `EMPLOYEE_REPORT` in `index.html`, dated 17 October 2026; rewrite it when the accounts change.

Notes saved in this browser are read back inside the chat ("Notes saved in this
browser" in the chat reply opens nothing).
