"""Orange County Museum of Art, 3333 Avenue of the Arts, Costa Mesa (Morphosis, Thom Mayne; opened October 2022).

Sources: the OpenStreetMap way 1098117616 ("Orange County Museum of Art", height 17), Esri World Imagery at zoom 19
(positions below were measured on it at about 0.25 m a pixel), the photograph "OCMA Grand Opening 2022 01.jpg"
(Wikimedia Commons, taken from Argyros Plaza looking south), Wikipedia, and Architectural Record (2022).
Published: about 53,000 sq ft on three levels; a public roof terrace one storey up with an amphitheatre-like grand
stair overlooking the plaza; a skylit atrium 50 ft (15 m) high; galleries at street level with ceilings about 19.5 ft;
the north facade bows inward towards Richard Serra's Connector. Estimated: the terrace at 7.5 m, the stair's steps,
the west block at 14 m with its north head at 17 m (OSM's height), the cantilevered education box at 9 to 18 m, and
the low detached stair run on the plaza at 4.5 m.
The plan: a long block down the west side (galleries and offices, solar panels on its roof) with the atrium and the
glazed, cantilevered head at its north end; east of it the low gallery floor whose roof is the terrace, stepping
down towards the plaza in the grand stair, and a planted garden at its south end.
`along` runs north and `out` east, in metres from the pin; the outline is OpenStreetMap's.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):                    # (east, north) in metres
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # The west block, its sloping east wall in three steps falling to the south, and the tall head at the north end.
    p.append(part(box(-24.5, -10.0, -26.0, 35.6), 0, 14.0))
    p.append(part(ring([(-10.0, 22.0), (-6.4, 22.0), (-6.0, 35.6), (-10.0, 35.6)]), 0, 14.0))
    p.append(part(ring([(-10.0, 6.0), (-7.6, 6.0), (-6.4, 22.0), (-10.0, 22.0)]), 0, 12.0))
    p.append(part(ring([(-10.0, -8.6), (-8.6, -8.6), (-7.6, 6.0), (-10.0, 6.0)]), 0, 10.0))
    p.append(part(box(-24.5, -10.0, 35.6, 54.2), 0, 17.0))
    # The atrium's glass where it rises east of the block, and the education box cantilevered over the entrance.
    p.append(part(ring([(-10.0, 35.6), (-6.0, 35.6), (-3.4, 45.5), (-10.0, 46.5)]), 0, 15.0))
    p.append(part(box(-10.0, -2.2, 46.5, 54.2), 9.0, 18.0))
    # The low gallery floor, its roof the terrace, at 7.5 m from the garden to the top of the grand stair.
    p.append(part(ring([(-10.0, -31.0), (26.4, -31.0), (26.4, 30.0), (-6.4, 30.0), (-6.8, 22.0), (-8.6, -8.6), (-10.0, -8.6)]), 0, 7.5))
    # The grand stair: the terrace stepping down northwards to the bowed parapet over the plaza.
    bow = [(26.4, 53.1), (21.9, 53.2), (21.4, 43.8), (18.5, 44.1), (13.3, 42.6), (6.4, 41.0), (1.3, 41.0), (-3.4, 43.5)]
    p.append(part(ring([(-5.9, 30.0), (26.4, 30.0)] + bow), 0, 5.1))
    for i, n1 in enumerate((40.0, 37.5, 35.0, 32.5)):
        p.append(part(ring([(-5.9, 30.0), (26.4, 30.0), (26.4, n1), (-5.4, n1)]), 5.1 + 0.6 * i, 5.7 + 0.6 * i))
    # The detached lower run on the plaza, rising southwards like seating towards the bowed facade.
    p.append(part(ring([(-0.9, 49.5), (4.0, 46.5), (22.7, 47.5), (22.7, 54.5), (4.0, 53.0)]), 0, 1.5))
    p.append(part(ring([(1.5, 48.0), (4.0, 46.5), (22.7, 47.5), (22.7, 51.5), (4.0, 50.5)]), 1.5, 3.0))
    p.append(part(box(4.0, 22.7, 46.8, 49.2), 3.0, 4.5))

    # The ground the building covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(-25.9, 53.8), (-20.5, 54.0), (-6.8, 47.2), (-3.4, 43.5), (1.3, 41.0), (6.4, 41.0), (13.3, 42.6),
               (18.5, 44.1), (21.4, 43.8), (21.9, 53.2), (26.2, 53.1), (26.4, -31.0), (-16.2, -29.7), (-16.5, -26.1),
               (-26.1, -25.7), (-26.4, 25.7)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the view from the plaza, the long low band with the stair at left, the tall head with its glass box at right.
    mark = ['......#####',
            '.....##..##',
            '....###..##',
            '...####.###',
            '..#########',
            '###########',
            '###########',
            '##..#######']
    # Seen from Argyros Plaza, as in the photograph: the camera looks south at the bowed north front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 170, 'g': mark}
