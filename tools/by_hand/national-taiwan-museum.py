"""National Taiwan Museum, the main building in 228 Peace Memorial Park, Taipei (Nomura Ichiro and Araki Eiichi, 1915).

A stone temple front of six Doric columns under a pediment, a square middle block with a ribbed dome, and two long
two-storey wings that end in broader pavilions. From three photographs on Wikimedia Commons, all of the north front, and Esri's
satellite picture. The architects and date are from cna.com.tw and tsunagujapan.com. The plan is OpenStreetMap's outline,
which has the porches, wings and pavilions; the satellite picture shows the roofs leaning about 7 m to the north of it. No
height is published: against the 19 m porch the columns are about 9 m, the pediment 18 m and the eaves of the wings 12.5 m; the dome's top, 27 m, is
estimated from the longer view. The south front and the roofs of the pavilions are seen only from above, and the glass lift
beside the steps is left out. `along` runs east, `out` runs south; the middle is at along = -3.5.
"""


def draw(h):
    s = h.site(90, 25.042752777, 121.515038888)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    # The wings and their end pavilions.
    add(-35.2, -15.1, -8.1, 8.4, 0, 14.2, 1.7, 'gabled')
    add(8, 28.2, -7, 9.6, 0, 14.2, 1.7, 'gabled')
    add(-48.6, -35.2, -10.8, 10.8, 0, 15.2, 1.9, 'gabled')
    add(28.2, 41.5, -9, 12.4, 0, 15.2, 1.9, 'gabled')
    # The middle block, the square under the dome, and the dome.
    add(-15.1, 8, -8.5, 14.2, 0, 17.5)
    add(-11.4, 4.1, -5.2, 10.2, 17.5, 21)
    p.append(h.part(s.circle(-3.7, 2.5, 6.4), 21, 22.4))
    p.append(h.part(s.circle(-3.7, 2.5, 5.9), 22.4, 27, 4.6, 'dome'))
    # The north porch: steps, six columns, the beam and the pediment.
    add(-10.5, 3.7, -19.6, -17.8, 0, 0.7)
    add(-10.5, 3.7, -17.8, -15.8, 0, 1.4)
    add(-13, 6.4, -15.8, -8.5, 0, 2.1)
    for i in range(6):
        a = -11.8 + 17 * i / 5
        p.append(h.part(s.circle(a, -14.5, 0.75, 12), 2.1, 11.2))
    add(-13, 6.4, -15.6, -8.5, 11.2, 18.2, 4.2, 'gabled', 1)
    # The south front, a shallower pediment.
    add(-13.6, 5.8, 14.2, 16.9, 0, 18.2, 4.2, 'gabled', 1)
    o = s.ring([(-15.1, -13.4), (-15.1, -8.1), (-35.2, -8.1), (-35.2, -10.8), (-48.6, -10.8), (-48.6, 10.8), (-35.2, 10.8), (-35.2, 8.4),
                (-15.1, 8.4), (-15.1, 14.2), (-13.6, 16.9), (5.8, 16.9), (8, 14.2), (8, 9.6), (28.2, 9.6), (28.2, 12.4), (41.5, 12.4),
                (41.5, -9), (28.2, -9), (28.2, -7), (8, -7), (8, -12.7), (6.4, -15.8), (3.7, -19.6), (-10.5, -19.6), (-13, -15.8)])
    mark = ['....###....',
            '...#####...',
            '.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
