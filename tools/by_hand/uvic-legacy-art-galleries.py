"""University of Victoria Legacy Art Galleries: Legacy Art Gallery Downtown, 630 Yates Street at Broad Street,
Victoria, British Columbia. A former bank branch on the north-west corner of Yates and Broad, left to the university
by Michael Williams and opened as its downtown gallery in 2007.

One tall storey, white rendered walls on a dark base, a flat roof behind a level parapet, and a cut corner at the
crossing that holds the door under a carved panel. Sources: OpenStreetMap way 95035836 (used as the outline; about
15.5 m on Yates by 30 m on Broad, next to 622 Yates), and photographs of the corner with the sign LEGACY ART GALLERY
630 YATES STREET over the door (uvic.ca/legacygalleries visit page, legacy.uvic.ca, sidewalkingvictoria.com).

Published: none of the dimensions. From the mapped outline: the plan. Read from the photographs against the double
door (about 2.1 m to its head): the parapet 7.6 m, the cut corner about 4 m wide. The outline maps a square corner;
the cut is drawn from the photographs.

`along` runs east and `out` south from the record's pin, which lies in Broad Street about 15 m east of the building;
the building stands at 48.42668, -123.36639.
"""


def draw(h):
    s = h.site(90)
    ring = s.ring([(-30.5, 10.8), (-26.8, -13.0), (-26.0, -18.3), (-10.9, -16.0), (-14.94, 10.14), (-18.37, 12.65)])
    g = [
        '...........',
        '...........',
        '###########',
        '#...###...#',
        '#.#.#.#.#.#',
        '#.#.###.#.#',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###.#.#.###',
        '###########',
    ]
    return {'o': [ring], 'p': [h.part(ring, 0, 7.6)], 'v': 322, 'g': g}
