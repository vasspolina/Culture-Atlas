"""Irish Museum of Modern Art, Dublin: the Royal Hospital Kilmainham (William Robinson, 1680 to 1687; the clock tower
and spire over the north front about 1701).

The museum has no building of its own: it occupies the old hospital for army pensioners, a quadrangle of four
two-storey ranges with a dormer attic under steep hipped roofs, round a square courtyard, and in the middle of the north
range the tower: a square stage, an octagonal clock and belfry stage, and a copper-clad spire. The north range holds
the Great Hall in its five middle bays, with the chapel to the east of it; the other three ranges, shallower, held the
pensioners' rooms over an arcade on the court side.

Sources: OpenStreetMap relation 21749 (outer ring and the courtyard ring, both kept here as they are mapped), the
National Inventory of Architectural Heritage survey 50080072 (two storeys and a dormer storey; the spire's copper
cladding), Archiseek (the tower's three stages), photographs of the north front and of the courtyard. The plan comes
from the mapped outline: about 89 m east to west and 94 m north to south, a court about 62 m square, the north range
about 18 m deep and the others about 13 m, and the pedimented middle of the north front standing out about 6 m. Heights
are not published and are estimated from the photographs: eaves 10 m (11 m on the north range), ridges 16 and 18 m, the
tower's square stage to 24 m, its octagon to 31 m and the spire's tip at 42 m.

`along` runs east (bearing 79) along the south range from the outer south-west corner; `out` runs south, so the north
range lies at out = -94 to -76 and the court between out = -76 and -13.
"""

OUTER = [[-6.300576, 53.342445], [-6.300705, 53.342836], [-6.30085, 53.343273], [-6.300354, 53.343331],
         [-6.300371, 53.343382], [-6.300046, 53.34342], [-6.300029, 53.34337], [-6.299531, 53.343428],
         [-6.299386, 53.342991], [-6.299257, 53.342601], [-6.300576, 53.342445]]
COURT = [[-6.300417, 53.342585], [-6.30051, 53.342863], [-6.300599, 53.343134], [-6.300119, 53.34319],
         [-6.299677, 53.343243], [-6.299586, 53.342971], [-6.299495, 53.342694], [-6.299945, 53.34264],
         [-6.300417, 53.342585]]


def draw(h):
    s = h.site(79, 53.342445, -6.300576)
    part = h.part
    p = [
        # North range: Great Hall, chapel and the master's quarters; deeper and a little taller.
        part(s.box(0, 89.3, -94.1, -75.7), 0, 18.0, 7.0, 'hipped'),
        # South, west and east ranges.
        part(s.box(0, 89.3, -13.4, 0), 0, 16.0, 6.0, 'hipped'),
        part(s.box(0, 13.2, -75.7, -13.4), 0, 16.0, 6.0, 'hipped'),
        part(s.box(75.7, 89.3, -75.7, -13.4), 0, 16.0, 6.0, 'hipped'),
        # The pedimented middle of the north front, standing forward.
        part(s.box(33.3, 55.3, -99.8, -94.0), 0, 15.0, 4.0, 'gabled'),
        # The tower over the entrance: square stage, octagonal clock stage, spire.
        part(s.box(40.5, 48.1, -92.0, -84.4), 0, 24.0),
        part(s.circle(44.3, -88.2, 3.4, 8), 24.0, 31.0),
        part(s.circle(44.3, -88.2, 2.6, 8), 31.0, 42.0, 11.0, 'cone'),
    ]
    # Its mark: the long north front with the tower and spire in the middle.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from the formal garden to the north, looking south at the north front.
    return {'o': [OUTER, COURT], 'p': p, 'v': 169, 'g': mark}
