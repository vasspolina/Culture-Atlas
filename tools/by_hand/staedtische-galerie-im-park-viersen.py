"""Städtische Galerie im Park Viersen, Rathauspark 1: a white manufacturer's villa in Neo-Renaissance style, built in 1868 or
1869 (the sources differ) and opened as the town's gallery in 1981 (vierfalt-viersen.de, limburg-bernd.de's list of
Viersen's monuments, which names F. A. Scheidt as architect). A block of two tall storeys and an attic under a low
hipped roof, with a narrow wing at its north end and a many-sided bay at the back.

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model (DENW33AL00006ql5):
block 17.5 by 12.2 m, eaves 13.5 m, ridge 15.9 m, bay ridge 14.7 m, wing ridge 14.7 m, lower corner piece about 11.2 m, all above
the ground in front. Photographs seen: museen.de, rp-online.de, viersen.de, trek.zone, niederrhein-maas.de (front, north side, south side). Estimated:
the depth of the eaves (0.6 m, from the aerial), the two steps at the door, and the flat roof of the corner piece, which lies in
shadow. Left out: stucco, pilasters, lettering, the chimney, the sculptures around the house.

Frame: h.site(339.5, 51.258385, 6.391606), a point in the middle of the house, about 17 m north-east of the record's pin:
`along` runs north-north-west with the front, `out` runs east-north-east towards the square.
"""


def draw(h):
    s = h.site(339.5, 51.258385, 6.391606)
    b, r = s.box, s.ring
    bay = [(-3.5, -6.3), (-3.5, -7.6), (-1.7, -9.4), (0.9, -9.4), (2.7, -7.5), (2.7, -6.3)]
    eave = [(-4.1, -5.5), (-4.1, -7.9), (-1.9, -10), (1.1, -10), (3.3, -7.8), (3.3, -5.5)]
    P = [h.part(b(-9.2, 8.3, -6.3, 6), 0, 13.2),                             # the block
         h.part(b(-9.8, 8.9, -6.9, 6.6), 13.2, 15.9, 2.4, 'hipped'),         # its roof with the eaves
         h.part(b(8.3, 11.1, -2.7, 2.1), 0, 13.2),                           # north wing
         h.part(b(4, 11.7, -3.2, 2.7), 13.2, 14.7, 1.2, 'hipped'),
         h.part(b(8.3, 11.3, -5.3, -2.7), 0, 11.2),                          # lower piece in its corner
         h.part(r(bay), 0, 13.2),                                            # bay at the back
         h.part(r(eave), 13.2, 13.5),
         h.part(r([(-4.1, -7.9), (-1.9, -10), (1.1, -10), (3.3, -7.8), (3.3, -5.5), (-.4, -3.2), (-4.1, -5.5)]), 13.5, 14.7, 1.2, 'pyramidal'),
         h.part(b(-2, 1.2, 6, 7), 0, 0.7),                                   # steps at the door
         h.part(b(-2, 1.2, 7, 7.5), 0, 0.35)]
    return {
        'o': [r([(-9.2, -6.3)] + bay + [(8.3, -6.3), (8.3, -5.3), (11.3, -5.3), (11.3, -2.7), (11.1, 2.1), (8.3, 2.1), (8.3, 6), (1.2, 6),
                 (1.2, 7.5), (-2, 7.5), (-2, 6), (-9.2, 6)])],
        'p': P,
        'v': 225,
        'g': ['..#######..',
              '###########',
              '.#########.',
              '.##.#.#.##.',
              '###########',
              '.#########.',
              '.#.##.##.#.',
              '.#.##.##.#.',
              '.#########.',
              '.#.##.##.#.',
              '.#.##.##.#.'],
    }
