"""Finnish National Opera house (Kansallisoopperan talo), Helsinginkatu 58, on Töölönlahti bay (Hyvämäki-Karhunen-
Parkkinen, competition 1977, built 1987 to 1993, opened 30 November 1993).

A white, tile-clad house of parallel bars, cross-shaped in plan around the main stage: the fly tower, a tall white
block whose east wall curves, rises from the middle; east of it the main auditorium (1,350 seats) shows as a D with its
round back to the bay; along the whole east side, facing the water across a car park, runs the glazed foyer with a
curved glass top; the entrance block with its piers stands at the north end, toward Helsinginkatu.
Sources: OpenStreetMap (way 124699859, "Suomen Kansallisooppera ja -baletti", 5 levels; parts 576352120, 8 levels,
the curved block, and 576352122, 6 levels, with the auditorium's round back); the Finnish and English Wikipedia
articles (dates, architects, the cross plan, seats, coordinates 60.1817, 24.9297); and Wikimedia Commons photographs:
"Kansallisooppera ilmasta.JPG" (an aerial view from the north: the fly tower with its roof lights, the D of the
auditorium, the long glazed east bar, the lower courts), "Oopperatalo Olympiastadion torni 160513 aamu.JPG",
"Finnish National Opera Helsinki 2016 01.jpg" and "Oopperatalo siniseltä huvilalta.jpg" (the house across the bay
from the east and south-east) and "Helsinki Opera House.jpg" (the curved glass top of the foyer).
No heights are published. They are estimated from the bay photographs, scaled to a glazed foyer of about 12 m: the
main body about 18 m (OpenStreetMap: 5 and 6 levels), the auditorium 22 m, the fly tower 30 m (8 levels; about
2.5 times the foyer in the photographs). The outline and the fly tower and auditorium plans are OpenStreetMap's, which
the aerial photograph confirms; the split into a lower base (foyer, courts, entrance terrace) and the 18 m bars above
it is drawn from the aerial photograph.
Frame: `along` runs north-north-west up the house from its south end (bearing 327.5, parallel to Mannerheimintie);
`out` runs square to it east-north-east toward the bay (about -11 at the west wall, 66 at the foyer glass).
The pin stands about 60 m west of the house, on Mannerheimintie; the house is at about 60.18167, 24.92972.
"""

BEARING = 327.5
ORIGIN = (60.1809629, 24.9298508)     # the south end of the house
BASE = 12.0                           # the foyer, the courts and the entrance terrace
BODY = 18.0                           # the bars
HALL = 22.0                           # the main auditorium
FLY = 30.0                            # the fly tower

# The outline, as OpenStreetMap maps it (way 124699859), in metres (along, out).
OUTLINE = [(121.8, 40.8), (99.6, 40.7), (99.5, 57.5), (99.5, 66.0), (17.7, 66.0), (17.7, 56.3), (15.7, 56.3),
           (15.7, 55.6), (19.2, 55.6), (19.2, 52.5), (22.5, 52.5), (22.5, 40.5), (13.4, 40.5), (13.4, 39.6),
           (8.9, 39.6), (8.9, 33.7), (9.7, 33.7), (9.7, 32.2), (-1.8, 32.1), (-1.8, 30.0), (-4.8, 30.0), (-4.8, 9.4),
           (-3.4, 9.4), (-3.4, 5.8), (0.0, 5.8), (0.0, 0.0), (4.4, 0.0), (4.4, -2.7), (31.2, -2.7), (31.2, -11.4),
           (77.1, -11.4), (77.1, -0.2), (85.3, -0.2), (85.3, -0.9), (108.2, -0.9), (108.2, -0.2), (112.7, -0.2),
           (112.7, 6.1), (111.9, 6.1), (111.9, 7.5), (119.6, 7.5), (119.6, 10.3), (116.9, 10.3), (116.9, 29.7),
           (124.2, 29.7), (124.2, 32.5), (123.6, 32.5), (123.6, 34.9), (121.8, 34.9)]
# The fly tower, as OpenStreetMap maps it (part 576352120): its east wall curves.
FLY_TOWER = [(47.4, 29.9), (47.5, 5.6), (77.6, 5.3), (77.9, 29.5), (73.2, 32.1), (66.3, 33.5), (61.8, 33.6),
             (56.3, 33.1)]
# The auditorium: from the fly tower east to its round back, as OpenStreetMap maps it (part 576352122).
AUDITORIUM = [(43.3, 30.0), (78.9, 30.0), (78.8, 57.2), (74.2, 60.5), (69.1, 62.3), (63.9, 63.4), (59.1, 63.2),
              (54.2, 62.7), (50.1, 61.1), (46.7, 58.6), (43.3, 56.3)]
# The bars at 18 m, standing on the base: the south block, the west range by the fly tower and the entrance block at
# the north end; between them and the foyer the base shows as two courts and the entrance terrace.
SOUTH = [(-4.8, 9.4), (-3.4, 9.4), (-3.4, 5.8), (0.0, 5.8), (0.0, 0.0), (4.4, 0.0), (4.4, -2.7), (31.2, -2.7),
         (31.2, 0.0), (43.3, 0.0), (43.3, 40.5), (13.4, 40.5), (13.4, 39.6), (8.9, 39.6), (8.9, 33.7), (9.7, 33.7),
         (9.7, 32.2), (-1.8, 32.1), (-1.8, 30.0), (-4.8, 30.0)]
NORTH = [(43.3, 0.0), (77.1, 0.0), (77.1, -0.2), (85.3, -0.2), (85.3, -0.9), (108.2, -0.9), (108.2, -0.2),
         (112.7, -0.2), (112.7, 6.1), (111.9, 6.1), (111.9, 7.5), (119.6, 7.5), (119.6, 10.3), (116.9, 10.3),
         (116.9, 29.7), (99.5, 29.7), (99.5, 40.0), (78.9, 40.0), (78.9, 30.0), (43.3, 30.0)]
WEST = [(31.2, -11.4), (77.1, -11.4), (77.1, 0.0), (31.2, 0.0)]        # the lower west range by the plaza


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    # The base, all but the glazed foyer, which is drawn by itself with its curved glass top.
    base = [q for q in OUTLINE if q not in ((99.5, 66.0), (17.7, 66.0))]
    base[base.index((99.5, 57.5)) + 1:base.index((99.5, 57.5)) + 1] = [(17.7, 57.5)]
    p = [part(s.ring(base), 0, BASE)]
    p.append(part(s.box(17.7, 99.5, 57.5, 66.0), 0, BASE + 1.5, 3.0, 'round'))     # the glazed foyer on the bay
    p.append(part(s.ring(WEST), 0, 15.0))
    p.append(part(s.ring(SOUTH), BASE, BODY))
    p.append(part(s.ring(NORTH), BASE, BODY))
    p.append(part(s.ring(AUDITORIUM), 0, HALL))
    p.append(part(s.ring(FLY_TOWER), 0, FLY))
    o = [s.ring(OUTLINE)]
    # Its mark: the house across the bay, the white fly tower with its curved corner over the long body, the glazed
    # foyer in front.
    mark = ['....####...',
            '....#####..',
            '....#####..',
            '##########.',
            '##########.',
            '#####.#.#.#',
            '#####.#.#.#',
            '###########']
    # Seen from across Töölönlahti, from the east-south-east: the camera looks west-south-west at the foyer front.
    return {'o': o, 'p': p, 'v': 250, 'g': mark}
