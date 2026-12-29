"""Guildhall Art Gallery, Guildhall Yard, City of London, by Richard Gilbert Scott (Wikipedia).

Sources: OpenStreetMap for the plan; the Environment Agency's 1 m lidar surface model for every height, taken above Guildhall
Yard (15 m above sea level; Basinghall Street behind lies about 1.2 m lower); photographs on Flickr of the front, square on,
and of the corner towards Gresham Street; Esri's aerial picture for the two turrets and the notch between them.
Only the gallery is drawn: not the Guildhall it touches on the north, the offices behind it, nor the court to the south.
The lidar and the photographs run the front about 3 m further north than OpenStreetMap's outline, and the drawing follows them.
Measured: the eaves (12.6 m), the first slate roof (21.2 m, with a lower flat behind its rim), the upper roof (25.2 to
27.6 m), the turrets (25.5 m), the low range along the south side (12.6 m). Read off the photograph: the six bays, their arches and windows.
Estimated: the depth of the recesses in the front. The side to Basinghall Street was seen only from above.
`along` runs north with the front (bearing 1.5); `out` runs from Guildhall Yard back to Basinghall Street.
"""


def draw(h):
    s = h.site(1.5, 51.5155, -0.0914)
    b, part = s.box, h.part
    N, E, S, W = 1.5, 91.5, 181.5, 271.5

    def slope(pts, base, top, toward):
        return [[s.ring(pts)], base, top, round(top - base, 1), 'skillion', toward, 0]

    a0, a1, f = -5.2, 25.3, -25.0
    p = [
        # The walls up to the eaves: behind the front, and back to Basinghall Street.
        part(b(a0, a1, f + 0.7, -11.0), 0, 12.6),
        part(b(a0, 20.2, -11.0, 18.9), 0, 12.6),
        part(s.ring([(a0, 18.9), (19.8, 18.9), (17.2, 21.2), (-5.0, 21.4)]), 0, 12.6),
        # The low range along the south side, in two halves with the notch between them.
        part(b(-9.0, a0, -19.6, -2.6), 0, 11.7),
        part(b(-9.8, a0, -20.2, -2.6), 11.7, 12.6),
        part(s.ring([(-9.2, 2.8), (a0, 2.8), (a0, 21.2), (-7.0, 20.4), (-9.2, 18.2)]), 0, 11.7),
        part(s.ring([(-10.0, 2.8), (a0, 2.8), (a0, 22.2), (-7.3, 21.4), (-10.0, 18.6)]), 11.7, 12.6),
        part(b(-8.7, a0, -23.0, -19.6), 0, 8.5),
        part(b(-6.4, a0, -2.6, 2.8), 0, 7.4),
        # The attic and the first slate roof, over the front.
        part(b(-4.7, 24.8, -24.4, -11.0), 12.6, 14.0),
        slope([(-4.7, -24.4), (24.8, -24.4), (21.4, -20.8), (-1.6, -20.8)], 14.0, 21.2, W),
        slope([(-4.7, -24.4), (-1.6, -20.8), (-1.6, -6.0), (-4.7, -6.0)], 14.0, 21.2, S),
        slope([(24.8, -24.4), (21.4, -20.8), (21.4, -11.0), (24.8, -11.0)], 14.0, 21.2, N),
        part(b(-1.6, 21.4, -20.8, -6.0), 14.0, 19.7),
        part(b(-1.6, 21.4, -20.8, -20.0), 19.7, 21.2),
        part(b(-1.6, -0.8, -20.8, -6.0), 19.7, 21.2),
        part(b(20.6, 21.4, -20.8, -11.0), 19.7, 21.2),
        # The second roof, higher, over the back.
        slope([(0.4, -13.8), (17.4, -13.8), (17.4, -11.4), (1.8, -11.4)], 19.7, 25.2, W),
        slope([(0.4, -13.8), (1.8, -11.4), (1.8, -6.0), (0.4, -6.0)], 19.7, 25.2, S),
        part(b(1.8, 19.4, -11.4, -6.0), 12.6, 25.2),
        part(b(-1.2, 21.8, -6.0, 14.6), 12.6, 25.2),
        slope([(-4.8, 5.8), (-1.2, 5.8), (-1.2, 14.6), (-4.8, 19.4)], 13.0, 25.0, S),
        slope([(-4.8, 19.4), (-1.2, 14.6), (18.6, 14.6), (20.2, 19.4)], 13.0, 25.0, E),
        part(b(3.0, 18.6, -7.2, 13.8), 25.2, 26.6),
        part(b(7.6, 16.4, -4.6, 7.4), 26.6, 27.6),
        # The two stone blocks on the north side, towards the Guildhall offices.
        part(b(19.4, 22.0, -11.6, -7.6), 12.6, 25.6),
        part(b(19.4, 22.4, 7.8, 11.6), 12.6, 26.0),
        # The two stone turrets either side of the notch in the south side.
        part(s.ring([(-5.0, -4.6), (-3.8, -6.0), (2.0, -6.0), (2.0, -2.4), (-3.8, -2.4), (-5.0, -3.4)]), 0, 25.6),
        part(s.ring([(-5.0, 3.8), (-3.8, 2.6), (2.0, 2.6), (2.0, 6.0), (-3.8, 6.0), (-5.0, 5.0)]), 0, 25.6),
        # The flaring eaves.
        part(b(a0 - 0.5, a1 + 0.3, f - 0.7, -20.6), 11.2, 11.9),
        part(b(a0 - 0.9, a1 + 0.6, f - 1.5, -20.6), 11.9, 12.6),
        part(b(-5.0, 17.0, 21.2, 22.2), 11.7, 12.6),
    ]
    # The front: six bays, each a low arch under a tall window split by a pair of shafts.
    bays = [22.1, 17.3, 12.5, 7.7, 2.9, -2.0]
    edge = [a1] + [c + d for c in bays for d in (1.55, -1.55)] + [a0]
    for i in range(0, 14, 2):
        p.append(part(b(edge[i + 1], edge[i], f, f + 0.7), 0, 11.2))
    p.append(part(b(a0, a1, f + 0.1, f + 0.7), 3.0, 4.2))
    p.append(part(b(a0, a1, f + 0.1, f + 0.7), 10.2, 11.2))
    for c in bays:
        p.append(part(b(c - 0.35, c + 0.35, f - 0.1, f + 0.7), 3.6, 9.2))
    outline = s.ring([(a0, f), (a1, f), (a1, -11.0), (22.0, -11.0), (22.0, 11.6), (20.2, 11.6), (19.8, 18.9), (17.2, 21.2), (-5.0, 21.4), (-7.0, 20.4), (-9.2, 18.2),
                      (-9.2, 2.8), (-6.4, 2.8), (-6.4, -2.6), (-9.0, -2.6), (-9.0, -19.6), (-8.7, -23.0), (a0, -23.0)])
    # The slate roof over wide eaves, and the tall windows over their arches.
    mark = ['...#####...',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.']
    return {'o': [outline], 'p': p, 'v': 92, 'g': mark}
