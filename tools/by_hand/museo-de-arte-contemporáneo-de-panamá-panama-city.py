"""Museo de Arte Contemporáneo de Panamá (MAC Panamá), Calle San Blas at Avenida de los Mártires, Ancón, Panama City.

The museum occupies the former Masonic temple of Ancón, a neocolonial hall in the old Canal Zone. Spanish Wikipedia
gives 1939 and the architects James C. Wright and Gustav Schay; the museum's own accounts are vaguer about the date.
Panarte bought the building and remodelled it as a museum in 1983. It is a tall two-storey whitewashed hall under a
red-tiled gabled roof, with a small louvred cupola on the ridge, and a single-storey arcade under tiled lean-to roofs
running round its foot. A small hipped porch roof marks the entrance on the long side.

Sources: OpenStreetMap way 387006640, "Museo de Arte Contemporaneo" (tourism=museum, wikidata Q20024732, two levels,
gabled roof, from a 2015 ground survey), a plain box 34.6 m east-west by 22.2 m north-south, set square to the
compass. Its east end stands about 6 m from Avenida de los Mártires. That box is kept as the outline and taken to
include the arcade. Photographs seen: Wikimedia Commons "Museo de Arte Contemporáneo de Panamá.jpg" (the long side
with the porch, the gable end at left) and "El Museo de Arte Contemporáneo.jpg" (a corner with the arcade roof and
the cupola). Wikipedia's coordinates (8.96092, -79.54304) fall on the same building. Nothing about its size is
published apart from the footprint. Estimated from the photographs, scaled by the arcade's doors: hall 30.6 by
14.2 m, eaves 9.4 m, ridge 13 m; arcade 4 m deep, 3.4 to 4.6 m high; cupola about 2.4 m square, top at 15.6 m.
Which long side the photograph shows is not certain. It is taken here to be the north side, facing the service road,
with the gable at left being the east end on the avenue.

Frame: h.site(89.3) at the middle of the mapped box: `along` runs east (the long axis), `out` runs south, in metres.
"""

LAT, LON = 8.9609414, -79.5430394
B = 89.3


def draw(h):
    s = h.site(B, LAT, LON)
    part = h.part
    p = []
    # the hall: tall gabled block, ridge east-west
    p.append(part(s.box(-15.3, 15.3, -7.1, 7.1), 0, 13.0, 3.6, 'gabled'))
    # the arcade round its foot, tiled lean-to roofs falling outward
    arc = [((-17.3, 17.3, -11.1, -7.1), (B - 90) % 360),   # north
           ((-17.3, 17.3, 7.1, 11.1), (B + 90) % 360),     # south
           ((-17.3, -15.3, -7.1, 7.1), (B + 180) % 360),   # west
           ((15.3, 17.3, -7.1, 7.1), B)]                   # east
    for (a0, a1, o0, o1), falls in arc:
        p.append([[s.box(a0, a1, o0, o1)], 0, 4.6, 1.2, 'skillion', round(falls, 1), 0])
    # entrance porch on the north side, a little higher, hipped
    p.append(part(s.box(1.5, 8.5, -11.1, -6.6), 0, 5.6, 1.6, 'hipped'))
    # louvred cupola on the ridge
    p.append(part(s.box(-1.2, 1.2, -1.2, 1.2), 11.8, 15.6, 1.0, 'pyramidal'))
    return {
        'o': [s.box(-17.3, 17.3, -11.1, 11.1)],
        'p': p,
        'v': 180,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#.......#.',
            '.#.......#.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
