"""Kemper Museum of Contemporary Art, 4420 Warwick Boulevard, Kansas City (Gunnar Birkerts, 1992-1994).

From OpenStreetMap's outline of the museum (way 132574831, named, with the porte-cochere roof as way 1587169343) and
photographs on Wikimedia Commons: "Kemper Museum of Contemporary Art.jpg" (the entrance front seen from Warwick
Boulevard, looking west, the American Century towers behind), "Kemper Museum of Contemporary Art, KC MO - general
view.JPG" (the tall folded prow over a plain concrete base) and "Kemper-museum1.jpg" (a side wall with the long pointed
eave and the skylight strip). Published: 23,200 sq ft, concrete, steel and glass, a central atrium with a 22-foot
(6.7 m) skylight and two side wings. Estimated from the photographs: the board-marked concrete walls at about 5.5 to
6 m, the stainless-clad folded roofs rising to about 10 to 11 m, the atrium roof and prow to about 12.5 m, the
porte-cochere at about 4.5 to 7 m. The two sharp points of the outline (north-east and south-west) are taken as the
projecting eaves the photographs show, so the walls stop short of them. `along` runs north and `out` runs east, in
metres from the pin, which lies inside the building.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def R(pts):                     # a ring from (east, north) points
        return s.ring([(n, e) for e, n in pts])

    north = [(-30.7, 0.5), (-29.5, 25.8), (-29.2, 35.2), (-20.2, 35.1), (-19.8, 40.1), (-6.2, 39.7), (-2.5, 35.1),
             (4.4, 25.6), (9.7, 29.2), (11.2, 33.3), (34.9, 38.3), (26.7, 27.1), (18.8, 5.3), (19.1, 1.9), (17.4, 1.7),
             (7.9, 0.5), (-15.4, -1.1), (-21.9, 7.2), (-28.3, 2.3)]
    south = [(7.9, 0.5), (5.8, -1.2), (3.9, -2.7), (3.5, -11.0), (3.3, -13.2), (-5.4, -19.8), (-10.3, -23.7),
             (-28.2, -39.9), (-24.8, -31.6), (-24.6, -16.8), (-24.8, -12.7), (-22.8, -11.8), (-23.0, -6.9),
             (-19.5, -6.6), (-15.4, -1.1)]
    # The walls, short of the two eave points.
    north_wall = [(-30.7, 0.5), (-29.5, 25.8), (-29.2, 35.2), (-20.2, 35.1), (-19.8, 40.1), (-6.2, 39.7), (-2.5, 35.1),
                  (4.4, 25.6), (9.7, 29.2), (24.0, 30.5), (18.8, 5.3), (19.1, 1.9), (17.4, 1.7), (7.9, 0.5),
                  (-15.4, -1.1), (-21.9, 7.2), (-28.3, 2.3)]
    south_wall = [(7.9, 0.5), (3.9, -2.7), (3.3, -13.2), (-10.3, -23.7), (-20.5, -30.0), (-24.7, -26.0),
                  (-24.6, -16.8), (-22.8, -11.8), (-23.0, -6.9), (-19.5, -6.6), (-15.4, -1.1)]
    p = []
    # Concrete base.
    p.append(part(R(north_wall), 0, 6.0))
    p.append(part(R(south_wall), 0, 5.5))
    # The roof edge, a thin metal band that runs out to the eave points.
    p.append(part(R(north), 5.4, 6.2))
    p.append(part(R(south), 5.0, 5.8))
    # The folded stainless roofs over the two wings.
    p.append(part(R([(-29.0, 3.0), (-28.0, 34.0), (-6.0, 38.0), (5.0, 27.0), (22.0, 27.0), (17.0, 3.0)]), 6.2, 10.5, 4.3, 'hipped'))
    p.append(part(R([(2.5, -2.0), (2.5, -12.5), (-10.0, -22.0), (-22.0, -27.0), (-22.5, -8.0), (-14.0, -1.0)]), 5.8, 9.0, 3.2, 'hipped'))
    # The skylight strip along the north wing.
    p.append(part(R([(-24.0, 18.0), (-23.5, 22.0), (14.0, 22.0), (13.0, 18.0)]), 9.0, 10.8))
    # The atrium in the middle, under its tall skylit roof, and the folded prow over the entrance.
    p.append(part(R([(-12.0, -6.0), (-12.0, 10.0), (6.0, 10.0), (6.0, -6.0)]), 6.0, 12.5, 4.0, 'pyramidal'))
    p.append(part(R([(2.0, -4.0), (2.0, 6.0), (12.0, 3.0)]), 6.0, 11.0, 4.0, 'skillion'))
    # The porte-cochere on Warwick Boulevard, its pointed roof on posts.
    canopy = [(3.5, -11.0), (5.0, -11.4), (8.4, -13.3), (10.8, -14.6), (13.5, -16.2), (18.3, -12.8), (17.7, -9.7),
              (16.9, -5.8), (16.4, -3.9), (17.0, -0.7), (17.4, 1.7), (7.9, 0.5), (3.9, -2.7)]
    p.append(part(R(canopy), 4.5, 7.0, 2.0, 'hipped'))
    for e, n in ((15.5, -12.5), (15.5, -2.0)):
        p.append(part(s.box(n - 0.4, n + 0.4, e - 0.4, e + 0.4), 0, 4.5))
    # One outline ring: the whole ground, north wing and south wing joined at the atrium.
    ring = [(7.9, 0.5), (5.8, -1.2), (3.9, -2.7), (3.5, -11.0), (3.3, -13.2), (-5.4, -19.8), (-10.3, -23.7),
            (-28.2, -39.9), (-24.8, -31.6), (-24.6, -16.8), (-24.8, -12.7), (-22.8, -11.8), (-23.0, -6.9),
            (-19.5, -6.6), (-15.4, -1.1), (-21.9, 7.2), (-28.3, 2.3), (-30.7, 0.5), (-29.5, 25.8), (-29.2, 35.2),
            (-20.2, 35.1), (-19.8, 40.1), (-6.2, 39.7), (-2.5, 35.1), (4.4, 25.6), (9.7, 29.2), (11.2, 33.3),
            (34.9, 38.3), (26.7, 27.1), (18.8, 5.3), (19.1, 1.9), (17.4, 1.7)]
    o = R(ring)
    # Its mark: the entrance front, the pointed canopy beside the folded roofs over a low wall.
    mark = ['...........',
            '....#......',
            '...###.....',
            '..#####....',
            '.#######...',
            '#########..',
            '###########',
            '###########',
            '.##.#######',
            '.##.#######']
    # Seen from Warwick Boulevard, as in the photographs: the camera looks west at the entrance.
    return {'o': [o], 'p': p, 'v': 275, 'g': mark}
