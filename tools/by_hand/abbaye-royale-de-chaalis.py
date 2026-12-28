"""Abbaye royale de Chaalis, Fontaine-Chaalis: the Jacquemart-Andre museum in the abbey's 18th-century main building (Jean
Aubert, begun in 1737, stopped for want of money in 1745), the ruin of the Cistercian abbey church, and the chapel of Sainte-Marie.

The main building is a long two-storey block under a hipped slate roof with two short wings at the back. Of the church there stand the
north transept with its tall stair turret, a side wall of the nave and a pier of the south transept. The chapel is tall and
narrow, with buttresses and a three-sided east end.

Sources: photographs from the air and from the lawn, on all sides (alamy.com, parc-oise-paysdefrance.fr, oise-valdoise.com,
icienregion.fr, mcalp.fr, mariages.net); culture.gouv.fr and Wikipedia's text in search results for the dates; OpenStreetMap for
two outlines; IGN's aerial photograph and LiDAR HD. Measured, to about half a metre: the outlines, main building 13.6 m at the
eaves and 20.2 m at the ridge, chapel 14.2 and 21 m, turret 26.6 m, transept walls 9.7 to 19.5 m, nave wall 6 m. Estimated: the two
shallow gables of the main building and the height of the buttresses. The knee-high remains of the rest of the church are not drawn.

Frame: h.site(72.3, 49.1480, 2.6864): `along` runs east-north-east with the main building, `out` runs south-south-east, from it
towards the ruin, in metres.
"""


def draw(h):
    s = h.site(72.3, 49.1480, 2.6864)
    P = h.part
    b = s.box
    r = s.ring

    def across(q):      # the ridge runs over the short side
        q[6] = 1
        return q

    house = [(-68.3, -51.7), (-52.0, -51.7), (-52.0, -40.1), (-9.4, -40.1), (-9.4, -51.7), (6.9, -51.7), (6.9, -23.6), (-68.3, -23.6)]
    chapel = [(53.3, 16.0), (66.5, 16.0), (70.3, 19.0), (70.3, 23.3), (66.5, 26.3), (53.3, 26.3)]
    p = [
        # main building
        P(b(-68.3, 6.9, -40.1, -23.6), 0, 20.2, 6.6, 'hipped'),
        P(b(-68.3, -52.0, -51.7, -23.6), 0, 20.2, 6.6, 'hipped'),
        P(b(-9.4, 6.9, -51.7, -23.6), 0, 20.2, 6.6, 'hipped'),
        across(P(b(-35.0, -26.4, -31.0, -23.2), 0, 16.0, 2.4, 'gabled')),
        across(P(b(-35.0, -26.4, -40.5, -33.0), 0, 16.0, 2.4, 'gabled')),
        # chapel of Sainte-Marie: nave, east end, buttresses
        P(b(53.3, 66.5, 16.0, 26.3), 0, 21.0, 6.8, 'gabled'),
        P(r([(66.5, 16.0), (70.3, 19.0), (70.3, 23.3), (66.5, 26.3), (62.7, 23.3), (62.7, 19.0)]), 0, 20.6, 6.4, 'pyramidal'),
    ]
    p += [P(b(a - 0.5, a + 0.5, o, o + 1.4), 0, 12.0) for o in (14.6, 26.3) for a in (54.0, 59.4, 63.6, 67.0)]
    # church: north transept
    p += [
        P(b(-8.5, 0.8, 21.7, 26.8), 0, 6.2),
        P(b(-8.2, 0.9, 28.2, 33.2), 0, 13.8),
        P(b(-7.4, 1.2, 26.8, 28.2), 0, 15.5),
        P(b(1.1, 3.9, 26.8, 30.6), 0, 26.6),
        P(b(1.1, 3.0, 30.6, 34.0), 0, 18.6),
        P(b(3.9, 6.5, 26.8, 28.2), 0, 18.4),
        P(b(6.5, 9.4, 26.8, 28.2), 0, 13.5),
        P(b(3.9, 9.9, 28.2, 33.2), 0, 9.7),
        P(b(9.9, 16.2, 27.0, 28.4), 0, 6.3),
        P(b(14.0, 15.6, 21.6, 27.0), 0, 6.0),
        # row of openings towards the crossing, and the chapel beside it
        P(r([(3.8, 33.2), (6.3, 32.8), (8.0, 35.2), (8.5, 39.4), (7.2, 39.4), (6.6, 36.0), (5.0, 35.4)]), 0, 19.5),
        P(b(7.6, 12.6, 36.6, 43.3), 0, 9.7),
        # west wall of the transept, side wall of the nave
        P(b(-8.7, -7.0, 33.2, 42.4), 0, 6.3),
        P(b(-29.4, -8.7, 41.0, 42.4), 0, 5.8),
    ]
    p += [P(b(7.2, 10.0, 71.4, 74.8), 0, 9.4)]      # standing pier of the south transept
    church = [(-29.4, 41.0), (-8.7, 41.0), (-8.7, 21.7), (0.8, 21.7), (1.1, 26.8), (16.2, 26.8), (16.2, 28.4), (9.9, 33.2), (12.6, 36.6),
              (12.6, 43.3), (7.6, 43.3), (6.3, 34.0), (-7.0, 33.2), (-7.0, 42.4), (-29.4, 42.4)]
    return {
        'o': [r(house), r(chapel), r(church), b(7.2, 10.0, 71.4, 74.8)],
        'p': p,
        'v': 20,
        'g': [
            '......#....',
            '......#....',
            '......#.#..',
            '......###..',
            '###...####.',
            '#####.####.',
            '#.#.#.#.##.',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
