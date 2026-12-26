"""National Museum of Iceland (Þjóðminjasafn Íslands), Suðurgata 41, Reykjavík: a long concrete range with a clerestory
above it, a tower at the north end, a round bay at the foot of the tower, the old entrance wing, and at the south end
the drum that holds the entrance today, with a white crescent rising out of its roof.

The plan is OpenStreetMap's, which maps the building in ten parts with heights; those heights (tower 24 m, clerestory
18 m, long range 13.5 m) agree in proportion with a level photograph of the whole west side on Wikimedia Commons
(Iceland-Reykjavik-National-Museum-1.jpg) and are kept. The crescent, the tower's stepped roof, the stair block and
chimney beside it and the bay's lantern were set by eye from that and three other photographs there (Building of the
National Museum in Reykjavík, Nationalmuseum 20120919 2, Islando 2013-07-21 90). No aerial view was seen.
Points are written (east, north) in metres from the anchor.
"""


def draw(h):
    s = h.site(0, 64.141902, -21.948111)
    part = h.part
    r = lambda pts: s.ring([(n, e) for e, n in pts])
    def slope(pts, base, top, roof, down):
        return [[r(pts)], base, top, roof, 'skillion', down, 0]
    drum = [(-24.5, -16.5), (-25.6, -18.6), (-26.1, -20.9), (-26.1, -23.3), (-25.5, -25.6), (-24.4, -27.6), (-22.8, -29.4), (-20.9, -30.7),
            (-18.7, -31.5), (-16.3, -31.7), (-14.0, -31.4), (-11.8, -30.5), (-9.9, -29.2), (-8.3, -27.4), (-7.3, -25.3), (-12.1, -22.8), (-19.5, -19.1)]
    bay = [(8.8, 36.8), (7.9, 37.3), (8.8, 39.0), (9.1, 40.1), (9.2, 41.3), (8.9, 42.5), (8.4, 43.6), (7.6, 44.5), (6.6, 45.2), (5.4, 45.6), (4.2, 45.7),
           (3.0, 45.5), (1.9, 45.0), (1.0, 44.2), (0.3, 43.2), (-1.7, 39.2), (-3.9, 34.8), (5.4, 30.2)]
    p = [
        # The long range: aisles either side under lean-to roofs, the clerestory between them.
        slope([(-24.5, -16.5), (-19.5, -19.1), (2.5, 24.4), (-2.6, 26.9)], 0, 14.3, 0.8, 296.8),
        slope([(-12.1, -22.8), (-7.3, -25.3), (13.3, 16.0), (8.6, 18.4)], 0, 14.3, 0.8, 116.8),
        part(r([(-12.1, -22.8), (9.9, 20.6), (2.5, 24.4), (-19.5, -19.1)]), 0, 17.2),
        part(r([(-11.4, -23.4), (10.6, 20.2), (2.0, 24.7), (-20.2, -18.8)]), 17.2, 19.2, 1.7, 'hipped'),
        # The block over the old entrance, and the entrance wing with its balcony and hood.
        part(r([(13.3, 16.0), (17.4, 24.1), (11.7, 27.0), (7.6, 19.0)]), 0, 14.0, 0.5, 'hipped'),
        part(r([(13.3, 16.0), (18.2, 13.6), (24.3, 25.9), (13.8, 31.2), (11.7, 27.0), (17.4, 24.1)]), 0, 9.3),
        part(r([(13.0, 15.6), (18.4, 12.9), (25.0, 26.2), (13.8, 31.9), (11.7, 27.0), (17.4, 24.1)]), 9.3, 9.7),
        part(r([(20.0, 17.2), (21.6, 16.4), (24.2, 21.6), (22.6, 22.4)]), 3.7, 4.8),
        part(r([(20.2, 17.6), (21.4, 17.0), (23.6, 21.4), (22.4, 22.0)]), 7.2, 7.6),
        # The tower, its stepped roof, and the stair block and chimney on its south side.
        part(r([(2.5, 24.4), (8.9, 21.2), (15.2, 34.0), (8.8, 37.2)]), 0, 21.8),
        part(r([(1.8, 24.1), (9.2, 20.4), (15.9, 34.2), (8.5, 37.9)]), 21.8, 22.8, 0.7, 'hipped'),
        part(r([(4.8, 26.0), (8.7, 24.1), (12.8, 32.4), (8.9, 34.3)]), 22.4, 24.0, 1.0, 'hipped'),
        part(r([(2.5, 24.4), (5.4, 30.2), (0.6, 32.6), (-2.3, 26.8)]), 0, 17.6),
        part(r([(8.9, 21.2), (7.9, 19.2), (9.7, 18.3), (10.7, 20.3)]), 14.0, 20.0),
        # West of the tower the range turns its corner; below it stands the round bay with a small lantern.
        part(r([(2.5, 24.4), (5.4, 30.2), (-3.9, 34.8), (-5.3, 35.6), (-8.2, 29.8), (-2.6, 26.9)]), 0, 14.5, 1.0, 'hipped'),
        part(r(bay), 0, 9.8),
        part(s.circle(40.2, 3.6, 5.9), 9.8, 10.4, 0.5, 'cone'),
        part(s.circle(40.2, 3.6, 1.3, 16), 10.2, 11.8, 0.9, 'cone'),
        # The entrance drum: its flat top, the white crescent facing south, the hood over the door.
        part(r(drum), 0, 13.4),
        slope([(-24.4, -18.6), (-22.4, -19.6), (-19.2, -18.3), (-20.2, -17.8)], 13.4, 15.2, 1.7, 26.8),
        slope([(-22.4, -19.6), (-14.6, -23.6), (-12.2, -21.9), (-19.2, -18.3)], 13.4, 17.4, 3.8, 26.8),
        slope([(-14.6, -23.6), (-12.6, -24.6), (-10.6, -22.7), (-12.2, -21.9)], 13.4, 15.2, 1.7, 26.8),
        part(r([(-23.0, -32.0), (-18.4, -34.4), (-17.2, -31.6), (-21.6, -29.4)]), 3.4, 3.9),
        # The metal-clad pavilion on the street side.
        part(r([(-4.7, -20.1), (1.1, -8.4), (6.2, -11.0), (0.4, -22.7)]), 0, 6.0),
    ]
    outline = r([(-24.5, -16.5)] + drum[1:15] + [(-4.7, -20.1), (0.4, -22.7), (6.2, -11.0), (1.1, -8.4), (13.3, 16.0), (18.2, 13.6), (24.3, 25.9), (13.8, 31.2),
                 (15.2, 34.0), (8.8, 37.2)] + bay[1:17] + [(-5.3, 35.6), (-8.2, 29.8), (-2.6, 26.9)])
    # From the street: the long range on the left, the tower and the old entrance on the right.
    mark = ['.......####',
            '.......#.##',
            '.......####',
            '########.##',
            '#.#.#.#####',
            '###########',
            '#.#.#.#...#',
            '#######.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 262, 'g': mark}
