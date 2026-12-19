"""Bolshoi Theatre, Teatralnaya Square 1, Moscow (Osip Bove after Andrei Mikhailov, 1821-1825; rebuilt by Albert Kavos
after the fire of 1853, reopened 1856; rear rebuilt by E. K. Gernet, 1886-1893; restored 2005-2011).

Sources: OpenStreetMap's detailed 3D mapping of the building (relation 3334755, height 40.7 m, with its building parts:
the main block to a 37.2 m gable, the side wings to 21.2-23.2 m, the portico's pediment to 24.5 m, its eight columns to
14.8 m, the rear block to 26 m, the rear wings to 19 m); the front photograph "Moscow 05-2012 Bolshoi after renewal.jpg"
(Wikimedia Commons), which agrees with those heights when scaled from the 37 m gable (wing cornice about 21 m, main
cornice about 31 m, portico pediment about 24 m, the quadriga's top about 29 m); and Russian Wikipedia's note that
Bove's design brought the height down from 41 to 37 m. Published: the 37 m height. From OpenStreetMap: the outline and
the plan of every part. Estimated: the quadriga's size and the run of the rear block's ridge (taken along the axis, as
the main roof's). Chimneys, dormers and the ground-floor posts are left out or reduced to a few.

`along` runs with the main facade on Teatralnaya Square, west-southwest to east-northeast (bearing 73), from the pin;
`out` runs square to it towards the square: the portico's columns stand at out = 45.5, the main front wall at 39, the
back of the rear block at -74.
"""


def draw(h):
    s = h.site(73)
    part = h.part
    p = []

    def across(q):
        q[6] = 1      # the ridge runs along `out`, the gable faces the square
        return q

    # The main block: auditorium and stage under one gable to 37.2 m, its pediment facing the square.
    p.append(part(s.box(-21.8, 23.6, -40.7, 39.1), 0, 37.2, 6.2, 'gabled'))
    # The ridge raised over the stage at the back of the main block, to 40.7 m.
    p.append(part(s.box(-4.0, 5.3, -32.3, -9.7), 35.0, 40.7, 2.0, 'gabled'))
    # The side wings, lower, cornice at 21.2 m and a low lean-to roof up against the main block.
    for a0, a1, r0, r1 in ((-33.2, -21.4, -27.5, -21.4), (23.2, 34.2, 23.2, 29.0)):
        p.append(part(s.box(a0, a1, -40.6, 39.0), 0, 21.2))
        p.append(part(s.box(r0, r1, -40.4, 38.8), 21.2, 23.2))
    # The cast-iron porches along both sides: a canopy at 5-6 m on a few posts.
    for a0, a1 in ((-37.8, -32.9), (33.8, 37.9)):
        p.append(part(s.box(a0, a1, -27.0, 26.1), 4.9, 6.2))
        post = a0 + 0.4 if a0 < 0 else a1 - 0.4
        for o in (-25.9, -8.9, 8.0, 25.0):
            p.append(part(s.circle(post, o, 0.4, 8), 0, 4.9))
    # The portico: a low stylobate, eight columns to 14.8 m, the entablature and the pediment to 24.3 m.
    p.append(part(s.box(-21.4, 23.6, 39.1, 47.3), 0, 0.4))
    for a in (-19.5, -13.6, -7.8, -1.8, 4.0, 9.9, 15.8, 21.7):
        p.append(part(s.circle(a, 45.5, 0.85, 12), 0.4, 14.8))
    p.append(across(part(s.box(-21.4, 23.6, 38.9, 47.3), 14.8, 24.3, 6.5, 'gabled')))
    # Klodt's quadriga of Apollo on its pedestal above the portico, against the main front.
    p.append(part(s.box(-3.1, 5.1, 38.9, 44.5), 23.0, 24.6))
    p.append(part(s.box(-2.2, 4.2, 39.5, 43.8), 24.6, 29.3))
    # The rear block on Petrovka's side, to 26 m, and its two lower wings.
    p.append(across(part(s.box(-17.6, 18.6, -74.0, -40.5), 0, 26.0, 5.0, 'gabled')))
    p.append(part(s.box(-32.1, -17.5, -68.8, -40.4), 0, 19.0))
    p.append(part(s.box(18.4, 32.5, -69.1, -40.6), 0, 19.0))
    # The ground the building covers, as OpenStreetMap outlines it, in metres (along, out).
    outline = [(23.6, 44.4), (23.6, 38.9), (34.2, 38.8), (34.1, 25.9), (37.9, 25.9), (37.9, 15.1), (37.7, -27.2),
               (33.8, -27.2), (33.7, -40.8), (32.5, -40.8), (32.4, -69.1), (18.4, -69.0), (18.4, -74.0), (-17.6, -73.8),
               (-17.6, -68.8), (-32.1, -68.7), (-31.9, -40.4), (-33.2, -40.4), (-33.1, -26.9), (-37.8, -26.9),
               (-37.6, 26.3), (-32.8, 26.3), (-32.8, 39.1), (-21.4, 39.1), (-21.3, 47.3), (1.0, 47.2), (23.6, 47.1)]
    o = s.ring(outline)
    # Its mark: the front, the great gable over the quadriga, the portico's pediment and columns between the wings.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '.....#.....',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Teatralnaya Square: the camera looks north-northwest at the portico.
    return {'o': [o], 'p': p, 'v': 343, 'g': mark}
