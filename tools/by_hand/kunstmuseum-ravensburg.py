"""Kunstmuseum Ravensburg, Burgstrasse 9: Lederer Ragnarsdottir Oei, competition 2009, opened 2013. A nearly windowless
block of re-used brick, closed by a roof of cone-shaped brick vaults that lie alternately wide and narrow, so the top of
each front is a line of large and small arches; a lower stair block with small windows on the south front, another on the
north towards the neighbour (BauNetz Wissen; the architects' own page).

Sources seen: the architects' plans, long section and south elevation (measured for this drawing, scaled on the block's
33.3 m), and their photographs of the south front, of the south-east side, and from a tower on the hill above; Esri's aerial.

Measured (state LoD2 model, basemap.de): the block 33.3 x 11 m and 18.1 m high above the street at its west corner; the
stair block 15.5 x 2.8 m. From the elevation: large arches 18.3 m, small arches 17.5 m, springing 17 m; stair block
14.6 m; the corner cut back to 5.6 m above the street; the entrance screen 4.8 m. Each vault is a true cone from wide to
narrow; here it is two level barrels that meet in the middle, each with the width it has on its own front. Estimated: the
top of the north annex (14.5 m; the state model gives it sloping roofs between 13.4 and 17.6). The street climbs about
2.3 m along the front; the drawing stands on its low, western end.

`along` runs east-north-east (bearing 65) along the south front, `out` runs south-south-east to the Burgstrasse. The pin
stands on the building.
"""


def draw(h):
    s = h.site(65, 47.780107, 9.614802)
    part, box = h.part, s.box
    a0, a1, o0, o1, mid = -3.6, 29.7, -5.4, 5.6, .1
    spring = 17.0
    p = [
        # The ground floor, cut back along the street, and the block above it.
        part(s.ring([(-2.5, o0), (a1, o0), (a1, o1), (.7, o1)]), 0, 5.6),
        part(box(a0, a1, o0, o1), 5.6, spring),
        # The stair block on the south, the annex on the north.
        part(box(5.3, 20.8, o1, 8.5), 0, 14.6),
        part(s.ring([(-2.7, -6.2), (8.6, -8.1), (18.9, -8.8), (18.2, o0), (-2.4, o0)]), 0, 14.5),
        # The entrance screen by the street and its roof slab.
        part(s.ring([(19.5, 9.7), (29.7, 10.8), (29.7, 11.2), (19.5, 10.1)]), 0, 4.4),
        part(box(28.5, a1, 6.7, 10.8), 0, 4.4),
        part(s.ring([(19.5, 9.4), (28.5, 9.4), (28.5, 6.7), (a1, 6.7), (a1, 11.2), (19.5, 10.1)]), 4.4, 4.8),
    ]
    # The vaults: where the arches meet on the south front and on the north front.
    south = (.4, 3.5, 11.3, 14.5, 22.3, 25.5)
    north = (-1.8, 5.7, 9.3, 16.7, 20.3, 27.7)
    for v, n, f in ((north, o0, mid), (south, mid, o1)):
        for x, y in zip(v, v[1:]):
            r = 1.3 if y - x > 5 else .5
            q = part(box(x, y, n, f), spring, spring + r, r, 'round')
            q[5] = 65
            p.append(q)
        # The half arches at the two ends, highest at the wall.
        for x, y, falls in ((a0, v[0], 65), (v[-1], a1, 245)):
            r = 1.3 if y - x > 3 else .8
            q = part(box(x, y, n, f), spring, spring + r, r, 'skillion')
            q[5] = falls
            p.append(q)
    return {
        'o': [s.ring([(a0, o0), (-2.7, -6.2), (8.6, -8.1), (18.9, -8.8), (18.2, o0), (a1, o0), (a1, 11.2), (19.5, 10.1),
                      (19.5, 8.5), (5.3, 8.5), (5.3, o1), (a0, o1)])],
        'p': p,
        'v': 335,
        'g': [
            "#..##..##.#",
            "###########",
            "###########",
            "##.#.##.###",
            "####.######",
            "##.#.##.###",
            "####.######",
            "##.#.##.###",
            ".######...#",
            ".##########",
        ],
    }
