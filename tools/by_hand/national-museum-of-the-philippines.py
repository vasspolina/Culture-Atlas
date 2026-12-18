"""National Museum of the Philippines, Manila: the National Museum of Fine Arts, the Old Legislative Building
(Ralph Harrington Doane and Antonio Toledo, designed 1918; layout changed by Juan Arellano; opened 16 July 1926;
destroyed February 1945 and rebuilt to the same dimensions from 1949).

The record's pin falls in the middle of this building, between its two courts; the museum's other two buildings
(Anthropology and Natural History) stand across Finance Road to the south. OpenStreetMap maps it as one multipolygon
(relation 61326, "National Museum of Fine Arts", old name Old Legislative Building) with the two courts as holes and a
single height of 32 m. That outline matches the Esri satellite view and is kept as drawn, read from the OpenStreetMap
API; the heights are set from the photographs instead.

Sources: four Wikimedia Commons photographs of the west front on Padre Burgos Avenue (one taken square on from Rizal Park,
two oblique, one at the portico and its red steps), and Esri World Imagery of the roof: hipped roofs on the wings round
the two courts, flat roofs on the four corner pavilions, a gabled roof on the central session hall that runs across the
building, a small porch with steps in the middle of the east side. Published: the architects and dates (Wikipedia). The
outline is OpenStreetMap's (about 108 by 61 m). Estimated from the square-on photograph, scaled by the 108 m front: the
wings' attic top at 20 m above the street (about 4.5 m of terrace and ground floor, then two storeys of columns and an
attic storey), the corner pavilions at 21.5 m with a low curved attic, the portico's attic at 22.5 m, the pediment's
base at 24.5 m and its apex at 28.5 m. The north annex seen in the satellite view lies outside the mapped outline and
is left out.

`along` runs north-north-east (bearing 15.7) down the west front, from the south end (along = -54) to the north end
(along = 54); `out` runs east-south-east, from the front on Padre Burgos Avenue (out = -32; the portico to -34.6) to the
east side towards Taft Avenue (out = 29).
"""

OUTER = [(9.0, -34.6), (9.0, -31.4), (37.9, -31.4), (37.9, -32.6), (52.5, -32.6), (52.5, -22.1), (54.4, -22.1),
         (54.4, 18.6), (52.8, 18.6), (52.8, 29.0), (38.1, 29.0), (38.1, 28.1), (9.2, 28.1), (9.2, 35.6), (-5.2, 35.6),
         (-5.2, 29.3), (-39.9, 29.3), (-39.9, 30.2), (-54.2, 30.2), (-54.2, -21.8), (-53.7, -21.8), (-53.7, -32.3),
         (-40.9, -32.3), (-40.9, -31.1), (-10.5, -31.1), (-10.6, -34.6)]
SOUTH_COURT = [(-14.6, -13.7), (-16.8, -13.7), (-16.8, -16.7), (-30.5, -16.7), (-30.5, 12.9), (-17.2, 12.9),
               (-17.2, 10.2), (-14.6, 10.2)]
NORTH_COURT = [(10.8, 10.2), (14.9, 10.2), (14.9, 12.5), (28.2, 12.4), (28.1, -16.0), (14.4, -15.9), (14.4, -13.4),
               (10.7, -13.4)]


def draw(h):
    s = h.site(15.7, 14.5869, 120.98126)
    part = h.part
    # The ground the building covers, without the east porch (drawn as its own part), and the two courts.
    body = OUTER[:13] + [(-5.2, 28.1)] + OUTER[15:]
    outline = [s.ring(OUTER), s.ring(SOUTH_COURT), s.ring(NORTH_COURT)]
    p = [[[s.ring(body), s.ring(SOUTH_COURT), s.ring(NORTH_COURT)], 0, 20.0, 0, '', None, 0]]
    # Low hipped roofs on the wings round the courts, behind the attic.
    p.append(part(s.box(-40, 38, -30, -17.5), 20.0, 21.5, 1.5, 'hipped'))     # west front wing
    p.append(part(s.box(-40, 38, 13.5, 27.5), 20.0, 21.5, 1.5, 'hipped'))     # east wing
    p.append(part(s.box(-53, -31.5, -20, 17), 20.0, 21.5, 1.5, 'hipped'))     # south end wing
    p.append(part(s.box(29, 53.5, -21, 17), 20.0, 21.5, 1.5, 'hipped'))       # north end wing
    # The four corner pavilions, a little higher, flat, with a low curved attic.
    for a0, a1, o0, o1 in ((-53.7, -40.9, -32.3, -20), (-54.2, -39.9, 17.5, 30.2),
                           (37.9, 52.5, -32.6, -20), (38.1, 52.8, 17.5, 29.0)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 21.5))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5), 21.5, 23.0, 1.5, 'round'))
    # The central session hall between the courts, under a gabled roof running across the building,
    # its pediment over the west portico.
    p.append(part(s.box(-10.5, 9.5, -28, 18), 0, 24.5))
    p.append(part(s.box(-10.5, 9.5, -28, 18), 24.5, 28.5, 4.0, 'gabled'))
    # The west portico: giant columns under an attic, standing out from the front.
    p.append(part(s.box(-10.5, 9.0, -34.6, -28), 0, 22.5))
    # The east porch with its steps.
    p.append(part(s.box(-5.2, 9.2, 28.1, 35.6), 0, 4.0))
    # Its mark: the long colonnaded front, the end pavilions, the pediment in the middle.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Padre Burgos Avenue and Rizal Park, looking east-south-east at the front.
    return {'o': outline, 'p': p, 'v': 106, 'g': mark}
