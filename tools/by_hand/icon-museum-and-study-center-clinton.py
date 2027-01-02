"""The Icon Museum and Study Center (formerly Museum of Russian Icons), 203 Union Street, Clinton, Massachusetts.

Two brick buildings on the common, the gabled former office of the Bigelow textile company and the low hipped former
courthouse and police station, with a metal-clad addition of 2008 behind and a terrace of 2010 (the museum's own history page).

Measured in the open USGS laser survey of 2021, all above the pavement at the Union Street door (107.3 m above sea):
gabled building 6.9 m at the eaves, 11.8 at the ridge; low building 4.4 and 5.9; addition 7.6 with parapets to 8.8; porch
3.3. The street behind lies 4.1 m lower: there the terrace is a full storey high, but its deck is level with the front
door, so it is drawn as a thin slab. The addition's top floor juts out over the one below along the street behind; how
far could not be measured, so its walls are drawn straight.
Plan from the same survey. OpenStreetMap (relation 2840938) agrees at the front but puts the back edge up to 2 m too far
north, where its aerial picture leans; lamp posts stand in the same place in both. The same relation also takes in the
neighbouring gabled house on the east, which photographs show as a building of its own and is not drawn.

`along` runs east-south-east (bearing 106.7) with the Union Street front, `out` runs towards the street behind.
"""


def draw(h):
    s = h.site(106.7, 42.41552, -71.68345)
    P = []

    def box(a0, a1, o0, o1, lo, hi, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape))

    def rear(a):                                # the back edge of the addition
        return 7.9 + (a + 18) * .325

    # the gabled building
    box(-15.2, -.3, -9.3, 3.9, 0, 6.7)
    box(-15.6, -.3, -9.7, 4.1, 6.7, 11.8, 5.0, 'gabled')
    # the low building, the link between them, the porch
    box(-39.3, -17.9, -9.0, -.9, 0, 4.3)
    box(-39.7, -17.5, -9.4, -.5, 4.3, 5.9, 1.5, 'hipped')
    box(-17.9, -15.2, -8.9, -.9, 0, 4.3)
    for a in (-27.0, -24.6):
        box(a - .12, a + .12, -11.1, -10.86, 0, 2.4)
    box(-27.4, -24.2, -11.3, -9.0, 2.4, 3.3, .8, 'hipped')
    # the addition, with its parapets
    X = 3.1
    ring = [(-18, -3.1), (-15.2, -3.1), (-15.2, 3.9), (-.3, 3.9), (-.3, -7.9), (X, -7.9), (X, rear(X)), (-18, rear(-18))]
    P.append(h.part(s.ring(ring), 0, 7.6))
    box(-18, -17, -3.1, 2.3, 7.6, 8.2)
    box(X - .8, X, -7.9, 7.0, 7.6, 8.8)
    # the terrace
    deck = [(-39.3, -.9), (-39.3, -3.5), (-40.6, -3.5), (-41.7, -2.7), (-42.0, -1.3), (-41.2, .6), (-18, rear(-18)), (-18, -.9)]
    P.append(h.part(s.ring(deck), 0, .4))

    o = [s.ring([(-39.3, -9.0), (-15.2, -9.0), (-15.2, -9.3), (-.3, -9.3), (-.3, -7.9), (X, -7.9), (X, rear(X)),
                 (-18, rear(-18)), (-41.2, .6), (-42.0, -1.3), (-41.7, -2.7), (-40.6, -3.5), (-39.3, -3.5)])]
    return {'o': o, 'p': P, 'v': 150,
            'g': ['..###......', '.#####.....', '#######....', '#######....', '#.#.#.#####', '###########', '#.#.#.#.#.#',
                  '###########']}
