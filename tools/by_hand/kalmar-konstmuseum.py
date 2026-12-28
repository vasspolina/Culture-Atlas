"""Kalmar konstmuseum in the Stadsparken, Kalmar (Tham & Videgard Hansson, opened 10 May 2008): a black timber-clad block of four storeys, a stair
tower of the same height set against its west side, a box hung beside the tower over the goods door, and a low glazed link to the old restaurant pavilion.

Plan: the city's 8 cm aerial of 2014 in Esri's map, each roof brought back to its foot (the picture leans 1.8 m west and 2.7 m north at the top of the
block, read from its visible east and south walls). OpenStreetMap's outline (way 91931339) has the same parts but its block lies about 4 m too far west.
Heights: no open survey reaches Kalmar. They are scaled from square-on photographs by the 17.6 m sides of the block: east front 19.4 m, north front
19.0, west front 18.3; drawn 19.2. The box is 7.1 to 12.2 m and the link 4.6 m by the same scale, all within about half a metre.
Left out: the rooflights, which stand below the parapet, and the restaurant pavilion Byttan (Sven-Ivar Lind, 1930s), a separate building with its own tenant.

`along` runs with the north and south fronts (bearing 98), `out` to the south, from the point given, in the south-west part of the block.
"""


def draw(h):
    s = h.site(98, 56.660818, 16.355970)
    P, box = h.part, s.box
    p = [
        P(box(-2.8, 14.8, -9.9, 7.7), 0, 19.2),        # the block
        P(box(-8.6, -2.8, .9, 7.7), 0, 19.2),          # the stair tower
        P(box(-7.2, -2.8, -4.7, .9), 7.1, 12.2),       # the hung box
        P(box(-9.3, 1.7, 7.7, 12.6), 0, .8),           # the link: floor, glass, roof
        P(box(-8.9, 1.3, 7.7, 12.6), .8, 4.1),
        P(box(-9.3, 1.7, 7.7, 12.6), 4.1, 4.6),
        P(box(-13.4, -9.3, 8.0, 12.6), 0, .8),         # the terrace before it, with its steps
        P(box(-14.0, -13.4, 8.0, 12.6), 0, .5),
        P(box(-14.6, -14.0, 8.0, 12.6), 0, .25),
    ]
    o = s.ring([(-2.8, -9.9), (14.8, -9.9), (14.8, 7.7), (1.7, 7.7), (1.7, 12.6), (-14.6, 12.6), (-14.6, 8), (-8.6, 8),
                (-8.6, .9), (-7.2, .9), (-7.2, -4.7), (-2.8, -4.7)])
    g = ['....####...',
         '....####...',
         '########...',
         '########...',
         '########...',
         '#..#####...',
         '#..########',
         '#..#####..#',
         '########..#']
    return {'o': [o], 'p': p, 'v': 60, 'g': g}
