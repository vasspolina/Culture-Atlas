"""Kunsthalle Kosice (Hala umenia), a covered swimming pool turned into exhibition halls, opened in 2013: a two-storey
white block across the front, with a flat roof slab standing out over the entrance, and behind it a long hall under a
round vault, between low wings with planted terraces, ending in a glazed arch towards the open-air pool.

Measured: the outline (OpenStreetMap), the lines of the vault, wings and slab (Esri's aerial picture, less its lean) and
the height of the vault, 12.2 m (the Slovak state building set in EUBUCCO). Five photographs from three sides
(beautifulslovakia.sk, cestovanieslovenskom.sk, kosice2013.sk and others) solved together with the plan give 12.6 +-0.4
for it without being told, and: front block 8.2, roof slab 8.9, entrance storey 3.7, upper terraces 2.8, lower terrace by
the street 1.6, all +-0.4 or better, and the end of the vault behind the front.
Estimated: the box on the crown of the vault (from its breadth in two photographs) and the low aisles beside the vault.

The site falls: the road on the west and the pool behind lie about 2.5 m below the forecourt. Heights are from the
forecourt at the entrance, so those sides look that much lower here than they are.

`along` runs with the front, west to east; `out` runs back from it, towards the pool.
"""


def draw(h):
    s = h.site(64.6, 48.72474, 21.261073)
    part, b = h.part, s.box
    p = [
        # The front block, its projecting entrance storey, and the slab over the middle.
        part(b(-23.4, 22.2, -24.1, -13.0), 0, 8.2),
        part(b(-12.0, 8.6, -26.6, -24.1), 0, 3.7),
        part(b(-10.0, 6.8, -24.1, -20.5), 8.2, 8.5),
        part(b(-10.4, 7.1, -26.2, -20.2), 8.5, 8.9),
        # The hall: a full round vault from the level of the terraces, and the low aisles along it.
        part(b(-11.5, 8.4, -20.8, 24.3), 0, 12.2, 9.4, 'round'),
        part(b(-12.4, -11.0, -10.5, 18.5), 0, 5.4),
        part(b(7.9, 9.6, -10.5, 18.5), 0, 5.4),
        part(b(-5.8, 2.6, -20.0, -16.6), 11.0, 13.0),
        # The wings under the terraces, the lower one by the street, the strip along the pool.
        part(b(-20.2, -11.5, -13.0, 28.4), 0, 2.8),
        part(b(8.4, 19.5, -13.0, 28.4), 0, 2.8),
        part(b(-11.5, 8.4, 24.3, 28.4), 0, 2.8),
        part(b(-27.6, -20.2, -13.0, 24.3), 0, 1.6),
        part(b(-27.6, -20.2, 24.3, 28.4), 0, 2.8),
    ]
    o = s.ring([(-23.4, -24.1), (-12.0, -24.1), (-12.0, -26.6), (8.6, -26.6), (8.6, -24.1), (22.2, -24.1), (22.2, -13.0),
                (19.5, -13.0), (19.5, 28.4), (-27.6, 28.4), (-27.6, -13.0), (-23.4, -13.0)])
    # From the forecourt: the vault over the slab, the long front, the entrance.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.....#.#',
            '###.#.#.###']
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
