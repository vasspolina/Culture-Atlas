"""The Light, Aykley Heads, Durham (the former Durham Light Infantry Museum and Durham Art Gallery, 1968-69; remodelled
and extended by NORR for Durham County Council, opened 22 August 2026).

The record stands for the art centre in the former DLI Museum building, OpenStreetMap way 27332047 "The Light"
(old_name "The Durham Light Infantry Museum & Durham Art Gallery", wikidata Q113015102), edited in November 2026 after
the reopening. The pin sits on it. A white panelled box stands out a little over a glazed ground floor. A dark metal-clad
box stands on the east half of its roof only, close behind the white walls on the south and east; the west half is a flat
roof. At the west end a white stair tower with a rounded outer side rises from the ground to the height of the white box
and is joined to it by a narrow glazed link.

Sources: OpenStreetMap way 27332047 for the outline: 42 by 30 m, with the tower, 6.6 by 8.2 m, on the west end. Photographs:
the contractor's drone picture from the south-west (Willmott Dixon), the south-west and west sides (The Light's own page,
blooloop, This is Durham), the south-east corner (Visit County Durham, FAD Magazine), and the south front nearly square on
across the pond (TGA Consulting Engineers). Esri's aerial, taken during the works, shows the dark box over the east 21 m and
the rounded tower. Heights are read from the picture across the pond, where the front's columns stand 6.5 m apart (six
bays on the 40.3 m front): soffit of the white box 5.7 m, its top 11.6 m, top of the dark box 14.6 m. Door heights in the
pictures of the south-east corner give the same. Estimated: the overhangs (0.8 m south and west, 0.4 m east), the exact
curve of the tower, and how far back the higher middle of the dark box (1 m more, seen in the drone picture) stands. No
photograph of the north side was found; the ground there lies about 5 m higher (Environment Agency laser survey).
The timber-clad footbridge beside the tower is left out.

Frame: h.site(294) at the south-east corner of the outline (54.7841501, -1.5807612): `along` runs west-north-west
along the south front, `out` runs north-north-east into the building, in metres.
"""
import math

LAT, LON = 54.7841501, -1.5807612

# The outline from OpenStreetMap way 27332047, in (along, out).
OUTLINE = [(0, 0), (24.4, -0.1), (40.3, -0.1), (40.3, 6.5), (46.9, 6.5), (47.0, 14.7), (41.9, 14.7), (42.0, 30.1),
           (0.1, 30.3), (0, 4.0)]
MAIN = [(0, 0), (40.3, 0), (40.3, 14.7), (42.0, 14.7), (42.0, 30.1), (0.1, 30.3)]
GLASS = [(0.4, 0.8), (39.5, 0.8), (39.5, 14.7), (41.2, 14.7), (41.2, 30.1), (0.4, 30.3)]

SOFFIT, WHITE, DARK = 5.7, 11.6, 14.6


def draw(h):
    s = h.site(294, LAT, LON)
    part = h.part
    # The tower's plan: straight towards the building, a half circle on the outer side.
    r, mid = 4.1, 10.6
    tower = [(41.6, mid - r), (42.9, mid - r)]
    tower += [(42.9 + r * math.sin(math.radians(t)), mid - r * math.cos(math.radians(t))) for t in range(10, 180, 10)]
    tower += [(42.9, mid + r), (41.6, mid + r)]
    p = [
        part(s.ring(GLASS), 0, SOFFIT),                     # ground floor, set back under the white box
        part(s.ring(MAIN), SOFFIT, WHITE),                  # the white box
        part(s.box(0.5, 21.0, 0.5, 29.0), WHITE, DARK),     # the dark box on the east half
        part(s.box(8.0, 20.5, 5.0, 28.0), DARK, 15.6),      # its higher middle
        part(s.ring(tower), 0, WHITE),                      # the rounded stair tower
        part(s.box(39.5, 41.6, 8.5, 14.0), 0, 11.2),        # the glazed link
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        # Seen from the south-west, with the tower at the left.
        'v': 50,
        'g': [
            '......#####',
            '......#####',
            '.##.#######',
            '###.#######',
            '###.#...#.#',
            '###.#######',
            '###.#######',
            '###..#.#.#.',
            '###..#.#.#.',
            '###..#.#.#.',
        ],
    }
