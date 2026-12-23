"""Goldsmiths CCA, in the former Laurie Grove Baths, New Cross, London (baths by Thomas Dinwiddy, 1895 to 1898, Grade II
listed; the galleries made by Assemble in the back-of-house and water-tank end of the baths, opened September 2018).

The baths fill a block between Laurie Grove, to the east, and the courtyard by the Ben Pimlott Building, to the south.
On Laurie Grove stands the red-brick and stone front with its pavilions and steep slate roofs; behind it the long bath
halls run west, pitched roofs with roof lights (the halls are now art studios). The gallery holds the west end: the
boiler house, the laundries and the brick tower that carries the cast-iron water tanks. Its face to the courtyard is
the one it is known by: from west to east the brick chimney, a low gallery with a black cast-iron band and a glazed
clerestory, the new turquoise box clad in corrugated cement board, raised on steel columns over the entrance steps,
and the tank tower with its riveted tank and corrugated roof.

Sources: the record's pin; OpenStreetMap's two outlines (way 72889738, "Laurie Grove Baths Building", and way
1211610974, "Goldsmith CCA"), joined here as the outline; Esri World Imagery at zoom 19, which shows the halls' ridges
and the long roof light of the main hall, and the box's glass top at the south-west; Assemble's competition render
and model and the 2018 photographs of the courtyard face (metalocus.es); two photographs of the Laurie Grove front on
Wikimedia Commons ("New Cross, Laurie Grove Baths - geograph.org.uk - 1786698.jpg", "Deptford Public Baths and
Washhouses.jpg"). Published: the dates, about 1,000 m2 of galleries. Every height is estimated from the photographs
by storeys: box from 4.2 to 11.5 m with its clerestory to 13 m, tank tower 14 m with the tank to 18 m, chimney 25 m,
the halls 8 to 9 m at the eaves and 12 to 14 m at the ridge, the Laurie Grove front 13 to 15 m at the cornice and
about 21 m at the pavilion roofs. The places of the chimney, box and tower along the courtyard face are read from the
render and the photographs, so are good to a few metres.

`along` runs east-north-east (bearing 74), with the south wall of the halls, from the gallery end towards Laurie
Grove; `out` runs south-south-east, towards the Ben Pimlott Building, so the courtyard face is at out = 27 and the
north side at out = -3 to -9. The origin is the pin, which stands on the north edge of the building.
"""


def draw(h):
    s = h.site(74)
    P = h.part

    outline = [[-0.0373288, 51.4751765], [-0.0372857, 51.4751779], [-0.0370748, 51.4751842],
               [-0.0370718, 51.4749634], [-0.0370881, 51.4749585], [-0.0371906, 51.4749383],
               [-0.037714, 51.4748441], [-0.0378144, 51.4748264], [-0.0379148, 51.4748087],
               [-0.0380231, 51.4750062], [-0.0380019, 51.4750257], [-0.0379353, 51.475087],
               [-0.0377864, 51.4751086], [-0.0375806, 51.4751493], [-0.0376021, 51.4751923],
               [-0.0375446, 51.4752054], [-0.0373531, 51.4752471], [-0.0373288, 51.4751765]]

    parts = [
        # the low ranges filling the whole block (slipper baths, laundries, yards roofed over)
        P(outline, 0, 7),
        # gallery end: back of house behind the courtyard face
        P(s.ring([(-24.4, 3.9), (-22.4, 2.2), (-16.1, -3.1), (-6, -2.8), (-6, 19), (-23.6, 19)]), 0, 10),
        # low gallery with the cast-iron band, and its clerestory
        P(s.box(-21, -15, 16, 27), 0, 9.5),
        P(s.box(-20.5, -15.5, 17, 25.5), 9.5, 11),
        # the chimney
        P(s.box(-23.2, -20.8, 20.5, 22.9), 0, 25),
        P(s.box(-23.5, -20.5, 20.2, 23.2), 23.5, 25.6),
        # the turquoise box on columns over the entrance steps, and its glass clerestory
        P(s.box(-15, -7, 18, 27.6), 4.2, 11.5),
        P(s.box(-14.5, -7.5, 18.5, 27), 11.5, 13),
        P(s.box(-15, -14.6, 27.2, 27.6), 0, 4.2),
        P(s.box(-7.4, -7, 27.2, 27.6), 0, 4.2),
        # the tank tower, the cast-iron tank and its corrugated roof
        P(s.box(-6.6, -1, 19, 25.6), 0, 14),
        P(s.ring([(-6.4, 18.4), (-1.2, 18.4), (-0.4, 19.2), (-0.4, 25.8), (-1.2, 26.6), (-6.4, 26.6),
                  (-7.2, 25.8), (-7.2, 19.2)]), 14, 18),
        P(s.ring([(-6.2, 18.8), (-1.4, 18.8), (-0.8, 19.4), (-0.8, 25.6), (-1.4, 26.2), (-6.2, 26.2),
                  (-6.8, 25.6), (-6.8, 19.4)]), 18, 19, 1, 'hipped'),
        # the north bath hall, pitched, with a row of roof lights
        P(s.box(-5.5, 22, -2.8, 8), 0, 12, 4, 'gabled'),
        # the main bath hall, pitched, with the long roof light on its ridge
        P(s.box(-1, 30, 8, 27), 0, 14, 5, 'gabled'),
        P(s.box(3, 29, 16.4, 18.6), 13.6, 14.4),
        # the hall running north-south behind the Laurie Grove front
        P(s.box(20, 30, -9, 12), 0, 13, 4, 'gabled'),
    ]

    # the Laurie Grove front: a strip about 10 m deep along the street, from north to south
    n_out, s_out = (44.3, 2.9), (37.7, 26.6)
    n_in, s_in = (34.7, 0.2), (28.5, 26.9)

    def strip(t0, t1, inset=0.0):
        def lerp(p, q, t):
            return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        a, b = lerp(n_out, s_out, t0), lerp(n_out, s_out, t1)
        c, d = lerp(n_in, s_in, t1), lerp(n_in, s_in, t0)
        if inset:
            cx, cy = (a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4
            a, b, c, d = [(cx + (x - cx) * (1 - inset), cy + (y - cy) * (1 - inset)) for x, y in (a, b, c, d)]
        return s.ring([a, b, c, d])

    parts += [
        P(strip(0.0, 0.3), 0, 20, 5, 'gabled'),          # north pavilion, gabled
        P(strip(0.3, 0.72), 0, 16.5, 3.5, 'hipped'),     # middle range, three storeys
        P(strip(0.72, 1.0), 0, 21, 6, 'pyramidal'),      # south pavilion with the arched entrance
        P(strip(0.04, 0.12, 0.55), 18, 22),              # the tall stack on the north pavilion
    ]

    return {
        'o': [outline],
        'p': parts,
        'v': 344,
        'g': [
            '.#.........',
            '.#......###',
            '.#......###',
            '.#.#######.',
            '.#.#######.',
            '##########.',
            '##########.',
            '####...###.',
            '####...###.',
            '####...###.',
            '###########',
        ],
    }
