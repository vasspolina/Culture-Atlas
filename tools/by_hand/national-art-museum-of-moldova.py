"""National Art Museum of Moldova, Chișinău: its main building at str. 31 August 1989 nr. 115, the former girls'
gymnasium of Princess Natalia Dadiani (Alexandru Bernardazzi, 1900-1901; eclectic with Florentine Gothic detail;
restored 2014-2016). The pin sits on this building. The museum's other house, the Herța villa (Henrik Lonsky,
1903-1905, Ștefan cel Mare 115), stands about 860 m to the north-west and is not drawn here.

Sources: ro.wikipedia "Clădirea fostului gimnaziu pentru fete fondat de principesa N. G. Dadiani" (T-shaped plan,
aligned to the street; two storeys on a basement, "2,5 etaje"; symmetric facade of nine axes with a large central
risalit under a pyramidal roof carrying an open lookout (foișor), and two lateral risalits; the left wing older, the
right wing a two-level addition of the 1970s built symmetric to it); the OpenStreetMap outline (way 75517098), kept
as it is; Commons photographs "Gimnazjum Dadiani Kiszyniów.jpg" (the facade from the street), the AIRM restoration
photographs of Oct 2015 (the lookout over the entrance) and Sep 2016 (the facade at night, with the lower left wing);
Esri aerial imagery (red tiled roofs over the central block, a grey rear block, lower wings either side).
Published: the plan form, storeys and arrangement. Estimated from the photographs: every height (main cornice 13.5 m,
lateral risalits 15 m, central risalit 16 m under a 3.5 m pyramid, lookout to 21 m, wings 11 m, rear block 12 m).

Frame: `along` runs south-east along the 31 August 1989 street front from the outline's north-west street corner;
`out` runs south-west, away from the street, into the plot.
"""


def draw(h):
    s = h.site(134.6, 47.0219126, 28.8302331)
    P = h.part
    # the OpenStreetMap outline of way 75517098, as (along, out) in this frame
    ring = [(93.8, -0.1), (93.9, 16.1), (58.3, 16.1), (58.1, 52.4), (38.2, 52.5), (38.4, 16.0), (27.7, 16.3),
            (27.8, 20.0), (24.2, 19.9), (24.1, 38.7), (28.1, 38.8), (28.3, 52.5), (1.8, 52.7), (1.8, 50.2),
            (-1.8, 50.0), (-1.8, 45.1), (-7.2, 44.9), (-6.7, 26.5), (2.2, 26.8), (2.0, 34.4), (8.6, 34.4),
            (8.4, 40.2), (12.4, 40.4), (12.7, 13.7), (-0.2, 13.8), (0.0, 0.0), (4.5, 0.0), (4.5, 0.5), (23.4, 0.5),
            (23.4, 0.0), (27.8, 0.0), (27.8, 3.0), (41.0, 3.0), (40.9, -0.1), (55.7, -0.1), (55.6, 3.0), (68.8, 3.0),
            (68.7, -0.1), (72.9, -0.1), (72.9, 0.4), (89.5, 0.4), (89.5, -0.1)]
    outline = [s.ring(ring)]
    rear_left = [(27.7, 13.8)] + ring[6:24] + [(12.7, 13.8)]
    parts = [
        # Bernardazzi's block: wings either side of the centre, two tall storeys on a basement, low hipped roofs
        P(s.box(27.8, 41.0, 3.0, 16.0), 0, 16, 2.5, 'hipped'),
        P(s.box(55.6, 68.8, 3.0, 16.0), 0, 16, 2.5, 'hipped'),
        # lateral risalits at the ends of the old facade, with raised parapets
        P(s.box(23.4, 27.8, 0.0, 16.0), 0, 15),
        P(s.box(68.8, 72.9, 0.0, 16.0), 0, 15),
        # central risalit under its pyramidal roof, and the open lookout over the entrance
        P(s.box(41.0, 55.7, -0.1, 16.0), 0, 19.5, 3.5, 'pyramidal'),
        P(s.box(46.3, 50.4, 0.4, 4.6), 16, 21, 1.5, 'pyramidal'),
        # the T's stem behind the centre (staircase and halls)
        P(s.box(38.3, 58.2, 16.0, 52.4), 0, 12, 2.5, 'hipped'),
        # the older left wing and its rear buildings round a yard; the 1970s right wing, two levels
        P(s.box(0.0, 23.4, 0.0, 13.8), 0, 11, 2, 'hipped'),
        P(s.ring(rear_left), 0, 10),
        P(s.box(72.9, 93.9, -0.1, 16.1), 0, 11, 2, 'hipped'),
    ]
    g = ['.....#.....',
         '....###....',
         '....#.#....',
         '...#####...',
         '...#####...',
         '.#.#####.#.',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.###.#.#']
    return {'o': outline, 'p': parts, 'v': 225, 'g': g}
