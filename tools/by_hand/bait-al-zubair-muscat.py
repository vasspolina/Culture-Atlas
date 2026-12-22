"""Bait Al Zubair, Al Saidiya Street, Old Muscat (Bait Al Bagh built 1914 as Sheikh Al Zubair bin Ali's house; a museum
since 1998, rebuilt for it, with the adjoining houses Bait Al Dalaleel, Bait Al Oud and Bait Al Nahdah).

Sources: OpenStreetMap's footprints round the museum node (ways 451502881, 451502882, 451502883: the stepped house
blocks either side of a north-south passage, Bait Al Bagh's round drum mapped as a bulge on its north face) and the
named nodes inside them (Bait al Dalaleel and Bait al Oud in 451502883, Bait al Bagh and Bait al Nahdah in
451502882); Esri World Imagery at zoom 19 (the passage, the drum with its hollow top, the courtyards; it sits about
5 m south of the OSM outlines, which were kept); the photograph "Muscat, Bait Al Zubair, ingresso.jpg" (Wikimedia
Commons), taken looking south through the pedimented gateway: a two-storey wall either side, Bait Al Oud rising a
storey higher on the left, and down the passage Bait Al Bagh's crenellated porch with the drum behind it. No
heights are published: the gateway (about 7.3 m) and the near facades (about 7.6 m) are scaled from the photograph by
its gate leaves; Bait Al Oud's 14 m (three tall storeys), the houses' 8-10 m and the drum's 12 m are estimates.
The two buildings east of 451502881 (ways 451502901, 451502905) are left out: nothing places them in the museum.
`along` runs north, `out` runs east, in metres from the pin (the museum node, in the forecourt just inside the gate).
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):            # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    p = []
    # Bait Al Oud, east of the passage: the whole block at two storeys, its taller body three storeys.
    oud = [(8.5, 3.2), (23.5, 2.6), (24.6, 30.9), (9.5, 31.4), (9.3, 26.2), (5.2, 26.3), (5.1, 23.7), (5.0, 22.4),
           (4.6, 10.9), (8.7, 10.7)]
    p.append(part(ring(oud), 0, 8.0))
    p.append(part(ring([(9.2, 3.6), (23.4, 3.0), (24.2, 23.0), (9.6, 23.4)]), 8.0, 14.0))
    # The pedimented gateway bridging the passage at its north end.
    p.append(part(ring([(0.2, 22.5), (5.0, 22.3), (5.1, 23.8), (0.3, 24.0)]), 0, 4.2))
    p.append(part(ring([(0.2, 22.5), (5.0, 22.3), (5.1, 23.8), (0.3, 24.0)]), 4.2, 7.3, 1.2, 'gabled'))
    # Bait Al Dalaleel, west of the passage: a two-storey wing on the forecourt, lower rooms round courts behind it.
    p.append(part(ring([(-6.5, 17.4), (-6.0, 25.3), (0.4, 25.0), (0.2, 22.6), (-0.1, 16.6)]), 0, 8.3))
    p.append(part(ring([(-0.1, 16.6), (0.9, 16.5), (-0.2, 6.9), (-13.2, -2.0), (-18.7, -2.7), (-19.8, 14.8),
                        (-15.4, 15.3), (-10.5, 18.0), (-6.5, 17.4)]), 0, 6.5))
    # The stepped block between Bait Al Oud and Bait Al Bagh, at the head of the passage.
    p.append(part(ring([(7.6, -1.2), (9.5, -1.2), (12.4, 2.9), (23.5, 2.4), (23.1, -7.7), (21.6, -7.6), (21.5, -10.2),
                        (23.4, -10.3), (23.2, -15.3), (16.3, -15.1), (16.5, -10.6), (9.9, -10.4), (10.0, -7.2),
                        (7.3, -7.0)]), 0, 7.0))
    # Bait Al Bagh, the main house, and its drum facing up the passage with the crenellated porch in front.
    p.append(part(ring([(1.1, -14.1), (5.9, -14.7), (5.4, -18.6), (23.4, -21.1), (23.8, -17.8), (42.8, -18.3),
                        (38.0, -40.0), (-11.0, -40.0), (-7.3, -12.9), (-2.2, -13.6)]), 0, 10.0))
    p.append(part(s.circle(-9.8, 0.0, 4.4, 24), 0, 12.0))
    p.append(part(ring([(-2.0, -6.4), (2.0, -6.4), (2.0, -4.6), (-2.0, -4.6)]), 0, 5.5))
    # Bait Al Nahdah, the southern half of the block.
    p.append(part(ring([(38.0, -40.0), (30.8, -73.0), (-2.7, -68.2), (-0.5, -52.3), (-12.5, -50.7), (-11.0, -40.0)]), 0, 9.0))

    o = [
        ring([(8.5, 3.2), (23.5, 2.6), (24.6, 30.9), (9.5, 31.4), (9.3, 26.2), (5.2, 26.3), (5.1, 23.7), (0.3, 23.9),
              (0.4, 25.0), (-6.0, 25.3), (-6.5, 17.4), (-10.5, 18.0), (-15.4, 15.3), (-19.8, 14.8), (-18.7, -2.7),
              (-13.2, -2.0), (-0.2, 6.9), (0.9, 16.5), (-0.1, 16.6), (0.2, 22.6), (5.0, 22.4), (4.6, 10.9), (8.7, 10.7)]),
        ring([(7.6, -1.2), (9.5, -1.2), (12.4, 2.9), (23.5, 2.4), (23.1, -7.7), (21.6, -7.6), (21.5, -10.2), (23.4, -10.3),
              (23.2, -15.3), (16.3, -15.1), (16.5, -10.6), (9.9, -10.4), (10.0, -7.2), (7.3, -7.0)]),
        ring([(1.1, -14.1), (5.9, -14.7), (5.4, -18.6), (23.4, -21.1), (23.8, -17.8), (42.8, -18.3), (30.8, -73.0),
              (-2.7, -68.2), (-0.5, -52.3), (-12.5, -50.7), (-7.3, -12.9), (-2.2, -13.6), (-3.4, -12.7), (-4.4, -10.7),
              (-4.2, -8.4), (-2.9, -6.5), (-0.8, -5.5), (1.5, -5.7), (3.4, -7.0), (4.3, -9.1), (4.1, -11.4), (2.8, -13.3)]),
    ]
    # Its mark: the pedimented gateway between its two white walls.
    mark = ['##.......##',
            '###########',
            '##...#...##',
            '##..#.#..##',
            '##.#####.##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###.....###']
    # Seen as in the photograph: from the street north of the gateway, looking south down the passage.
    return {'o': o, 'p': p, 'v': 180, 'g': mark}
