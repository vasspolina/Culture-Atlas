"""Kunsthalle Zürich in Löwenbräukunst, Limmatstrasse 268-270 (Löwenbräu brewery, 1897 onward; arts centre rebuilt by
Gigon/Guyer with Atelier WW, 2006-2012; east hall refitted 2022-2025). The Migros Museum shares the building and reuses
this drawing.

The art building is the west half of the Löwenbräu block, between Gerstenstrasse and the listed brewery main building:
the five-storey brick corner block on Limmatstrasse with the white storey Gigon/Guyer set on it for the Kunsthalle; a
second white top behind the street hall; the new white West Building at right angles along Gerstenstrasse, round a
roof patio; the tall hall in the yard with its sawtooth roof of solar panels; and the low two-storey brick hall along
Limmatstrasse with its glazed roof light, whose east end (No. 268, skylights renewed 2022-25) now holds Haus Konstruktiv.
The residential tower (Löwenbräu Black, 70 m), the red office building and the brewery main building are separate
buildings and are not drawn.

Sources: OpenStreetMap footprints (ways 373865159, 373865188, 373865186, 68614504), which match swisstopo's SWISSIMAGE
aerial; Gigon/Guyer's ground plan and long section; their photographs and Wikimedia Commons ones from Limmatstrasse.
Published: only the tower's 70 m, used to scale the section. Read off the section: West Building 24 m, yard hall 20.4 m.
Estimated from photographs, in proportion to those: brick cornice 16.3 m, low hall eaves 9.7 m, roof light 12.5 m,
plain east end 14.5 m, the slope of the white storey toward Gerstenstrasse.
`along` runs down Limmatstrasse from Gerstenstrasse (south-east, bearing 130.4); `out` runs from the yard toward the
street; the Limmatstrasse front is at out = 11.9, Gerstenstrasse at along = -21 to -27.
"""


def draw(h):
    s = h.site(130.4, 47.389401, 8.524889)
    part = h.part
    p = []
    brick, eave, light, top = 16.3, 9.7, 12.5, 24.0
    # The corner block on Limmatstrasse: brick to the cornice, then the white Kunsthalle storey, its roof falling in
    # steps toward Gerstenstrasse as the photographs show.
    corner = [(-20.8, 11.3), (-14.4, 11.9), (6.0, 11.9), (6.0, -11.3), (-23.3, -11.3)]
    p.append(part(s.ring(corner), 0, brick))
    p.append(part(s.ring([(-20.8, 11.3), (-16.0, 11.6), (-16.0, -11.3), (-23.3, -11.3)]), brick, 18.6))
    for a0, a1, z in ((-16.0, -9.5, 20.6), (-9.5, -3.5, 22.4), (-3.5, 6.0, top)):
        p.append(part(s.box(a0, a1, -11.3, 11.6), brick, z))
    # Behind the street hall: brick to the cornice and a second white top (the Migros Museum's end).
    p.append(part(s.box(6.0, 20.0, -11.3, 2.0), 0, brick))
    p.append(part(s.box(6.0, 20.0, -11.3, 2.0), brick, top))
    # The West Building along Gerstenstrasse, white, round a low roof patio.
    west = [(-10.0, -11.3), (-23.3, -11.3), (-25.0, -26.4), (-26.0, -35.6), (-26.9, -43.6), (-11.9, -44.5),
            (-11.6, -35.4), (-11.4, -28.2), (-10.0, -28.2)]
    p.append(part(s.ring(west), 0, top))
    p.append(part(s.box(-10.0, 2.9, -17.0, -11.3), 0, top))
    p.append(part(s.box(-10.0, 2.9, -28.2, -17.0), 0, 6.0))
    p.append(part(s.box(2.9, 6.0, -31.1, -11.3), 0, top))
    # The tall hall in the yard, flat-topped in the section, its sawtooth rows of solar panels as low ridges.
    yard = [(6.0, -11.3), (33.6, -12.1), (33.4, -17.0), (62.9, -17.1), (62.8, -31.3), (6.0, -31.1)]
    p.append(part(s.ring(yard), 0, 19.0))
    for a in range(8, 62, 6):
        p.append(part(s.box(a, a + 5.0, -29.5, -13.0), 19.0, 20.4, 1.4, 'gabled'))
    # The low brick hall along Limmatstrasse, two storeys on a plinth.
    hall = [(6.0, 11.9), (33.8, 11.8), (63.0, 11.7), (63.0, -8.0), (62.9, -17.1), (33.4, -17.0), (33.6, -12.1),
            (20.0, -12.1), (20.0, 2.0), (6.0, 2.0)]
    p.append(part(s.ring(hall), 0, eave))
    # Its glazed roof light on the west part, and the new skylight rows on the east part (No. 268).
    p.append(part(s.box(20.0, 37.0, 2.5, 9.0), eave, light))
    for a in range(38, 62, 5):
        p.append(part(s.box(a, a + 4.2, -7.0, 11.0), eave, light, light - eave, 'gabled'))
    # The plain three-storey end next to the brewery main building.
    end = [(63.0, 11.7), (73.7, 11.7), (74.0, 9.9), (73.9, -2.3), (76.9, -2.2), (77.1, -8.1), (63.0, -8.0)]
    p.append(part(s.ring(end), 0, 14.5))
    outline = [(-20.8, 11.3), (-14.4, 11.9), (9.1, 11.9), (33.8, 11.8), (73.7, 11.7), (74.0, 9.9), (73.9, -2.3),
               (76.9, -2.2), (77.1, -8.1), (63.0, -8.0), (62.9, -17.1), (62.8, -31.3), (2.9, -31.1), (2.9, -28.2),
               (-11.4, -28.2), (-11.6, -35.4), (-11.9, -44.5), (-26.9, -43.6), (-26.0, -35.6), (-25.0, -26.4),
               (-23.3, -11.3)]
    # Its mark: the corner seen from Limmatstrasse, the white storey with its sloping end on the brick block, the low
    # hall running off to the right.
    mark = ['....####...',
            '..######...',
            '.#######...',
            '.#######...',
            '.#.#.#.#...',
            '.#######...',
            '.#.#.#.####',
            '.##########',
            '.#.#.#.#.#.',
            '.##########',
            '###########']
    # Seen across Limmatstrasse from the south, looking north-north-east at the corner and the street front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 20, 'g': mark}
