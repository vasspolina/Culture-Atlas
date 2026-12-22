"""Centraal Museum, Utrecht: the former Agnietenklooster on the Agnietenstraat and the buildings behind it.

The convent of St Agnes was founded in 1420; its double chapel was finished in 1516. After an orphanage (1674-1825) and a
cavalry barracks (from about 1829) it was rebuilt for the museum, which opened here in 1921. The long low stable range
on the back lot, along the Tolsteegsingel, became exhibition space in 1987 (Mart van Schijndel). Stéphane Beel added a
two-storey glass entrance building and a five-storey glass lift tower on the Nicolaaskerkhof side in 1999; since the
2014 rebuilding the entrance is on the street again and the glass building is the museum café (Dutch Wikipedia).

Sources: OpenStreetMap (relation 6636453, "Centraal Museum": the convent block, BAG pand 0344100000029906, and the
stable range, 0344100000081866; the east wing on the garden, BAG 0344100000081865, Agnietenstraat 3, is mapped as a
separate building but closes the museum garden and the museum is listed at that number too), the 3D BAG roof
surfaces of those three panden (heights from its LoD 2.2 roofs, less the ground at about 2.9 m NAP), and the PDOK
aerial photograph. Plan positions come from the mapped outlines. Heights are from 3D BAG measurements: chapel ridge
about 21 m, other convent ranges 17 to 19 m with eaves near 10 m, east wing 19 m, stables 7 m eaves and 11 m ridge,
glass café 6 m. The lift tower's 15 m and its round plan are estimated from "five storeys" and the roof survey.

`along` runs north-east along the Agnietenstraat (bearing 57) from the pin; `out` runs south-east, from the street
into the site, towards the garden, the café and the stables.
"""


def draw(h):
    s = h.site(57)
    P = h.part
    q = lambda pts: s.ring(pts)
    p = []
    # convent range on the Agnietenstraat: western part, then the taller double chapel to the east
    p.append(P(s.box(-6, 22, -10.6, -1), 0, 19, 9, 'gabled'))
    p.append(P(s.box(22, 51, -10.6, -0.5), 0, 21, 9, 'gabled'))
    # west range running back to the Nicolaaskerkhof (flat-topped roof at 17 m)
    p.append(P(q([(-8.1, -1), (7.4, -1.4), (5.9, 20.1), (-8.1, 19.4)]), 0, 17, 7, 'mansard'))
    p.append(P(s.box(-8.1, 6, 19.4, 25.5), 0, 14))
    # Beel's glass lift tower and the glass entrance building, now the café
    p.append(P(s.circle(5.6, 22.6, 2.2, 16), 0, 15))
    p.append(P(q([(-8.0, 25.5), (5.0, 25.5), (4.4, 36.9), (-9.2, 35.7)]), 0, 6))
    # middle range between the two courts
    p.append(P(q([(22.1, -1), (31.0, -0.4), (34.3, 26.9), (25.3, 27.9)]), 0, 18, 8, 'gabled'))
    # east wing on the garden (Agnietenstraat 3)
    p.append(P(q([(50.7, -11.0), (64.1, -11.5), (64.6, -2.5), (63.2, 19.0), (51.5, 20.1), (50.5, 6.4)]), 0, 19, 6, 'mansard'))
    # low links from the east wing to the stables
    p.append(P(s.box(51.5, 62, 19.0, 25.5), 0, 10))
    p.append(P(q([(42.3, 27.8), (50.8, 22.2), (55.2, 29.2), (47.6, 36.1)]), 0, 4))
    # the former stables: one long hipped range, turning at its south end
    st = [
        [(41.7, 28.3), (45.3, 37.3), (14.3, 50.0), (10.4, 40.8)],
        [(12.8, 46.4), (15.7, 55.9), (-39.3, 77.1), (-42.5, 67.8)],
        [(-44.5, 62.2), (-41.5, 71.5), (-71.0, 83.0), (-73.5, 73.7)],
        [(-73.0, 83.8), (-85.9, 48.6), (-76.8, 45.3), (-67.3, 71.2)],
    ]
    for r in st:
        p.append(P(q(r), 0, 11, 4, 'hipped'))
    o = [
        q([(51.2, -0.4), (31.0, -0.4), (34.3, 26.9), (25.3, 27.9), (22.1, -1.0), (7.4, -1.4), (5.9, 20.1), (7.7, 22.4),
           (5.6, 24.4), (4.4, 36.9), (-9.2, 35.7), (-8.0, 23.1), (-1.8, 23.5), (-1.5, 19.9), (-8.1, 19.4), (-5.9, -10.7),
           (47.2, -10.6), (50.8, -8.6)]),
        q([(43.0, 31.7), (44.3, 30.9), (42.3, 27.8), (50.8, 22.2), (51.5, 20.1), (50.5, 6.4), (52.1, 6.2), (52.1, -0.5),
           (51.2, -0.4), (50.7, -10.3), (49.7, -10.9), (64.1, -11.5), (64.6, -2.5), (62.5, -2.5), (62.3, -1.5), (63.2, 19.0),
           (61.5, 19.5), (61.9, 22.8), (60.4, 25.5), (55.2, 29.2), (56.0, 30.3), (47.6, 36.1), (45.6, 32.9), (43.9, 33.9)]),
        q([(43.9, 33.9), (45.3, 37.3), (31.8, 42.8), (31.3, 41.6), (27.1, 43.3), (27.6, 44.5), (14.3, 50.0), (15.7, 55.9),
           (-39.3, 77.1), (-41.5, 71.5), (-73.0, 83.8), (-85.9, 48.6), (-76.8, 45.3), (-67.3, 71.2), (-44.5, 62.2),
           (-42.5, 67.8), (-14.0, 55.9), (12.8, 46.4), (10.4, 40.8), (23.9, 35.4), (24.4, 36.6), (28.6, 34.9), (28.2, 33.7),
           (41.7, 28.3)]),
    ]
    g = [
        '...........',
        '.......#...',
        '......###..',
        '.#...#####.',
        '###.#######',
        '###########',
        '#.##.#.#.##',
        '###########',
        '#.##.#.#.##',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 147, 'g': g}
