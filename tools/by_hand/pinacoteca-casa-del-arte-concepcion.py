"""Casa del Arte (Pinacoteca), Universidad de Concepcion, at the corner of Chacabuco and Larenas on Plaza Peru.

Two buildings in one: towards the square a windowless stone-clad block of the 1960s, bent in plan, its walls leaning in
as they rise and overhanging a glazed ground floor; behind it, towards the campus, the bent wing of an older building
with arched windows and a slope of glass above its cornice. Opened in 1965 (Memoria Chilena).
Sources: OpenStreetMap's outline (way 105821369); Esri World Imagery (every plan line, moved 5.6 m west to agree with
that outline); photographs of the front from Plaza Peru (Memoria Chilena MC0002929; Flickr) and of the seam between the
two buildings (Wikimedia Commons, "Vista lateral de la casa del arte"). No height is published: the front block (soffit
4.2 m, top 10.5 m) is estimated from its doors, the older wing (cornice 12.6 m, top 16 m) from the two photographs.
The small building with a folded white roof at the south end, joined to it in the outline, was seen only from above; its
height is a guess.
`along` runs north and `out` runs east. The front faces west-north-west.
"""


def draw(h):
    s = h.site(0, -36.8275, -73.0393)
    part = h.part

    def P(*pts):      # points read off the aerial picture (0.087 m to a pixel, centre 483, 483)
        return [((483 - y) * 0.08696 + 0.8, (x - 483) * 0.08696 - 5.6) for x, y in pts]

    def slope(pts, base, top, roof, d):
        return [[s.ring(P(*pts))], base, top, roof, 'skillion', d, 0]

    def block(d):     # the front block, its street walls drawn in by d pixels
        return P((412 + d * .9, 87 + d), (570 - d * .3, 10 + d), (650, 106), (618, 123), (490, 165), (420, 395), (470, 470),
                 (475, 562 - d), (410 + d * .6, 594 - d), (304 + d, 378 - d * .1))
    A, B, C, D = (618, 123), (615, 210), (548, 432), (472, 472)              # the older wing's inner edge
    R0, R1, R2, R3 = (650, 106), (703, 195), (612, 496), (522, 545)          # its ridge
    O0, O1, O2, O3 = (735, 78), (788, 190), (683, 540), (565, 598)           # its outer wall
    p = [
        # the front block: terrace, glazed ground floor set back, three rising steps of the leaning wall
        part(s.ring(block(-14)), 0, 1.0),
        part(s.ring(block(32)), 0, 4.2),
        part(s.ring(block(0)), 4.2, 6.4),
        part(s.ring(block(6)), 6.4, 8.5),
        part(s.ring(block(12)), 8.5, 10.5),
        # the white roof in the middle
        part(s.ring(P((490, 165), (565, 140), (615, 210), (548, 432), (470, 470), (420, 395))), 0, 11.6, 0.9, 'hipped'),
        # the older wing: walls to the cornice
        part(s.ring(P(A, O0, O1, O2, O3, D, C, B)), 0, 12.6),
        # its roof, falling inwards from the ridge, and the slope of glass outside
        slope((A, R0, R1, B), 12.6, 16.0, 3.0, 220),
        slope((B, R1, R2, C), 12.6, 16.0, 3.0, 287),
        slope((C, R2, R3, D), 12.6, 16.0, 3.0, 332),
        slope((R0, O0, O1, R1), 12.6, 16.0, 3.2, 62),
        slope((R1, O1, O2, R2), 12.6, 16.0, 3.2, 107),
        slope((R2, O2, O3, R3), 12.6, 16.0, 3.2, 154),
        # the folded white roof at the south end
        part(s.ring(P((497, 655), (557, 657), (567, 600), (475, 562))), 0, 3.6),
        part(s.ring(P((455, 647), (497, 655), (557, 657), (625, 670), (615, 735), (649, 742), (636, 822), (606, 816), (591, 899),
                      (523, 888), (536, 820), (477, 809), (487, 732), (438, 720))), 0, 4.2),
    ]
    # square piers under the overhang on the front
    for x, y in ((392, 160), (362, 243), (332, 325), (340, 425), (378, 505)):
        a, o = P((x, y))[0]
        p.append(part(s.box(a - .6, a + .6, o - .6, o + .6), 0, 4.8))
    o = [s.ring(P((412, 87), (570, 10), (650, 106), O0, O1, O2, O3, (557, 657), (625, 670), (615, 735), (649, 742), (636, 822),
                  (606, 816), (591, 899), (523, 888), (536, 820), (477, 809), (487, 732), (438, 720), (455, 647), (497, 655),
                  (475, 562), (410, 594), (304, 378)))]
    g = ['...........',
         '..#######..',
         '.#########.',
         '.#########.',
         '###########',
         '###########',
         '###########',
         '..#.#.#.#..',
         '..#.#.#.#..',
         '###########']
    return {'o': o, 'p': p, 'v': 110, 'g': g}
