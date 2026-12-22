"""Georgian National Museum, Tbilisi: its head building, the Simon Janashia Museum of Georgia, 3 Rustaveli Avenue
(Nikolay Severov; designed from 1910 on the site of an older building by A. Zaltsman, finished in the 1920s; the heritage
register and OpenStreetMap give 1927).

The museum is a block of wings round a planted court on the east side of Rustaveli Avenue. The front wing runs the
length of the avenue in grey stone, three tall storeys over a high plinth, with pilasters, a row of arched windows on
the top floor and, at the middle, the entrance under a giant round arch that stands above the cornice. A taller wing
closes the north end; a long hall block with a low hipped roof stands across the court on the east side, with an office
block at its south-east corner and small blocks of four to six storeys at the north-east corner.

Sources: OpenStreetMap (the building outline, way 1373529138, and its parts: the 1927 front wing, way 78004749, 5
levels; north wing 7 levels; east block 3 levels; south-east block 6 levels; north-east blocks 4, 5 and 6 levels);
Esri World Imagery seen from above (the court with its trees, the hipped roof of the east block, the red roofs at the
north-east and south-east corners, the entrance bay on the front); Wikimedia Commons photographs of the front from the
avenue ("Rustaveli3.jpg", "Rustaveli museum.jpg", "Rustaveli St, Tbilisi (50503438286).jpg" and others in Category:Main
building of the Georgian National Museum), which show the arch, the storeys and the cornice. The plan comes from the
mapped outline and parts, which agree with the aerial view. No heights are published: all are estimated, from the
mapped levels at about 3.5 to 4 m each and from the photographs (front wing 19 m to the cornice, the arch bay 24 m,
north wing 22 m, east hall block 15 m plus a 4 m hipped roof).

Positions are in metres from the pin, `along` east and `out` south (a frame at bearing 90), so the mapped corners,
taken as east/north metres, are used as (east, -north). The avenue front runs north-north-west, bearing about 333;
the front looks west-south-west, so the camera looks east-north-east. The pin stands on the front wing, by the
entrance bay.
"""

OUTLINE = [
    (27.0, 36.5), (45.5, 46.0), (80.0, -18.9), (61.2, -28.0), (43.1, -36.8), (19.7, -48.4), (19.0, -48.7), (11.8, -34.5),
    (-5.8, 0.2), (-18.8, 25.9), (-29.5, 47.0), (-21.7, 51.1), (-13.3, 55.4), (-11.5, 51.8), (2.2, 58.7), (0.8, 61.3),
    (5.2, 63.5), (11.0, 66.4), (12.3, 63.7), (21.4, 68.4), (26.7, 71.1), (31.9, 73.7), (40.9, 55.9), (35.6, 53.3),
    (30.3, 50.7), (-2.9, 34.4), (28.9, -26.5), (35.9, -22.8), (35.2, -21.5), (52.8, -12.5), (39.5, 12.3), (38.3, 11.7),
    (34.7, 18.5), (36.1, 19.2)]
FRONT = [(-29.5, 47.0), (19.0, -48.7), (19.7, -48.4), (43.1, -36.8), (35.9, -22.8), (28.9, -26.5), (-2.9, 34.4),
         (-11.5, 51.8), (-13.3, 55.4)]
NORTH = [(30.3, 50.7), (-2.9, 34.4), (-11.5, 51.8), (2.2, 58.7), (12.3, 63.7), (21.4, 68.4)]
NE_4 = [(2.2, 58.7), (0.8, 61.3), (11.0, 66.4), (12.3, 63.7)]
NE_5 = [(26.7, 71.1), (35.6, 53.3), (40.9, 55.9), (31.9, 73.7)]
NE_6 = [(26.7, 71.1), (35.6, 53.3), (30.3, 50.7), (21.4, 68.4)]
EAST = [(45.5, 46.0), (80.0, -18.9), (61.2, -28.0), (52.8, -12.5), (39.5, 12.3), (38.3, 11.7), (34.7, 18.5),
        (36.1, 19.2), (27.0, 36.5)]
SOUTHEAST = [(35.2, -21.5), (52.8, -12.5), (61.2, -28.0), (43.1, -36.8), (35.9, -22.8)]

CORNICE = 19.0       # the front wing to its cornice on the avenue


def draw(h):
    e = h.site(90)                       # along = east, out = south
    part = h.part

    def ring(pts):
        return e.ring([(x, -y) for x, y in pts])

    # The front wing in its own frame, along the avenue (bearing 333, `along` north-north-west, `out` east-north-east
    # into the block), for the entrance bay.
    f = h.site(333)
    p = []
    p.append(part(ring(FRONT), 0, CORNICE))
    # A low parapet band set back along the top of the front wing.
    a0, o0 = f.of(e.at(19.0, 48.7))      # the south front corner
    a1, o1 = f.of(e.at(-29.5, -47.0))    # the north front corner
    p.append(part(f.box(a0 + 2, a1 - 2, o0 + 1.5, o0 + 14), CORNICE, CORNICE + 1.2))
    # The entrance bay: the giant arch rising above the cornice, a little forward of the front, by the pin.
    ab, ob = f.of(e.at(0, 0))
    p.append(part(f.box(ab - 9, ab + 9, o0 - 1.2, o0 + 16), 0, 22.0))
    p.append(part(f.box(ab - 6.5, ab + 6.5, o0 - 1.2, o0 + 4), 22.0, 24.0, 2.0, 'round'))
    # The north wing and the small blocks at the north-east corner.
    p.append(part(ring(NORTH), 0, 22.0))
    p.append(part(ring(NE_4), 0, 15.0))
    p.append(part(ring(NE_6), 0, 21.0, 2.5, 'hipped'))
    p.append(part(ring(NE_5), 0, 18.0, 2.5, 'hipped'))
    # The east hall block across the court, with its low hipped roof, and the office block at its south-east corner.
    p.append(part(ring(EAST), 0, 19.0, 4.0, 'hipped'))
    p.append(part(ring(SOUTHEAST), 0, 21.0, 2.5, 'hipped'))

    return {
        'o': [ring(OUTLINE)],
        'p': p,
        'v': 63,
        'g': [
            '....###....',
            '...#...#...',
            '####.#.####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
