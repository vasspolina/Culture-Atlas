"""Almaty Museum of Arts, Al-Farabi and Nazarbayev Avenues, Almaty (Chapman Taylor; built 2022 to 2025, opened 2025).

Two interlocking L-shaped volumes, one clad in Jura limestone and one in aluminium, round a glass-roofed atrium
called Art Street (published height 18 m). The sources are the building's Wikipedia article, the opening photographs on
designboom (Sept. 2025: the north-east plaza with the Plensa head, the aluminium canopy by the fountain) and Esri
aerial imagery. Those sources describe a new building, not a converted factory. OpenStreetMap maps the building
(way 1348663141) with eight parts and colours that match the
photographs: stone in the north and west wings and a small block on the plaza, aluminium in the south block, the east
range and the canopy. Their rings are kept here, but OSM gives every part 10 to 12 m and the canopy 3 m. The heights
here are estimated from the photographs, scaled by the entrance doors and the atrium: the stone wings 18 m, the
aluminium east range 19 m with its cube cantilevered over the entrance to 22 m, the canopy's roof 6 to 9 m on legs.
Coordinates are metres east and north of the pin, which sits on the atrium. The building shows its north-east face to
the plaza, with the stone loggia block, the aluminium cube and the long stone wing that runs west along Al-Farabi.
"""

OUTLINE = [(-44.7, 46.7), (-44.5, 41.5), (-44.0, 27.3), (-43.3, 8.1), (-55.8, -14.1), (-41.7, -17.1), (-42.0, -31.0),
           (-28.0, -32.8), (-26.6, -21.9), (44.1, -42.8), (46.2, -19.2), (49.9, -20.7), (49.7, -40.5), (72.7, -51.0),
           (71.9, -42.1), (60.7, -34.7), (57.8, -19.9), (52.7, -12.6), (47.0, -10.3), (47.7, -2.4), (48.3, 4.4),
           (62.7, 2.4), (64.0, 20.9), (50.6, 23.5), (51.4, 34.7), (46.5, 34.6), (36.4, 34.4), (35.4, 26.3),
           (24.0, 27.3), (21.1, 28.1), (6.3, 32.2), (1.1, 33.7), (-2.8, 34.9), (-28.7, 42.2)]
NORTH_STONE = [(-44.7, 46.7), (-28.7, 42.2), (-2.8, 34.9), (1.1, 33.7), (6.3, 32.2), (21.1, 28.1), (24.0, 27.3),
               (35.4, 26.3), (33.6, 10.6), (-26.1, 18.9)]
WEST_STONE = [(-42.0, -31.0), (-28.0, -32.8), (-26.6, -21.9), (-26.2, 5.7), (-26.1, 18.9), (-44.7, 46.7), (-44.5, 41.5),
              (-44.0, 27.3), (-43.3, 8.1), (-41.7, -17.1)]
ATRIUM = [(-26.1, 18.9), (-26.2, 5.7), (31.0, -11.2), (33.6, 10.6)]
SOUTH_ALU = [(-26.6, -21.9), (44.1, -42.8), (31.0, -11.2), (-26.2, 5.7)]
EAST_ALU = [(44.1, -42.8), (46.2, -19.2), (47.0, -10.3), (47.7, -2.4), (48.3, 4.4), (50.6, 23.5), (51.4, 34.7),
            (46.5, 34.6), (36.4, 34.4), (35.4, 26.3), (33.6, 10.6), (31.0, -11.2)]
WEST_SLOPE = [(-41.7, -17.1), (-43.3, 8.1), (-55.8, -14.1)]
LOGGIA = [(50.6, 23.5), (48.3, 4.4), (62.7, 2.4), (64.0, 20.9)]
CANOPY = [(46.2, -19.2), (47.0, -10.3), (52.7, -12.6), (57.8, -19.9), (60.7, -34.7), (71.9, -42.1), (72.7, -51.0),
          (49.7, -40.5), (49.9, -20.7)]


def draw(h):
    s = h.site(90)           # along = east, out = south

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    part = h.part
    p = []
    # The limestone L: the long wing on Al-Farabi and the west wing.
    p.append(part(ring(NORTH_STONE), 0, 18.0))
    p.append(part(ring(WEST_STONE), 0, 18.0))
    # Art Street, the glass-roofed atrium between the two Ls.
    p.append(part(ring(ATRIUM), 0, 16.5))
    # The aluminium L: the south gallery block and the east range on the plaza.
    p.append(part(ring(SOUTH_ALU), 0, 15.0))
    p.append(part(ring(EAST_ALU), 0, 19.0))
    # The aluminium cube with its framed window, cantilevered north over the entrance.
    p.append(part(box(35, 52, 22, 39), 6.0, 22.0))
    # The low faceted aluminium piece on the west side.
    p.append(part(ring(WEST_SLOPE), 0, 9.0))
    # The stone block with the deep loggia, its upper floors oversailing a recessed glazed ground floor.
    p.append(part(box(50, 61, 6, 20), 0, 6.0))
    p.append(part(ring(LOGGIA), 6.0, 18.5))
    # The pointed aluminium canopy by the fountain: a roof on splayed legs.
    p.append(part(ring(CANOPY), 6.0, 9.0))
    for e, n in ((48, -20), (55, -18), (70, -48), (51, -39)):
        p.append(part(box(e - 1.2, e + 1.2, n - 1.2, n + 1.2), 0, 6.0))
    o = ring(OUTLINE)
    # Its mark: the plaza face, the loggia block, the higher cube, and the long stone wing running off to the right.
    mark = ['....####...',
            '....#..#...',
            '###.#..#...',
            '#.#.#..####',
            '#.#.#######',
            '##########.',
            '###########',
            '###########']
    # Seen from the plaza to the north-east: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
