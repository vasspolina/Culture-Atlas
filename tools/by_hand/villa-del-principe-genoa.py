"""Villa del Principe, Genoa, the palace of Andrea Doria (site bought in 1521, works to about 1533, say the pages read): a long range of two storeys
between the street and the garden, with an open gallery along the garden side and two arcaded arms reaching out over a terrace.

Measured, from the City of Genoa's survey (building volumes and 1:1,000 map) and the Liguria region's map: every wall line; the garden's foot 10.5 m
above sea, terraces 13.8, flat roofs of the galleries, the arms and the long east wing 20.6, west pavilion's terrace 21.3, eaves of the main range 27.25.
So 3.3, 10.1, 10.8 and 16.8 m above the garden. The street behind lies 1 to 4 m higher than the garden.
From a photograph of the garden front, by a rough camera fit on those levels (it puts the measured eaves 0.5 m too high): the main ridge about 21 m. The city's 10 cm aerial shows the hips and the lower ridge of
the link to the west pavilion (their heights are estimated). Estimated: the size of the piers; the arches are drawn as openings with flat heads.
The east wing takes the region's level: the city's survey has it in one volume with the main range at 27.2, but the photograph from the south shows it
lower. Whether the museum uses it was not found. Left out: balustrades, the stair to the
garden, fountains, chimneys.

`along` runs east-north-east (bearing 66), `out` south-south-east to the garden.
"""


def draw(h):
    s = h.site(66, 44.41625, 8.91725)
    r, b, part = s.ring, s.box, h.part
    T, G, L, E = 3.3, 8.0, 10.1, 16.8
    n = lambda a: .2 - .0777 * (a + 25.4) if a < 24.8 else -3.7 - .1743 * (a - 24.8)      # street wall
    g = lambda a: 12.6 - .0775 * (a + 25.4)                                                # garden wall
    ps = [
        part(r([(-25.4, n(-25.4)), (24.8, n(24.8)), (24.8, g(24.8)), (-25.4, g(-25.4))]), 0, E),
        part(r([(24.8, n(24.8)), (71.8, n(71.8)), (74, 4.9), (24.8, g(24.8))]), 0, E),
        part(r([(-48.3, 1.9), (-25.4, .2), (-25.4, 7.8), (-48.3, 9.4)]), 0, E),
        part(r([(-59.7, 2.8), (-47.2, 1.9), (-48.8, 16.2), (-60.4, 17.1)]), 0, E),
        part(r([(-60.4, 17.1), (-48.8, 16.2), (-49.7, 26.6), (-62, 25.6)]), 0, 10.8),
        # roofs: two lengths of gable with a hip lapped in at each end
        part(r([(-19, n(-19)), (24.8, n(24.8)), (24.8, g(24.8)), (-19, g(-19))]), E, 21, 4.2, 'gabled'),
        part(r([(24.8, n(24.8)), (65, n(65)), (65, g(65)), (24.8, g(24.8))]), E, 21, 4.2, 'gabled'),
        part(r([(-25.4, n(-25.4)), (0, n(0)), (0, g(0)), (-25.4, g(-25.4))]), E, 21, 4.2, 'hipped'),
        part(r([(44, n(44)), (71.8, n(71.8)), (74, 4.9), (44, g(44))]), E, 21, 4.2, 'hipped'),
        part(r([(-50, 2.1), (-22, 0), (-22, 7.6), (-50, 9.5)]), E, 19.4, 2.6, 'gabled'),
        part(r([(-59.7, 2.8), (-47.2, 1.9), (-48.8, 16.2), (-60.4, 17.1)]), E, 20.8, 4, 'hipped'),
        part(r([(66.6, 5.4), (76.8, 4.7), (80.5, 35.2), (93, 83.3), (76.6, 121.1), (72.2, 120.6), (72.9, 94.7), (68.2, 34.3), (65.5, 13)]), 0, L),
        # terraces
        part(r([(-48.8, 9.4), (-25.4, 7.8), (-25.4, 12.6), (22.7, 9), (22.7, 31.4), (-49.7, 26.6)]), 0, T),
        part(r([(22.7, 9), (65.2, 5.7), (68.2, 34.3), (22.7, 31.4)]), 0, T + .5),
        # the gallery and the two arms: what lies over the arches
        part(r([(-25.4, g(-25.4)), (66, g(66)), (65.2, 10.2), (-25.4, 17.2)]), G, L),
        part(r([(-12.8, 16.1), (-8.3, 15.8), (-8.9, 29.3), (-13.4, 29)]), G, L),
        part(r([(22.7, 13.6), (27.3, 13.2), (28.3, 31.9), (23.6, 31.4)]), G, L),
    ]
    def pier(a, o, w=.32, d=.32):
        ps.append(part(b(a - w, a + w, o - d, o + d), T, G))
    f = lambda a: 17.2 - .0773 * (a + 25.4) - .4       # front of the gallery
    for a in (-25, -19.2):
        pier(a, f(a), .5, .4)
    for i in range(1, 8):
        a = -8.3 + 31 * i / 8
        pier(a, f(a))
    for i in range(1, 9):
        a = 27.3 + 37.9 * i / 8
        pier(min(a, 64.7), f(a), .6, .4)
    for a0, a1, o0, o1 in ((-12.9, -8.5, 15.9, 28.8), (23, 27.8, 13.4, 31.3)):
        for i in range(5):
            o = o0 + (o1 - o0) * i / 4
            k = -.045 * (o - o0) if a0 < 0 else .05 * (o - o0)
            w = .55 if i == 4 else .32
            pier(a0 + .3 + k, o, w, w)
            pier(a1 - .3 + k, o, w, w)
    return {
        'o': [r([(-59.7, 2.8), (-25.4, .2), (24.8, -3.7), (71.8, -11.9), (74, 4.9), (76.8, 4.7), (80.5, 35.2), (93, 83.3), (76.6, 121.1), (72.2, 120.6),
                 (72.9, 94.7), (68.2, 34.3), (28.3, 31.9), (-13.4, 29), (-49.7, 26.6), (-62, 25.6)])],
        'p': ps,
        'v': 345,
        'g': ['.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '###########'],
    }
