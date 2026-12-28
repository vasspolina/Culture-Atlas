"""MAC, Museo d'Arte Contemporanea, Viale Elisa Ancona 6, Lissone: a small yellow stone pavilion of two storeys, joined by a glass link to a pale modern
block with a round-ended drum on the north-east, a curved upper gallery hanging over the west side, a glass box on the east side and a tall thin wall
that runs past the north end to hold a porch of beams.

Outline: the region's town map, checked against the aerials of 2015 and 2018 (OpenStreetMap draws it about 2 m too far west and too long).
Measured by the town map, above the street: the block 12.2 m, the round drum 8.5 m. Cameras fitted to three photographs agree with both to about half a
metre, and give the pavilion's cornice (11.2 m) and attic (12.9 m), the undersides of the hanging gallery (7.4 m) and of the glass box (3.8 m) and the top
of the thin wall (13.1 m).
Estimated: the openings in the thin wall, the top of the glass box and of the link, thicknesses.
Not drawn: the parapets and skylights on the roof.

`along` runs north, `out` east.
"""


def draw(h):
    s = h.site(343, 45.606701, 9.235256)
    r, box, part = s.ring, s.box, h.part
    H = 12.2
    bulge = [(-9.4, -4), (-8.9, -5.1), (-8.2, -5.6), (-7, -5.9), (-5.4, -6.2), (-3.6, -6.35), (-1.7, -6.2), (0, -5.9), (1.5, -5.5), (2.9, -4.9), (4.1, -4.4)]
    drum = [(6.7, 6.2), (8, 7.5), (9.2, 8.1), (10.4, 8.5), (12, 8.8), (13.6, 8.7), (15.3, 8.1), (16.7, 7.3), (17.8, 6.4), (18.7, 5.2), (19.3, 3.6), (19.8, 1.4), (15.1, 1.4),
            (15.1, 6.2)]
    block = [(-9.4, -4), (4.1, -4.4), (7.7, -4.5), (7.7, -6.4), (14.9, -6.4), (15.1, 6.2), (3.6, 6.3), (-9.1, 6.8)]
    p = [part(r(block), 0, H), part(r(bulge), 7.4, H), part(r(drum), 0, 8.5),
         part(box(-6.1, 3.6, 6.3, 8.6), 3.8, 11.5),                                                      # glass box
         part(box(-10.7, -9.3, -1.4, 5.4), 0, 11),                                                       # link
         part(box(7.7, 14.9, -6.9, -6.4), 0, 13.1), part(box(14.9, 19.4, -6.9, -6.4), 6.2, 13.1)]        # thin wall
    p += [part(box(a, a + .5, -6.9, -6.4), 0, 6.2) for a in (17, 18.9)]
    p += [part(box(a, a + .25, -6.4, 1.4), 11.7, H) for a in (16, 17.1, 18.2, 19.1)]
    # the old pavilion
    p += [part(box(-16.1, -10.7, -2, 6), 0, 10.7), part(box(-17, -9.9, -2.9, 6.9), 10.7, 11.2), part(box(-15.8, -11, -1.7, 5.7), 11.2, 12.9)]
    outline = [(-16.1, -2), (-9.4, -2)] + bulge + [(7.7, -4.5), (7.7, -6.9), (19.4, -6.9), (19.8, 1.4)] + drum[10::-1] + [(3.6, 6.3), (3.6, 8.6), (-6.1, 8.6), (-6.1, 6.7),
                                                                                                         (-9.1, 6.8), (-9.1, 6), (-16.1, 6)]
    return {'o': [r(outline)], 'p': p, 'v': 306,
            'g': ['.###.......',
                  '#####.####.',
                  '.###..####.',
                  '.#.#.######',
                  '.#.#.#.#.##',
                  '.###.######',
                  '#####.....#',
                  '.###.######',
                  '.#.#.######',
                  '.#.#.#..###']}
