"""Malmö Konsthall, Sankt Johannesgatan 7, Malmö (Klas Anshelm, opened 22 March 1975; Kasper Salin Prize 1974;
the 1994 link "Mellanrummet" by Jan Holmgren, White Arkitekter, joining it to Hantverkshuset, a brick building of 1915).

Sources: OpenStreetMap way 28482240 (Malmö konsthall, wikidata Q633078) and its parts 264281934 (the hall),
264281946 (the small east annex), 264281948 (Mellanrummet) and 264281935 (Hantverkshuset), all outlines kept as
mapped; the museum's architecture page (a low, single-storey "concrete box", about 550 roof lanterns, one large roof
lantern with north-facing windows); Swedish Wikipedia (2,000 m2 of exhibition space); Wikimedia Commons photographs
"Malmö Konsthall.jpg" (the glazed west front and the concrete south wall with the entrance canopy, the metal-clad
lantern above) and "Hantverkshuset, Malmö Konsthall.jpg" (the brick range with its two stepped-gable wings facing
the square); Esri aerial imagery (the rows of skylights across the roof, the big lantern near the middle).
Published: one storey, about 550 skylights, the lantern's north glazing. Estimated from the photographs and the
aerial: the hall's walls at 6 m, the lantern 46 by 14 m rising to 10 m, the skylight rows as ten north-lit ridges
0.7 m high, Mellanrummet at 5 m, Hantverkshuset's eaves at 12 m, its ridge at 18 m, its stepped gables to 20 m.

`along` runs east-southeast (bearing 103) down the hall's north wall from its northwest corner; `out` runs to its
right, south: the north wall is at out = 0, the hall's south wall at about out = 35, Mellanrummet and Hantverkshuset
beyond it. Hantverkshuset has its own frame `r` (bearing 115, along its range, out toward the square).
"""


def draw(h):
    f = h.site(102.9, 55.5956104, 12.9986835)
    r = h.site(114.7, 55.5952159, 12.9990598)
    part = h.part
    p = []

    def osm(pts):
        q = [[round(x, 7), round(y, 7)] for x, y in pts]
        return q + [q[0]]

    def skillion(ring, base, top, roof, facing):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = facing
        return q

    hall = osm([(12.9986835, 55.5956104), (12.9998376, 55.5954608), (12.9998338, 55.5954494), (12.9997819, 55.5953155),
                (12.9997312, 55.5951924), (12.9995374, 55.595216), (12.99917, 55.5952639), (12.9991649, 55.5952474),
                (12.9990357, 55.5952632), (12.998952, 55.5952747), (12.9989584, 55.5952912), (12.9989419, 55.5952919),
                (12.9988292, 55.595274), (12.9988076, 55.5953119), (12.9985669, 55.5953413)])
    annex = osm([(12.9998338, 55.5954494), (12.9999086, 55.5954401), (12.9998845, 55.5953742), (12.9999136, 55.5953713),
                 (12.9999048, 55.5953413), (12.9997819, 55.5953155)])
    link = osm([(12.998967, 55.5951806), (12.9990154, 55.5951687), (12.9990598, 55.5952159), (12.9994918, 55.5951036),
                (12.9995374, 55.595216), (12.99917, 55.5952639), (12.9991649, 55.5952474), (12.9990357, 55.5952632)])
    craft = osm([(12.9988912, 55.5950893), (12.998967, 55.5951806), (12.9990154, 55.5951687), (12.9990598, 55.5952159),
                 (12.9994918, 55.5951036), (12.9996691, 55.5950564), (12.9996248, 55.5950041), (12.9995678, 55.5950184),
                 (12.9994943, 55.5949289), (12.9993638, 55.5949626), (12.9994069, 55.595012), (12.9992775, 55.5950459),
                 (12.9992734, 55.59504), (12.9991816, 55.5950635), (12.9991863, 55.5950688), (12.999061, 55.5951015),
                 (12.9990167, 55.5950521)])

    # Anshelm's hall: the low concrete box, glazed on the west, flat-roofed.
    p.append(part(hall, 0, 6.0))
    p.append(part(annex, 0, 4.0))
    # The rows of small roof lanterns, all lit from the north: drawn as low north-lit ridges (sawtooth).
    south = 192.9
    for o in (1.5, 3.3, 5.1, 6.9):
        p.append(skillion(f.box(3, 70, o, o + 1.1), 6.0, 6.7, 0.7, south))
    for o in (24.5, 26.3, 28.1, 29.9, 31.7):
        p.append(skillion(f.box(3, 69, o, o + 1.1), 6.0, 6.7, 0.7, south))
    # The big lantern near the middle: a tall glazed north face, a long metal slope down to the south.
    p.append(skillion(f.box(13, 59, 9, 23), 6.0, 10.0, 2.5, south))

    # Mellanrummet (1994): the low entrance, café and auditorium between the hall and the brick house.
    p.append(part(link, 0, 5.0))

    # Hantverkshuset (1915): three storeys of brick under a tiled roof, two stepped-gable wings toward the square.
    p.append(part(craft, 0, 12.0))
    p.append(part(r.box(-0.3, 42.2, 0, 11.5), 12.0, 18.0, 6.0, 'gabled'))
    for a0, a1 in ((-3.7, 5.3), (29.2, 38.2)):
        p.append(part(r.box(a0, a1, 6.0, 17.6), 12.0, 18.5, 6.5, 'gabled'))
        w = a1 - a0
        for i, (z0, z1) in enumerate(((12.0, 15.0), (15.0, 17.5), (17.5, 19.2), (19.2, 20.2))):
            c = 0.5 + i * w * 0.14
            p.append(part(r.box(a0 + c, a1 - c, 17.0, 17.6), z0, z1))

    o = [hall, annex, link, craft]
    # Its mark: the long low glazed box with the lantern riding on its roof.
    mark = ['...........',
            '...........',
            '...#####...',
            '..#....##..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the square to the west: the glazed west front, the lantern above, Hantverkshuset to the right.
    return {'o': o, 'p': p, 'v': 75, 'g': mark}
