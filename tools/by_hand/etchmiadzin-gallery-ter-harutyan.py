"""Etchmiadzin Gallery (Khoren Ter-Harutyan Museum), Vagharshapat: one long hall of red tuff under a pitched roof,
its gable end with a pediment, three blind arches and an arched door turned to Araratyan Street.

The plan is OpenStreetMap's (way 386341281, "Khoren Ter-Harutyunyan Museum", 3 Araratyan Street): 28.6 m long and
about 14 m wide. Esri's aerial picture shows the same long red roof with one ridge down its length. The front is
the photograph on the museum's own page (ejmiatsin-gallery.mus.am): the gable end, two storeys, low garden walls
either side. No height is published. The eaves (9.3 m) and the ridge (12 m) are read from that photograph against
the mapped 14 m width of the front; good to about 1 m. That the photographed end is the west one, towards the
street, is taken from the entrance path in the aerial picture.

`along` runs east, `out` runs south; zero is the pin.
"""


def draw(h):
    s = h.site(90, 40.162075, 44.294588888)
    ring = s.ring([(-21.0, -6.3), (-18.7, 7.6), (9.5, 2.8), (7.2, -11.0)])
    return {
        'o': [ring],
        'p': [h.part(ring, 0, 12.0, 2.7, 'gabled')],
        'v': 80,
        'g': [
            '.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '#.#.###.#.#',
            '#...#.#...#',
        ],
    }
