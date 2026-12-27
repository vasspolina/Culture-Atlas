"""Isfahan Museum of Contemporary Art, Ostandari Street: the northern of two courtyard houses side by side on the old
palace ground, once the governor's office. White one-storey wings stand round a long garden with a pool; the west
wing, with its great window over a tiled plinth, faces the gate. The gate is a small open forecourt on the street with
three tiled niches. The southern house is the Museum of Decorative Arts and is not drawn.

Sources: OpenStreetMap relation 5725270 (outline and court); photographs of the west wing and the north arcade from the
gate, and of the gate from the street (Flickr 13852226823, 42857900862, 49573308763; beytoote.com); Esri World Imagery.

Measured: the plan from the map; the gate's forecourt, the corner block with its small dome, the pool and the rooflight
from the satellite view. The west wing's 8.3 m is scaled from the court's mapped width of 29.4 m in a photograph taken
square to it. Estimated: the other wings (7.5 to 8.3 m) and the dome. The south side of the court is a wall against the
neighbour; its height is a guess. The outer walls to the north and west are seen only from above.

`along` runs north up the court (bearing 344.5), `out` runs east to the street, both from the record's first pin.
"""


def draw(h):
    s = h.site(344.5, 32.657109, 51.674127)
    part = h.part
    west = s.box(-16.0, 18.7, -30.4, -8.8)
    north = s.ring([(16.2, -15.1), (27.5, -15.1), (27.5, 31.5), (16.2, 31.5)])
    corner = s.box(16.2, 27.5, 31.5, 41.0)
    # the street wing, cut open at the gate
    east_n = s.ring([(16.2, 32.4), (16.2, 41.0), (7.6, 40.8), (5.0, 36.0), (5.0, 32.4)])
    east_s = s.ring([(-16.0, 32.4), (-16.0, 40.2), (-4.8, 40.4), (-0.8, 36.0), (-0.8, 32.4)])
    gate = s.box(-0.8, 5.0, 32.4, 36.0)
    south = s.box(-16.0, -15.2, -8.8, 32.4)
    p = [
        part(west, 0, 8.0),
        part(s.box(-16.0, 18.7, -9.4, -8.6), 8.0, 8.3),           # parapet to the court
        part(s.box(-3.8, 7.0, -8.8, -8.4), 0, 2.9),               # tiled plinth under the great window
        part(s.box(-8.9, -8.4, -8.8, -8.5), 0, 8.3),              # pilasters that frame the middle
        part(s.box(11.4, 11.9, -8.8, -8.5), 0, 8.3),
        part(north, 0, 7.6),
        part(s.box(16.0, 16.8, -8.8, 31.5), 7.6, 7.9),
        part(s.box(21.0, 26.0, 7.2, 16.6), 7.6, 8.3),             # rooflight
        part(corner, 0, 8.3),
        part(s.circle(21.6, 36.4, 1.6, 16), 8.3, 9.4, 0.8, 'dome'),
        part(east_n, 0, 7.5),
        part(east_s, 0, 7.5),
        part(s.box(-0.8, 5.0, 32.4, 34.6), 0, 7.5),               # the gate's back wall, round the niche
        part(s.box(-0.8, 0.4, 34.6, 36.0), 0, 7.5),
        part(s.box(3.8, 5.0, 34.6, 36.0), 0, 7.5),
        part(s.box(0.4, 3.8, 34.6, 36.0), 5.2, 7.5),
        part(south, 0, 6.0),
        part(s.box(-1.0, 4.0, 7.0, 19.0), 0, 0.6),                # the pool
    ]
    return {
        'o': [west, north, corner, east_n, east_s, gate],
        'p': p,
        'v': 255,
        'g': [
            '###########',
            '#.........#',
            '###.###.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '###########',
            '...........',
            '..#######..',
        ],
    }
