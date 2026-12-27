"""Marubi National Museum of Photography, Shkodër: an old stone house on the main street and a new building behind it.

The house has five arched doors under five shuttered windows and a tiled roof with one dormer. Casanova + Hernandez
restored it and added, behind, a stair and corridor, a small court walled in gridded glass, and an archive block with a
lower store at the back (ArchDaily).

Measured: the position, the bearing and the street front from OpenStreetMap; the depth of each part, the court and all
heights (eaves 8.6 m, ridge 11.9 m) from the architects' plans and sections on ArchDaily, scaled so that the court falls
where Esri's aerial picture shows it. Seen in photographs: the street front (Flickr, ArchDaily) and the court.
The mapped outline is wrong at the back: it takes in ground to the west and stops 13 m short; the architects' site plan
is followed instead. Estimated: that scale, to about half a metre, and the size of the dormer.

`along` runs with the street, from the north-east end of the front to the south-west end; `out` runs north-west, away
from the street, so the front stands at -24.1.
"""


def draw(h):
    s = h.site(234.7, 42.0687216, 19.5155787)
    part = h.part

    p = [
        part(s.box(-1.5, 13.8, -24.1, -10.6), 0, 11.9, 3.3, 'half-hipped'),                 # the old house
        [[s.box(5.3, 6.9, -22.6, -19.6)], 8.8, 11.2, 0.8, 'gabled', 234.7, 0],              # its dormer
        part(s.box(-1.5, 13.8, -10.6, -6.7), 0, 7.8),                                       # stair and corridor
        part(s.box(6.9, 13.8, -6.7, 0.8), 0, 7.8),                                          # rooms beside the court
        part(s.box(-1.5, -1.1, -6.7, 0.8), 0, 7.8),                                         # the court's outer wall
        [[s.box(-1.5, 13.8, 0.8, 7.5)], 0, 8.6, 0.9, 'skillion', 144.7, 0],                 # the archive, roof falling to the court
        part(s.box(-1.5, 13.8, 7.5, 12.9), 0, 4.6),                                         # the lower store at the back
    ]
    ring = s.ring([(-1.5, -24.1), (13.8, -24.1), (13.8, 12.9), (-1.5, 12.9)])
    # Its mark: the roof with its dormer, five windows over five arched doors.
    mark = ['.....#.....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the street.
    return {'o': [ring], 'p': p, 'v': 325, 'g': mark}
