"""Rollins Museum of Art (formerly the Cornell Fine Arts Museum), 1000 Holt Avenue, Rollins College, Winter Park, Florida.

A low flat-roofed gallery block with a tiled arcade front, a square entrance tower at one end of the front and a small
round tower at the other. A tiled lean-to roof runs back from the entrance tower, with a lower flat wing and a small
hipped porch behind it on the lake side. The college is building a new museum downtown, due in 2028.

Sources: the 2018 laser survey of peninsular Florida (USGS 3DEP): every height and wall line, above the drive in front
(23.7 m above sea), moved 0.8 m to sit on the map. OpenStreetMap way 538094873 agrees to about 1 m but lacks the round
tower. Esri aerial; photographs of the front from both ends (Rollins College, artgeek.io, Alamy).
Measured: entrance tower 10.9 with eaves at 10.3, round tower 8.1, gallery block 5.8, arcade ridge 6.0, lean-to 6.4
falling to 4.6, north wing 4.4, porch 4.4.
Estimated: the eaves of the round tower (7.4), from the photographs; the west end of the north wing, which trees hide from
the survey, follows the map.
Left out: the terraces and steps, roof machinery.

`along` runs from the front to the lake (bearing 117), `out` runs from the entrance tower to the round tower.
"""


def draw(h):
    s = h.site(117, 28.592206, -81.346196)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, roof, shape))

    # gallery block, and the tiled roof along its arcade front
    box(-11, 6.9, -0.3, 23.7, 5.8)
    box(6.9, 14.8, 3.9, 23.7, 5.8)
    box(-15.4, -11, 5.8, 23.7, 6.0, 0.6, 'gabled')
    # entrance tower and the tiled roof behind it
    box(-16.7, -11, 0.4, 6.0, 10.9, 0.6, 'pyramidal')
    box(-11, -7, 1, 5.7, 7.4, 0.5, 'hipped')
    # round tower
    p.append(h.part(s.circle(-13.4, 25.1, 2.2, 24), 0, 8.1, 0.7, 'cone'))
    # lean-to roof, falling away from the gallery block
    q = h.part(s.box(-11.7, 6.9, -5.6, -0.3), 0, 6.4, 1.8, 'skillion')
    q[5] = 27
    p.append(q)
    # lower wing behind, its two corner rooms and porch
    box(-11.7, 14.6, -13.1, -5.6, 4.4)
    box(6.9, 14.6, -5.6, 3.9, 4.4)
    box(-11.7, -7.6, -13.1, -10, 5.5)
    box(11.3, 14.6, -13.1, -9.8, 5.5)
    box(-4.9, 4.1, -16.7, -13.1, 4.4, 0.8, 'hipped')
    o = [(-11.7, -13.1), (-4.9, -13.1), (-4.9, -16.7), (4.1, -16.7), (4.1, -13.1), (14.6, -13.1), (14.6, 3.9), (14.8, 3.9), (14.8, 23.7), (-11.7, 23.7),
         (-11.2, 25.1), (-12.3, 27), (-14.5, 27), (-15.6, 25.1), (-15.4, 23.7), (-15.4, 6), (-16.7, 6), (-16.7, 0.4), (-11.7, 0.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 105, 'g': [
        '.####......',
        '.#..#......',
        '.####...###',
        '.####...#.#',
        '###########',
        '###########',
        '##.##.#.#.#',
        '##.##.#.#.#']}
