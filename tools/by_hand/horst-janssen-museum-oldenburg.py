"""Horst-Janssen-Museum, Am Stadtmuseum 4-8, Oldenburg (opened November 2000): a long white hull, pointed to the north and rounded to the south,
that stands out over a set-back ground floor; a dark metal storey, narrower and with its roof tilted to the garden, sits on it like a deck. A
low glass foyer under the rounded end leads to the new Stadtmuseum of 2026, a separate brick tower that is not drawn here.

Measured: heights above the street, Lower Saxony's open 1 m surface model (white rim 10.1 m, metal roof 15.8 falling to 13.9, foyer 6.1, white
screen on the street side 13.4); plan, OpenStreetMap's parts, which lie on the state's aerial of March 2026 within about 0.3 m.
Worked out from photographs of the street side, scaled by those heights: underside of the hull 4.3 m, underside of the screen 7.6.
Estimated: where the foyer meets the Stadtmuseum (OpenStreetMap's line; the aerial has it in shadow). Left out: windows, lettering, mural, the older
houses to the north and the garden stairs.

`along` runs east (away from the street), `out` runs south.
"""


def draw(h):
    s = h.site(90, 53.1444, 8.21472)
    P = []

    def wall(ring, *z):
        P.append(h.part(s.ring(ring), *z))

    hull = [(-4.8, -33.9), (-6.1, -29.3), (-6.4, -28), (-7, -25.2), (-7.6, -21.3), (-7.9, -18.7), (-8, -17), (-8.2, -12.4), (-8.1, -8.8), (-7.8, -5), (-7.4, -1.9),
            (-6.9, 1.1), (-5.3, 7.6), (-5, 8.5), (-4.5, 10.2), (-3.5, 12.3), (-1.8, 13.6), (.3, 13.6), (2.3, 12.3), (3, 11), (4.6, 3), (9, -17.1), (9.6, -19.8),
            (10.1, -22.3), (8.1, -24.6), (-.2, -33.6), (-2.1, -35.6), (-3.1, -35.9), (-4, -35.6), (-4.5, -34.9)]
    ground = [(-3.6, 5.3), (-4.6, 1.2), (-5.1, -2.3), (-5.6, -5.9), (-5.9, -10.3), (-5.9, -14.4), (-5.6, -18.4), (-5.2, -22.1), (-4.8, -25), (-4.3, -27.5), (-3.9, -29.2),
              (-3.4, -31), (-2.9, -33), (-2.3, -33.8), (-1.1, -34.1), (-.2, -33.6), (8.1, -24.6), (10.1, -22.3), (9.6, -19.8), (9, -17.1), (4.6, 3)]
    deck = [(-3.4, -31), (-2.4, -31.9), (-1.5, -31.7), (7.8, -21.8), (7.5, -20.3), (6.9, -17.6), (1.9, 5.8), (1.2, 7.3), (0, 8.2), (-1.2, 8.4), (-2.2, 8.2), (-3, 7.3),
            (-3.6, 5.3), (-4.6, 1.2), (-5.1, -2.3), (-5.6, -5.9), (-5.9, -10.3), (-5.9, -14.4), (-5.6, -18.4), (-5.2, -22.1), (-4.8, -25), (-4.3, -27.5), (-3.9, -29.2)]
    wall(ground, 0, 4.3)
    wall(hull, 4.3, 10.1)
    q = h.part(s.ring(deck), 10.1, 15.8, 1.9, 'skillion')
    q[5] = 102
    P.append(q)
    # The white screen on the street side, the glass roof behind it, and a small one on the garden side.
    wall([(-8, -17), (-8.4, -17), (-8.3, -18.8), (-8.1, -21.4), (-7.4, -25.3), (-6.8, -28.1), (-6.5, -29.6), (-6.1, -29.3), (-7, -25.2), (-7.6, -21.3), (-7.9, -18.7)],
         7.6, 13.4)
    wall([(-5.6, -18.4), (-7.9, -18.7), (-7.6, -21.3), (-7, -25.2), (-6.4, -28), (-4.3, -27.5), (-4.8, -25), (-5.2, -22.1)], 10.1, 13.2)
    wall([(7.5, -20.3), (9.6, -19.8), (9, -17.1), (6.9, -17.6)], 10.1, 11.6)
    foyer = [(-4.5, 20.7), (5.2, 16.1), (7.3, 15), (5.9, 2.7), (4.6, 3), (-3.6, 5.3), (-5.1, 5.7), (-5, 8.5)]
    wall(foyer, 0, 6.1)
    o = s.ring(hull[:13] + [(-5, 8.5), (-4.5, 20.7), (5.2, 16.1), (7.3, 15), (5.9, 2.7)] + hull[20:])
    return {'o': [o], 'p': P,
            'v': 40,        # from the street, south-west, at the rounded end
            'g': ['...######..',
                  '..########.',
                  '..########.',
                  '###########',
                  '###########',
                  '###########',
                  '..#########',
                  '..####.#.#.',
                  '..####.#.#.']}
