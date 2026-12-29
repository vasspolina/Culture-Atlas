"""MAHB, Musee d'Art et d'Histoire Baron Gerard, Bayeux, 37 rue du Bienvenu: the former bishop's palace beside the
cathedral, 11th to 16th centuries, reopened as the museum in 2013.

Visitors enter by a three-storey house on the street with a lower house beside it. Behind lie a small garden and three
slate-roofed ranges round a court now covered by a flat-roofed hall. A long range runs on from the north-east
corner to the chapel of 1516-1531, with its three-sided end, on the far side of the Place de la Liberte.

Sources: the museum's plan leaflet and press kit (bayeuxmuseum.com), which settle what is the museum's; open street
photographs (Panoramax) of the entrance and of the passage by the cathedral; OpenStreetMap's outline from the
cadastre; IGN's aerial photograph and LiDAR HD heights. Measured, to about half a metre: the outline and every roof
(entrance house 14 m, lower house 9.6 m, ranges 14 to 16 m, long range 17 m, chapel 20 m, covered court 7 m).
The museum's own photograph shows the side on the Place de la Liberte. The town hall and the old law courts, which touch the
long range, and the two private houses on the street are not drawn.

Frame: h.site(118, 49.276070, -0.703480): `along` runs east-south-east from the street, `out` to the cathedral, in metres.
"""


def draw(h):
    s = h.site(118, 49.276070, -0.703480)
    P = h.part
    r = s.ring

    def slope(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q
    chapel = [(74.2, -21.0), (77.8, -21.2), (81.6, -21.5), (84.3, -18.9), (85.0, -15.5), (83.7, -12.8), (83.0, -11.6), (74.0, -11.7)]
    hall = [(2.4, -17.3), (9.4, -17.3), (9.4, -8.9), (21.2, -8.9), (21.2, 4.8), (0.8, 4.8), (-7.0, 4.4), (-7.0, 0.6), (7.4, 0.0), (7.4, -6.8), (2.4, -6.8)]
    p = [
        # entrance house on the street, and the lower house beside it
        slope([(-16.7, -6.7), (-11.4, -6.7), (-11.4, 1.2), (-16.7, 1.2)], 14.2, 4.4, 298),
        slope([(-11.4, -6.7), (-6.2, -6.7), (-6.2, 1.2), (-11.4, 1.2)], 14.2, 3.4, 118),
        slope([(-16.7, 1.2), (-13.0, 1.2), (-13.0, 10.2), (-16.5, 10.2)], 9.8, 2.4, 298),
        slope([(-13.0, 1.2), (-6.8, 1.2), (-6.8, 10.2), (-13.0, 10.2)], 9.8, 2.0, 118),
        # hall over the old court, with the arm beside the garden
        P(r(hall), 0, 6.9),
        # north, east and south ranges
        P(s.box(9.4, 45.0, -18.2, -9.0), 0, 15.9, 5.0, 'gabled'),
        slope([(20.8, -9.6), (27.9, -9.6), (27.9, 14.4), (20.8, 14.4)], 15.6, 7.4, 298),
        slope([(27.9, -9.6), (33.2, -9.6), (33.2, 14.3), (27.9, 14.4)], 15.6, 6.2, 118),
        P(s.box(0.7, 27.9, 4.8, 14.4), 0, 13.0, 3.8, 'gabled'),
        # the long range to the chapel
        P(r([(44.0, -18.4), (77.5, -21.3), (76.7, -11.7), (44.0, -8.4)]), 0, 16.9, 5.4, 'gabled'),
        P(r(chapel), 0, 20.2, 6.2, 'pyramidal'),
    ]
    out = [(-16.7, -6.7), (-6.2, -6.7), (-6.2, 0.6), (7.4, 0.0), (7.4, -6.8), (2.4, -6.8), (2.4, -17.3), (9.4, -17.3), (9.4, -18.2), (44.0, -18.4)] \
        + chapel[1:-1] + [(76.7, -11.7), (44.0, -8.4), (33.2, -8.4), (33.2, 14.3), (0.7, 14.4), (0.7, 4.8), (-6.8, 4.4), (-6.8, 10.2), (-16.5, 10.2)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 80,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '...........',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
        ],
    }
