"""Musee Eugene Boudin, Honfleur, place Erik-Satie: the neo-classical chapel of the Augustines' convent, inaugurated
in 1844 and the museum's home since 1924, with a modern building added in 1974.

The chapel has two slate-roofed arms at right angles and a round glazed lantern where they meet. The flat-roofed building
of 1974 runs from its east end down to the street, and a low entrance hall closes the court between them.

Sources: the national museum register (pop.culture.gouv.fr, M0661) and musees-normandie.fr for the history; visitors'
photographs of the court; OpenStreetMap's outline, which matches the cadastral plot (CZ 214); IGN's aerial photograph
and LiDAR HD heights. Measured, to about half a metre and from the level of the court: the outline and every roof
(chapel ridges 16.6 m, lantern 20.5 m, building of 1974 14.8 m, entrance 3.8 m). Estimated: the lantern's drum. The
ground climbs about 5 m from the street to the west side of the chapel; the drawing stands it all on the court's level.
The old building refitted for the museum in 1988 "against the choir of the chapel" is not named on any map found. The
taller convent wing that touches the chapel on the south lies on another plot, and is not drawn.

Frame: h.site(36, 49.4223, 0.23063): `along` runs north-east to the street, `out` runs south-east, in metres.
"""


def draw(h):
    s = h.site(36, 49.4223, 0.23063)
    P = h.part
    hall = [(3.9, -10.6), (3.9, -2.4), (-3.2, -2.4), (-3.3, -4.5), (-2.5, -8.1), (-2.5, -10.4)]
    p = [
        # the chapel: north arm, east arm, crossing and lantern
        P(s.box(-31.8, -22.7, -15.2, -2.6), 0, 16.6, 2.6, 'gabled'),
        P(s.box(-23.0, -3.0, -3.8, 5.2), 0, 16.7, 2.9, 'hipped'),
        P(s.box(-31.6, -22.2, -3.4, 5.5), 0, 18.6, 4.0, 'pyramidal'),
        P(s.circle(-25.9, 1.7, 3.2), 14.0, 20.5, 1.1, 'cone'),
        # staircase link and the building of 1974
        P(s.box(-3.0, 3.6, -2.0, 5.9), 0, 13.7),
        P(s.box(2.2, 4.7, 0.7, 5.0), 13.0, 16.4),
        P(s.box(3.6, 33.4, -2.7, 6.2), 0, 14.8),
        # entrance hall on the court
        P(s.ring(hall), 0, 3.8),
    ]
    out = [(-31.8, -15.2), (-22.7, -15.2), (-22.7, -3.8), (-3.3, -3.8), (-2.5, -8.1), (-2.5, -10.4), (3.9, -10.6), (3.9, -2.7), (33.4, -2.7), (33.4, 6.2), (3.6, 6.2), (-3.0, 5.9), (-3.0, 5.2), (-31.6, 5.5)]
    return {
        'o': [s.ring(out)],
        'p': p,
        'v': 185,
        'g': [
            '..###......',
            '.#####.....',
            '.#.#.#.....',
            '.#####.....',
            '#######....',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########',
            '###...#####',
            '###...#####',
        ],
    }
