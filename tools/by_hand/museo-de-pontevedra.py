"""Museo de Pontevedra, the two buildings open to visitors: the Castelao building, Rua Padre Amoedo Carballo 3, by
Eduardo Pesquera and Jesus Ulargui (built 2004-2007, opened 4 January 2013), and the Sarmiento building, the old
Jesuit college (1658-1714, Pedro de Monteagudo), refitted by the same two architects and reopened in 2013.

Castelao is two things: a stone block of galleries with a bent street front, cut by three deep slots on the inner
side, with a slanting skylight box across its roof; and a long glass hall beside it. Two glass bridges cross the lane
from the hall to Sarmiento, a square of tiled ranges round a cloister with a second, smaller court on the east.

Sources: the museum's own page on its buildings (museo.depo.gal/en/museo/edificios) and its photograph of the glass
hall; the architects' photographs, street elevation and wooden model on ArchDaily (49983); two photographs of the
Sarmiento front on paxinasgalegas.es; the Spanish Catastro's building parts (9581401 and 9581402NG2998S); the IGN's
aerial photograph (PNOA) and 5 m surface model. Measured: the outlines (Catastro); the main roof levels, to about a
metre, from the surface model, which the elevation agrees with. All heights are above the lane between the buildings,
so Sarmiento's south front, where the street is some 3 m higher, looks taller than it is. Estimated: the skylight
box's edges and slope, the levels of the bridges, of the link between hall and galleries and of the slots and courts.
The church of San Bartolomeu, which shares Sarmiento's west wall, is not the museum's and is left out.

Frame: h.site(95.2, 42.433435, -8.642255): `along` runs east with the glass hall, `out` runs south to Sarmiento, in
metres. The point 42.433589, -8.641869 is inside the stone block.
"""


def draw(h):
    s = h.site(95.2, 42.433435, -8.642255)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    p = [
        # stone block: the band on the street, then four arms reaching south with slots between
        P(r([(-21.0, -22.8), (-19.7, -32.7), (-18.9, -40.8), (6.3, -37.2), (16.5, -35.8), (34.7, -41.7), (35.8, -28.9),
             (36.3, -22.8)]), 0, 19.2),
        P(r([(-21.0, -22.8), (-11.0, -22.8), (-10.8, -7.1), (-20.7, -7.0)]), 0, 17.4),
        P(s.box(-7.4, 3.1, -22.8, -7.2), 0, 19.2),
        P(s.box(6.7, 16.5, -22.8, -7.2), 0, 19.2),
        P(r([(20.1, -22.8), (36.3, -22.8), (37.6, -8.0), (20.3, -7.7)]), 0, 19.2),
        P(s.box(-10.9, -7.4, -22.8, -7.2), 0, 8.0),
        P(s.box(3.1, 6.7, -22.8, -7.2), 0, 8.0),
        P(s.box(16.5, 20.2, -22.8, -7.2), 0, 8.0),
        # skylight box, highest on the street side
        slope([(-17.5, -39.4), (16.4, -34.9), (32.2, -38.2), (32.8, -22.0), (-17.0, -26.0)], 19.2, 23.3, 2.8, 185.2),
        # glass hall: tall bar, lower strip on the lane, east stub, low courts and the link to the galleries
        P(r([(-20.8, -1.3), (-15.4, -0.2), (24.1, 0.2), (24.3, 8.0), (-20.7, 8.0)]), 0, 18.4),
        P(r([(-20.7, 8.0), (24.3, 8.0), (24.3, 10.0), (-6.7, 10.6)]), 0, 15.2),
        P(s.box(20.3, 24.1, -7.7, 0.2), 0, 17.4),
        P(s.box(-15.4, 20.3, -7.2, 0.0), 0, 4.5),
        P(s.box(3.2, 6.3, -7.2, 0.3), 4.5, 12.0),
        # bridges over the lane
        P(r([(-5.7, 10.5), (-1.7, 10.4), (-0.9, 15.2), (-4.9, 15.2)]), 8.2, 12.2),
        P(r([(17.1, 10.1), (21.0, 10.0), (20.7, 14.8), (16.7, 14.8)]), 4.2, 8.2),
    ]
    # Sarmiento: four ranges round the cloister, their roofs meeting on the corners
    nw, ne, se, sw = (-3.0, 14.7), (26.3, 14.2), (27.9, 54.0), (-2.0, 56.1)
    a, b, c, d = (-0.1, 29.4), (13.8, 28.8), (14.5, 43.2), (0.4, 43.8)
    p += [
        P(r([nw, ne, (26.9, 28.6), b, a, (-2.7, 29.4)]), 0, 14.6, 2.8, 'hipped'),
        P(r([b, (26.9, 28.6), (27.5, 43.0), c]), 0, 14.6, 2.8, 'gabled'),
        P(r([(-2.3, 43.8), d, c, (27.5, 43.0), se, sw]), 0, 14.6, 2.8, 'hipped'),
        P(r([(-2.7, 29.4), a, d, (-2.3, 43.8)]), 0, 11.8),
        # east side: corner block, court under glass, street range, wing with its gable to the street
        P(r([ne, (39.6, 13.4), (40.3, 25.2), (26.8, 26.0)]), 0, 14.4, 2.6, 'hipped'),
        P(r([(26.8, 26.0), (34.0, 25.6), (35.3, 41.2), (27.5, 41.6)]), 0, 8.4),
        slope([(34.0, 25.6), (40.6, 25.2), (42.3, 45.9), (35.7, 46.4)], 0, 12.8, 1.0, 95.2),
        P(r([(27.5, 41.6), (35.3, 41.2), (35.7, 46.4), (27.6, 46.9)]), 0, 12.2),
        P(r([(27.6, 46.9), (42.3, 45.9), (42.9, 53.0), (27.9, 54.0)]), 0, 14.8, 2.8, 'gabled'),
    ]
    return {
        'o': [r([(-21.0, -22.8), (-18.9, -40.8), (16.5, -35.8), (34.7, -41.7), (37.6, -8.0), (24.1, -7.7),
                 (24.3, 10.0), (-6.7, 10.6), (-20.7, 8.0)]),
              r([nw, (39.6, 13.4), (42.9, 53.0), sw])],
        'p': p,
        'v': 300,
        'g': [
            '##.......##',
            '###########',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '...#...#...',
            '.##########',
            '.#...###.##',
            '.#...###.##',
            '.##########',
        ],
    }
