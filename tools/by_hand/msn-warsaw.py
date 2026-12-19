"""Muzeum Sztuki Nowoczesnej w Warszawie (MSN), Warsaw: the white museum on the east edge of Plac Defilad, along
ul. Marszałkowska, facing the Palace of Culture and Science.

Thomas Phifer and Partners (competition 2014, built 2019 to 2024, opened 25 October 2024). A long box of white
architectural concrete, raised on a low arcade of square piers over a glazed ground floor that is set back about 6 m
behind them; two gallery levels above, marked outside by a recessed band of clerestory windows between them; a flat
roof with one glazed lantern and two small roof lights over the top-lit upper galleries. At the north-west corner a
separate slender white tower, the "Kinomuzeum", holds the stair down to the basement cinema. The TR Warszawa theatre,
by the same architects, is still being built on the plaza to the west and is not drawn.

Sources: OpenStreetMap (the museum outline, way 944207076, its parts and piers, ways 1329680135 to 1329680167, and the
tower, way 1186504684); the city's page (plan about 104 by 40 m: published); Architectural Record (ground floor
plus two gallery levels, base arcade, clerestory band, top-lit upper rooms); photographs on Wikimedia Commons: from
ul. Marszałkowska at the south-east corner (August 2025), from Plac Defilad on the west (2024), and two aerial views
from the Palace of Culture terrace (2025).

Published: plan 104 by 40 m (the mapped outline measures 104.2 by 40.0 m, and is kept). Estimated: the overall
height of 26 m (OpenStreetMap's tag; from the aerial views about 24 to 26 m), the clerestory band at 12.5 to 13.8 m
(OpenStreetMap, which agrees with the photographs), the arcade's clear height of about 3.2 m (OpenStreetMap gives
5 m, but the piers measure about a ninth of the facade height in all three photographs), the tower at 24 m (it reads
a little lower than the museum's parapet in both views that show it; OpenStreetMap says 26 m), and the roof lights'
places and sizes from the aerial views.

Frame: the origin is the south-west corner of the outline; `along` runs north-north-west (340 degrees) up the long
facades, 0 at the south end and 104.2 at the north end; `out` runs east-north-east, 0 on the plaza (west) facade and
40 on the Marszałkowska (east) facade.
"""

LAT, LON = 52.232593, 21.00899
L, W = 104.2, 40.0          # the mapped outline
ARCADE = 3.2                # underside of the box over the ground floor
TOP = 26.0

# square piers of the arcade, (along0, along1), on the west row (out 1.1 to 4.1) and the east row (out 35.9 to 38.9)
PIERS_W = [(1.0, 1.9), (10.6, 11.5), (17.6, 18.6), (25.2, 26.1), (36.2, 37.2), (44.2, 45.2), (51.2, 52.2),
           (62.2, 63.2), (70.2, 71.2), (78.2, 79.2), (84.2, 85.2), (91.3, 92.2), (102.3, 103.3)]
PIERS_E = [(1.0, 2.0), (10.7, 11.7), (17.7, 18.7), (25.2, 26.1), (36.2, 37.3), (44.1, 45.2), (51.3, 52.2),
           (62.3, 63.2), (70.2, 71.3), (78.3, 79.2), (91.3, 92.3), (102.4, 103.4)]


def draw(h):
    s = h.site(340.0, LAT, LON)
    P = h.part
    outline = s.box(0, L, 0, W)
    parts = [
        P(s.box(6.0, 98.3, 5.9, 34.0), 0, ARCADE),             # glazed ground floor, set back behind the piers
        P(outline, ARCADE, 12.5),                               # lower gallery level
        P(s.box(0.6, L - 0.6, 0.7, W - 0.7), 12.5, 13.8),       # recessed band of clerestory windows
        P(outline, 13.8, TOP),                                  # upper gallery level
        P(s.box(44, 53, 15.5, 21.5), TOP, TOP + 1.2),           # glazed roof lantern over the stair
        P(s.box(62, 66, 24, 28), TOP, TOP + 0.6),               # small roof lights
        P(s.box(21, 25, 12, 16), TOP, TOP + 0.6),
        P(s.box(106.1, 116.7, -7.1, 3.4), 0, 24.0),             # the Kinomuzeum stair tower
    ]
    parts += [P(s.box(a0, a1, 1.1, 4.1), 0, ARCADE) for a0, a1 in PIERS_W]
    parts += [P(s.box(a0, a1, 35.9, 38.9), 0, ARCADE) for a0, a1 in PIERS_E]
    parts += [P(s.box(100.3, 103.4, 15.4, 16.4), 0, ARCADE), P(s.box(100.3, 103.3, 28.0, 28.9), 0, ARCADE),
              P(s.box(0.9, 4.0, 13.1, 14.1), 0, ARCADE), P(s.box(0.9, 3.9, 28.0, 29.0), 0, ARCADE)]   # end piers
    return {
        'o': [outline, s.box(106.1, 116.7, -7.1, 3.4)],
        'p': parts,
        'v': 70,        # from the plaza, looking east-north-east at the west facade, the tower on the left
        'g': [
            '.##########',
            '###########',
            '#####..####',
            '###########',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
