"""Villa Gyllenberg, Kuusisaarenpolku 11, Helsinki: Ane and Signe Gyllenberg's home on Kuusisaari, by Matti Finell, 1938, with the dining room of 1955, and
the art museum added to it, opened in 1980; the glazed entrance is a recent addition (Nomad arkkitehdit show the works on their site).

The yellow two-storey villa under a hipped tile roof, whose street side runs on under a lower metal roof with an open porch at the corner; a garden wing
with a roof terrace; low links; the gallery, turned five degrees from the villa, a flat roof with three saw-tooth skylights and one toward the sea, and
a hollow curved glass wall; and the flat entrance pavilion on the street side.

Villa and gallery are measured: the National Land Survey's open laser scans of 2015 and 2020 (kartat.kapsi.fi), over its aerial; OpenStreetMap way 97299146
agrees within half a metre but lacks the entrance. Above the drive in front: villa eaves 7.6 m and 6.6 on the street side, ridge 9.3, terrace 4.35, gallery
roof 4.2, skylights 6.2. The entrance is later than the scans: its plan is from the aerial, its height (3.75) and that of the dark shaft beside the villa
(6.6, a guess within half a metre) from a photograph fitted to the measured villa. The ground falls about 2 m at the gallery's far end, not
drawn. Left out: chimneys, railings, bay windows.

`along` runs north-east with the villa's street front (bearing 47), `out` to the street side; both from the villa's eastern corner, nearly.
"""


def draw(h):
    s = h.site(47, 60.184035, 24.852179)
    lon, lat = s.at(15.2, -5.1)
    t = h.site(52.3, lat, lon)                                              # the gallery's own frame
    P, box = h.part, s.box

    def slope(ring, base, low, high, toward):
        q = P(ring, base, high, round(high - low, 2), 'skillion')
        q[5] = toward
        return q
    curve = [(-10, -12.7), (-10.7, -12.1), (-11.8, -11), (-12.7, -10.2), (-13.3, -9.2), (-13.6, -8.3), (-13.6, -7.4)]
    bow = [(-8.4, -14.1), (-4.7, -14.2), (-3.5, -14.8), (-2.4, -15.8), (-1.6, -16.8), (-.9, -18.1), (-.8, -19.6)]
    p = [
        P(box(-16.1, -.3, -7.4, .5), 0, 7.5),                               # the villa
        P(box(-16.5, 0, -7.8, 0), 7.5, 9.3, 1.7, 'hipped'),
        slope(box(-11.1, -.2, .5, 3.6), 0, 6.4, 7.1, 137),                  # its street side, and the room over the porch
        slope(box(-14.7, -11.1, .5, 3.6), 3.3, 6.4, 7.1, 137),
        P(box(-14.7, -14.2, 2.9, 3.6), 0, 3.3),
        P(box(-11.6, -11.1, 2.9, 3.6), 0, 3.3),
        slope(box(-15, 0, 0, 3.9), 6.6, 6.65, 7.5, 137),
        P(box(-10, -5, -19.3, -7.4), 0, 4.35),                              # the garden wing with the terrace
        P(s.ring(curve + [(-10, -7.4)]), 0, 4.35),
        slope(box(-9.8, -4.3, -11.5, -7.4), 4.35, 6.6, 7.25, 317),          # the glazed room on the terrace
        P(box(-2.9, -.3, -8.4, -7.4), 4.3, 7.7),
        P(box(-5, 6.3, -20.9, -12), 0, 3.9),                                # the links
        P(box(-5, 6.3, -12, -5.6), 0, 4.3),
        P(s.ring([(6.3, -19.6), (7.9, -19.6), (7.6, -5.7), (6.3, -5.6)]), 0, 3),
        P(t.ring([(-8.4, .1)] + bow + [(14.5, -19.6), (14.5, -7.4), (12.3, -7.4), (12.3, 2.8), (5.75, 2.8), (5.75, 1.3), (0, 1.3), (0, .1)]), 0, 4.2),
        slope(t.box(-2.9, .45, -6.6, .1), 4.2, 4.25, 6.2, 232.3),           # the skylights: each an L, glazed to the north-east and the street
        slope(t.box(-7.7, .45, -3, .1), 4.2, 4.25, 6.2, 322.3),
        slope(t.box(2.4, 5.75, -8.5, 1.3), 4.2, 4.25, 6.2, 232.3),
        slope(t.box(.45, 5.75, -1.7, 1.3), 4.2, 4.25, 6.2, 322.3),
        slope(t.box(8.3, 11.6, -16.1, 2.8), 4.2, 4.25, 6.2, 232.3),
        slope(t.box(5.75, 11.6, -.2, 2.8), 4.2, 4.25, 6.2, 322.3),
        slope(t.box(.5, 11.6, -16.1, -12.9), 4.2, 4.25, 6.2, 142.3),
        P(s.ring([(-.2, -5.6), (7.6, -5.7), (15.2, -5.1), (15.6, 7.8), (3.3, 7.8), (3.3, 3), (-.2, 3)]), 0, 3.75),   # the entrance
        P(box(1.6, 3.3, 4.6, 7), 0, 2.7),
        P(box(-.2, 1.9, -3.5, 1), 3.75, 6.6),                               # the dark shaft
    ]
    o = s.ring([(-16.1, -7.4)] + curve[::-1] + [(-10, -19.3), (-5, -19.3), (-5, -20.9), (6.3, -20.9), (6.3, -19.6), (8.1, -19.7), (11.8, -19.7), (13.1, -20.2),
                (14.3, -21.1), (15.2, -22), (16, -23.2), (16.2, -24.7), (31.4, -23.3), (30.3, -11.1), (28.1, -11.3), (27.2, -1.2), (20.7, -1.8),
                (20.8, -3.3), (15.3, -3.8), (15.6, 7.8), (3.3, 7.8), (3.3, 3), (-.2, 3), (-.2, 3.6), (-14.7, 3.6), (-14.7, .5), (-16.1, .5)])
    g = ['...........',
         '.####......',
         '######.....',
         '######.....',
         '#.##.#.#.#.',
         '###########',
         '######.#.#.',
         '#.##.#.#.#.',
         '#.##.######']
    return {'o': [o], 'p': p, 'v': 352, 'g': g}
