"""Museum De Lakenhal, Oude Singel 32, Leiden.

The Laecken-Halle, the cloth hall Arent van 's-Gravesande built in 1640, stands behind an open forecourt on the Oude
Singel. The city made it a museum in 1874. Later parts: the Harteveltzaal (1890) and other top-lit halls behind it, the
Papevleugel of 1923 (the corner block and long wing on the Lange Scheistraat), and the 2016-2019 work: Julian Harrap
restored the old building and Happel Cornelisse Verhoeven added the new wing on the west side, which reaches the
Lammermarkt with a folded brick front. The old rear court got a glass roof and became the central hall.

Sources: nl.wikipedia (dates, the 2019 work); the 3D BAG (api.3dbag.nl, pand 0546100000034854, which covers the whole
complex, old and new) for the footprint and the height of each roof face, measured by laser; the PDOK aerial photograph
(Actueel_orthoHR) for which roof is which. Heights are the 3D BAG roof heights over the ground (ground at -0.16 m NAP),
rounded: ridges of the 1640 hall, the Papevleugel corner block and its long wing at 18 m, the new wing's flat roof at
19 m, the glass court at 8 m, the top-lit halls at 9 to 14 m. Eaves heights and the split of the small parts east of
the glass court are estimates. No facade detail.

Frame: `along` runs north up the building (bearing 2 degrees) from the Oude Singel front (along -17) to the Lammermarkt
front (along 65); `out` runs east, from the west wall (out -23.5) to the Lange Scheistraat (out 21). Origin at the pin.
The camera looks north at the forecourt front on the canal.
"""

OUTLINE = [(64.6, -0.4), (44.3, -0.4), (44.4, 18.9), (35.6, 18.7), (35.6, 21.2), (25.2, 21.2), (25.2, 20.5),
           (-5.6, 20.5), (-5.6, 21.2), (-16.0, 21.2), (-16.1, 7.5), (-16.5, 0.5), (-4.6, 0.3), (-4.6, -2.1),
           (-5.0, -2.5), (-5.2, -11.8), (-5.0, -14.4), (-16.9, -14.4), (-17.0, -23.2), (64.0, -23.5),
           (64.2, -20.9), (65.3, -18.9), (64.2, -17.0), (64.2, -16.3), (65.3, -14.3), (64.2, -12.4),
           (64.2, -11.7), (65.3, -9.7), (64.2, -7.8), (64.2, -7.1), (65.3, -5.1), (64.2, -3.2)]


def draw(h):
    s = h.site(2)
    P = h.part
    b = s.box
    parts = [
        # the 1640 cloth hall across the back of the forecourt: steep hipped roof, ridge east-west
        P(b(-5.5, 6.4, -18.4, 0.5), 0, 18, 7.5, 'hipped'),
        # low west wing of the forecourt
        P(b(-17, -5, -23.3, -14.4), 0, 9, 2, 'gabled'),
        # flat piece west of the hall
        P(b(-5, 4.5, -23.4, -18.4), 0, 12),
        # Papevleugel (1923): corner block on the Oude Singel with a flat-topped hipped roof
        P(b(-16.3, -1, 0.5, 20.8), 0, 18, 8.5, 'hipped'),
        # ... and its long wing up the Lange Scheistraat
        P(b(-1, 44.4, 9.5, 20.8), 0, 18, 7.5, 'hipped'),
        P(b(25.2, 35.6, 18.5, 21.2), 0, 11),
        # long low strip along the west wall
        P(b(-5, 64, -23.5, -20.6), 0, 9.5, 2.5, 'gabled'),
        # glass-roofed central hall (the old rear court)
        P(b(6.4, 19, -20.6, -1.2), 0, 8.2),
        # tall box on the west side of the court (stair and lift)
        P(b(4.4, 14.5, -18.4, -12.2), 0, 16.5),
        # parts between the court and the long wing
        P(b(6.4, 18.2, -1.2, 4.5), 0, 14),
        P(b(6.4, 18.2, 4.5, 9.5), 0, 12),
        # top-lit halls behind (Harteveltzaal and others)
        P(b(18.5, 40, -20.6, -14.3), 0, 9),
        P(b(18.5, 40, -14.3, -2.7), 0, 13.8, 6, 'hipped'),
        P(b(18.2, 27.7, -2.7, 9.5), 0, 11.8, 4.5, 'gabled'),
        P(b(27.7, 30.3, -2.7, 9.5), 0, 7.3),
        P(b(30.3, 39.8, -2.7, 9.5), 0, 11.8, 4.5, 'gabled'),
        # low link between the old halls and the new wing
        P(b(39.8, 44.3, -20.6, 9.5), 0, 8),
        # the 2019 wing on the Lammermarkt: flat roof at 19 m, sloping east side
        P(b(41.8, 64.2, -20.6, -1.8), 0, 19),
        P(b(41.8, 64.2, -1.8, -0.4), 0, 16),
        P(s.ring([(64.2, -20.9), (65.3, -18.9), (64.2, -17.0), (64.2, -16.3), (65.3, -14.3), (64.2, -12.4),
                  (64.2, -11.7), (65.3, -9.7), (64.2, -7.8), (64.2, -7.1), (65.3, -5.1), (64.2, -3.2)]), 0, 19),
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 2,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
