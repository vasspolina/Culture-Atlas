"""Glenbow, 130 9 Avenue SE, Calgary (the building being renamed JR Shaw Place).

The record is a museum organisation; by the organisation rule it is drawn as the building it occupies and is
reopening in: the Glenbow building, built by the Government of Alberta and opened 22 September 1976 (Dale Chandler
Kennedy Partnership, with the Calgary Convention Centre, to which it is joined on the west). It fills the block from
9 Avenue SE (south) to Stephen Avenue (north), with 1 Street SE on the east; its entrance and best-known corner are
at Stephen Avenue and 1 Street SE. A box of pale precast concrete panels: a recessed ground storey under the upper
floors, a dark louvred band, recessed windows under the roof, and a taller pylon at the north-east corner.
The DIALOG renovation (closed since 2021, reopening 2027) reclads and refits the building; no new volume is drawn.

Sources: OpenStreetMap way 207829988 ('Glenbow Museum', addr 130 9 Avenue SE, wikidata Q1530896), taken as right
(its east and north sides meet 1 Street SE and Stephen Avenue, the convention centre South Building adjoins it on
the west); the Commons photograph "Glenbow NE corner.jpg" (the north and east faces from the corner).
Published: eight storeys and 23,225 m2 (Wikipedia); 43 m and nine storeys for the renovated building (SkyriseCities
forum title), taken here as the top of the corner pylon. Estimated from the photograph: the main roof at 38 m, the
recessed ground storey 6.5 m high and set back about 3 m on the north and east, the pylon about 9 m square.
The 11 m strip on the west side (mapped as part of the building) is drawn at full height; no view of it was seen.

`along` runs east along Stephen Avenue (bearing 92.7) from the north-west corner; `out` runs south towards
9 Avenue SE (78 m). The camera stands at the north-east corner looking south-west, v = 225.
"""


def draw(h):
    s = h.site(92.7, 51.0453967, -114.0614868)
    W, D, top = 46.0, 78.1, 38.0
    outline = s.ring([(0, 0), (45.9, 0), (46.6, 48.4), (46.9, 78.1), (0.2, 78.2), (0, 74.1), (1.2, 73.6),
                      (2.4, 72.9), (2.3, 70.9), (0.6, 69.4), (-11.3, 69.2), (-11.4, 9.1), (0.6, 9.1),
                      (2.2, 7.4), (2.1, 4.8), (0, 4.7)])
    p = [
        # recessed ground storey under the upper floors (set back on Stephen Avenue and 1 Street SE)
        h.part(s.ring([(0, 3), (43.6, 3), (43.9, 78.1), (0.2, 78.2), (0.1, 69.3), (-11.4, 69.2), (-11.4, 9.1), (0, 9.1)]), 0, 6.5),
        # the upper floors, over the full mapped block
        h.part(outline, 6.5, top - 4.0),
        # top storey behind the recessed windows, a little in from the faces
        h.part(s.ring([(0, 0.8), (45.1, 0.8), (45.9, 78.1), (0.2, 78.2), (0.1, 69.3), (-11.4, 69.2), (-11.4, 9.1), (0, 9.1)]),
               top - 4.0, top - 0.6),
        # parapet line of the main roof
        h.part(outline, top - 0.6, top),
        # the pylon at the north-east corner, full height from the street
        h.part(s.box(36.9, 46.4, -0.4, 9.5), 0, 43.0),
    ]
    g = [
        '.......##..',
        '######.##..',
        '#.#.#.###..',
        '######.##..',
        '#.....###..',
        '######.####',
        '#.....###.#',
        '######.####',
        '#.....###.#',
        '#.#.#.###.#',
        '#.#.#.###.#',
    ]
    return {'o': [outline], 'p': p, 'v': 225, 'g': g}
