"""Itsuo Art Museum, Ikeda: a plain box of dark tiles with a deep entrance cut into its foot, designed and built by
Takenaka Corporation (finished 2009; two storeys above ground and one below).

Plan and main height (10.1 m) are measured: Japan's PLATEAU city model, as OpenStreetMap carries it. It agrees with the
aerial picture of the Geospatial Information Authority of Japan. Photographs of the street front (the museum's own site,
museum.or.jp, 4travel.jp) give the entrance, the long window, the darker wing to the north and the thin porch roof over
the path with its granite wall. The light well is measured; the corner court is placed from the aerial pictures.
Estimated: the wing (9 m), the height and depth of the entrance, the porch. The box at the back has PLATEAU's height,
9.9 m, though from above it looks lower. Builder, date and storeys: Takenaka Design Works 12.
`along` runs east-south-east (108.7 degrees) to the street, `out` runs south-south-west.
"""


def draw(h):
    s = h.site(108.7, 34.825556, 135.428778)
    well = s.box(-6.9, -2.3, -2.3, 5.3)[::-1]
    court = s.box(.8, 7.8, 13.3, 20.5)[::-1]
    west = [(9, -12.6), (-13.4, -12.6), (-13.4, -10.1), (-18.7, -10.1), (-18.7, 21.5)]
    p = [
        # The box: the foot with the entrance and the long window set back in it, and the walls above.
        [[s.ring(west + [(9, 21.5), (9, 20.5), (8.4, 20.5), (8.4, 14), (9, 14), (9, 13), (5.5, 13), (5.5, 4.5), (9, 4.5)]), well, s.box(.8, 7.6, 14, 20.5)[::-1]],
         0, 3.2, 0, '', None, 0],
        [[s.ring(west + [(9, 21.5)]), well, court], 3.2, 10.1, 0, '', None, 0],
        # The wing to the north, and the box at the back.
        h.part(s.box(9, 16.2, -10.3, 1.1), 0, 9),
        h.part(s.box(-18.3, -11.2, 21.5, 27.7), 0, 9.9),
        # The porch over the path from the street.
        h.part(s.box(17.9, 20.3, .3, 5.2), 0, 2.4),
        h.part(s.box(17.6, 20.5, .3, 14.9), 2.9, 3.2),
        h.part(s.box(19, 19.3, 2.6, 2.9), 2.4, 2.9),
        h.part(s.box(19, 19.3, 9, 9.3), 0, 2.9),
        h.part(s.box(19, 19.3, 14, 14.3), 0, 2.9),
    ]
    o = s.ring([(9, -12.6), (9, -10.3), (16.2, -10.3), (16.2, 1.1), (9, 1.1), (9, 21.5), (-11.2, 21.5), (-11.2, 27.7), (-18.3, 27.7),
                (-18.3, 21.5), (-18.7, 21.5), (-18.7, -10.1), (-13.4, -10.1), (-13.4, -12.6)])
    mark = ['###########',
            '###########',
            '##.########',
            '##.########',
            '###########',
            '#...#....##',
            '#...#....##',
            '#...#....##']
    return {'o': [o], 'p': p, 'v': 312, 'g': mark}
