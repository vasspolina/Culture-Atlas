"""State Museum of Arts of Uzbekistan, 16 Amir Temur Avenue, Tashkent: the museum building of 1974, a square glazed
box standing behind a low granite-clad podium, with a two-storey annex on its north-east side.

Which building: OpenStreetMap maps the museum as way 471761355 (name "O'zbekiston Respublikasi davlat san'at muzeyi",
wikidata Q4146885, start date 1974), split into a five-level square block (way 689687454) and a two-level annex
(way 665505579). The record's pin falls inside the square block, about 3 m from its middle.

Sources: the mapped outline; Esri satellite imagery (the square block with a parapet round its roof and a raised middle
panel with rows of skylights, a strip about 6 m deep along its south-east front, the flat annex roof); the Commons
photographs "Museum of Arts of Uzbekistan" 1 to 3 and the untitled front view (the south-east front: nine tall glazed
bays with arched lunettes in a plain clad band under the roofline, rising behind a grey granite wall; a granite canopy
bearing the museum's name projects from the wall over the entrance on two tapered piers; the wall runs on to either
side, on the right as the annex front). The patterned screens of 1974 have since been replaced by this cladding.
Published: the date and the mapped plan (the block about 47 by 46 m, the annex to 78 m along). Estimated from the
photographs: the box 19 m to its parapet, the roof panel 1.2 m above it, the podium and annex 5.5 to 6.4 m, the canopy
from 3.8 to 6.8 m, the box's glass set back 6 m behind the podium wall (the strip seen from above).

`along` runs north-east (bearing 50.2) with the entrance front; `out` runs south-east, out of that front towards
Shahrisabz Street, so the front wall is at out = 0 and the back of the box at out = -46.3. The origin is the box's south
corner on the mapped outline.
"""

BOX = 19.0
PODIUM = 5.5


def draw(h):
    s = h.site(50.2, 41.302439, 69.277786)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (0.1, -46.3), (47.2, -46.3), (47.2, -41.4), (71.7, -41.4), (71.7, -22.6), (74.0, -22.5),
        (74.0, -11.2), (71.4, -11.2), (71.4, -5.9), (78.1, -5.9), (78.0, 0.1)])
    p = []
    # The glazed box, set back behind the podium wall on the entrance front.
    p.append(part(s.box(0.1, 47.1, -46.3, -6.0), 0, BOX))
    # The raised middle panel of its roof, with the skylight rows.
    p.append(part(s.box(9.0, 38.0, -37.0, -14.0), BOX, BOX + 1.2))
    # The granite podium along the front, the wall the box rises behind.
    p.append(part(s.box(0.0, 47.0, -6.0, 0.0), 0, PODIUM))
    # The canopy over the entrance, carrying the name, on its two piers.
    p.append(part(s.box(10.5, 36.5, 0.0, 3.5), 3.8, 6.8))
    p.append(part(s.box(16.0, 17.2, 2.0, 3.0), 0, 3.8))
    p.append(part(s.box(29.8, 31.0, 2.0, 3.0), 0, 3.8))
    # The wall running on south-west of the box (the left of the front view).
    p.append(part(s.box(-14.0, 0.0, -1.0, 0.0), 0, PODIUM - 0.5))
    # The two-storey annex on the north-east, its front continuing the wall.
    p.append(part(s.ring([
        (47.2, -41.4), (71.7, -41.4), (71.7, -22.6), (74.0, -22.5), (74.0, -11.2), (71.4, -11.2), (71.4, -5.9),
        (78.1, -5.9), (78.0, 0.1), (47.0, 0.0)]), 0, 6.4))
    return {
        'o': [outline],
        'p': p,
        'v': 320,
        'g': [
            '...........',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###.....###',
            '###.#.#.###',
        ],
    }
