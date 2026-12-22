"""Shepparton Art Museum (SAM), 530 Wyndham Street, on Victoria Park Lake (Denton Corker Marshall; competition 2017,
built 2019-21, opened November 2021).

Sources: OpenStreetMap way 905636405 ("The SAM Building", architect Denton Corker Marshall, building:levels 5), whose
outline is drawn from it here; the architects' and builders' descriptions (a five-storey, 5,000 m2 cube; four L-shaped
plates of different heights hung on its four faces; services under a landscaped "art hill"); and John Gollings's
photographs on ArchDaily: from across the lake (north), the north face from the upper ground beside the art hill, the
west face at dusk, and the south and east faces from Wyndham Street.

The outline is a cross: a square core about 28.5 m by 28.5 m with a plate standing proud of each face by about 2.2 m,
the corners left open (the dark slots in the photographs); a narrow strip runs 32 m north to the art hill and its
stairs. Published: five levels, the cube form, the plates. Estimated from the photographs (plate widths scaled from the
outline): plate tops 27.5 to 32 m, the north (pale, lake side) plate the tallest; plate undersides 3 to 6 m, over the
glazed ground floor; the inner roof at 26 m with a glazed rooftop room on its west half; the art-hill strip as a low
4 m mass. `along` runs east along the south face (bearing 79) from its west corner; `out` runs south, so the building
lies at negative `out`.
"""


def draw(h):
    s = h.site(79, -36.3913241, 145.3965907)
    part = h.part
    p = []
    # The core: glazed ground floor under the plates, then the gallery floors, the roof at 26 m.
    p.append(part(s.box(0.3, 28.3, -30.8, -2.7), 0, 26.0))
    # The rooftop room, glazed, on the west half, behind the parapets the plates make.
    p.append(part(s.box(1.5, 14.5, -28.0, -6.0), 26.0, 29.5))
    # The four plates, each a thin slab proud of its face with its foot turned in to the core (the L).
    plates = [
        # (vertical slab ring, foot ring, underside, top)
        (s.box(0.0, 28.4, -33.0, -32.4), s.box(0.0, 28.4, -32.4, -30.8), 6.0, 32.0),   # north, pale, to the lake
        (s.box(30.1, 30.7, -31.1, -2.6), s.box(28.3, 30.1, -31.1, -2.6), 5.0, 30.5),   # east, grey, to Wyndham Street
        (s.box(0.0, 28.6, -0.6, 0.0), s.box(0.0, 28.6, -2.7, -0.6), 4.5, 29.0),        # south, grey
        (s.box(-2.2, -1.6, -31.0, -2.4), s.box(-1.6, 0.3, -31.0, -2.4), 3.0, 27.5),    # west, weathering steel
    ]
    for slab, foot, lo, hi in plates:
        p.append(part(slab, lo, hi))
        p.append(part(foot, lo, lo + 0.8))
    # The strip north to the art hill: back of house under the mound, its stair and the concrete exit box.
    p.append(part(s.ring([(0.1, -33.0), (26.5, -33.4), (26.5, -44.6), (33.2, -46.7), (31.2, -52.2), (22.8, -49.2),
                          (23.1, -56.5), (19.2, -56.5), (19.1, -60.7), (9.5, -60.8), (9.7, -64.6), (0.2, -65.0),
                          (0.1, -59.9), (6.7, -59.3), (6.7, -58.1), (-2.2, -55.7), (-0.7, -50.7), (5.7, -52.5),
                          (5.4, -33.0)]), 0, 4.0))
    o = [s.ring([(0.0, 0.0), (28.6, 0.0), (28.5, -2.5), (30.7, -2.6), (30.8, -31.1), (28.2, -31.1), (28.3, -33.4),
                 (26.5, -33.4), (26.5, -44.6), (33.2, -46.7), (31.2, -52.2), (22.8, -49.2), (23.1, -56.5),
                 (19.2, -56.5), (19.1, -60.7), (9.5, -60.8), (9.7, -64.6), (0.2, -65.0), (0.1, -59.9), (6.7, -59.3),
                 (6.7, -58.1), (-2.2, -55.7), (-0.7, -50.7), (5.7, -52.5), (5.4, -33.0), (0.1, -33.0), (0.0, -31.1),
                 (-2.1, -31.0), (-2.2, -2.4), (0.0, -2.4)])]
    # Its mark: the cube from the lake, the tall pale plate lifted over the glazed ground floor, plates beside it.
    mark = ['.#######...',
            '.#######.#.',
            '.#######.##',
            '.#######.##',
            '.#######.##',
            '.#######.##',
            '.#######.##',
            '.#######.##',
            '...........',
            '.#.#.#.#.##',
            '###########']
    # From the lake: the camera looks south at the north face.
    return {'o': o, 'p': p, 'v': 169, 'g': mark}
