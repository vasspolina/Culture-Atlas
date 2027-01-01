"""South Pacific WWII Museum, Unity Park, Luganville: the "mini-museum" and project office opened in 2017, a one-storey
timber house painted dark green with a white army star, under a low hipped metal roof with a porch on posts at the door.
The large museum planned for the river bank beside it is not built and is not drawn.

Sources: photographs with the museum's sign and flags in front of the house (vintageaviationnews.com, travel2unlimited.com,
the museum's Wikipedia article, through image search); OpenStreetMap's outline (way 342778779), which Esri's aerial
photograph confirms as the square grey roof at the pin. Read from the photographs: one storey, eaves about 2.7 m (a door and
a little more), the roof rising about 1.8 m. Estimated: how far the roof overhangs the walls (0.7 m).

Frame: h.site(90, -15.5155701, 167.1732364): `along` runs east, `out` runs south, in metres. The house stands turned 19
degrees; its door side faces the track on the east.
"""


def draw(h):
    s = h.site(90, -15.5155701, 167.1732364)
    P = h.part
    roof = [(3.8, -5.0), (-9.3, -9.5), (-14.3, 5.1), (-1.2, 9.6)]
    p = [
        P(s.ring(s.inset(roof, 0.7)), 0, 2.7),
        P(s.ring(roof), 2.7, 4.5, 1.8, 'hipped'),
    ]
    return {
        'o': [s.ring(roof)],
        'p': p,
        'v': 289,
        'g': [
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###########',
        ],
    }
