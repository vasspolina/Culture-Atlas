"""Tselinny Center of Contemporary Culture, 59 Masanchi street, Almaty. The Tselinny cinema of 1964 (Soviet modernist,
a concrete frame round an auditorium for about 1,000), rebuilt by Asif Khan's studio as a centre for contemporary
culture and reopened in September 2025.

The old auditorium stands at the back (west), its walls and roof trusses kept and strengthened; its roof falls from
the back wall towards the front. In front of it, over a plant floor, sits the glazed box of the rooftop restaurant,
the full width of the auditorium. A lower block wraps it: the foyer across the whole east front on Masanchi street,
screened by full-height white fins, a wing along the whole north side (workshops, loading bay) and a shorter wing on
the south side (the cafe), whose white walls carry the embossed "cloudscape". West of the cafe wing the auditorium's
grey wall comes down to the ground.

Sources: the OpenStreetMap outline (way 27320455, tagged with the centre's name and Wikidata Q4503770, one rectangle
of 61.6 by 44 m); Dezeen (6 October 2025) with Asif Khan's ground-floor plan, two sections and an aerial photograph
from the south-east by Laurian Ghinitoiu. Published: the auditorium about 18 m high. Read from the sections, scaled to
the mapped length: the back of the auditorium 17.6 m, its roof falling to 11.2 m at the restaurant, the restaurant
box 13.3 m, the foyer and both wings 8.9 m. Read from the plan, as fractions of the mapped outline: the auditorium
35 m long and 29 m wide, the restaurant box 12.4 m deep, the foyer 14 m deep, the wings 7.5 m wide, the cafe wing
starting 23 m from the back. The mapped outline is kept, except that the south-west corner is drawn set back to the
auditorium wall, as the plan and the photograph show.

Frame: `along` runs east (bearing 85.3) with the mapped north and south walls, from the back of the auditorium
(along = -33.4) to the fin front on Masanchi street (along = 28.2); `out` runs south, from the north wall (out = -25.6)
to the south wall (out = 18.4). The origin is the record's pin, which stands on the building.
"""

BEARING = 85.3
LOW = 8.9            # the foyer and the wings
BACK, FRONT = -33.4, 28.2
NORTH, SOUTH = -25.6, 18.4
HALL_E = 1.6         # the auditorium's front wall
BOX_E = 14.0         # the restaurant box's front, where the foyer begins
HALL_N, HALL_S = -18.1, 10.9
CAFE_W = -10.3       # where the south (cafe) wing begins


def draw(h):
    s = h.site(BEARING)
    part = h.part
    outline = s.ring([(BACK, NORTH), (FRONT, NORTH), (FRONT, SOUTH), (CAFE_W, SOUTH), (CAFE_W, HALL_S), (BACK, HALL_S)])
    p = [
        # The auditorium: 17.6 m at the back wall, its roof falling east to 11.2 m.
        [[s.box(BACK, HALL_E, HALL_N, HALL_S)], 0, 17.6, 6.4, 'skillion', BEARING, 0],
        # The rooftop restaurant's glazed box over the plant floor, the auditorium's width.
        part(s.box(HALL_E, BOX_E, HALL_N, HALL_S), 0, 13.3),
        # The foyer across the whole front, and its white frame round the fins.
        part(s.box(BOX_E, FRONT - 1.5, NORTH, SOUTH), 0, LOW),
        part(s.box(FRONT - 1.5, FRONT, NORTH, SOUTH), 0, LOW + 0.5),
        # The north wing, the whole length; the south (cafe) wing, the front part only.
        part(s.box(BACK, BOX_E, NORTH, HALL_N), 0, LOW),
        part(s.box(CAFE_W, BOX_E, HALL_S, SOUTH), 0, LOW),
    ]
    g = [
        '##.........',
        '####.......',
        '#####......',
        '#######....',
        '###########',
        '#######.#.#',
        '#######.#.#',
        '###########',
    ]
    # Opens from the south-east, as in the published aerial: the fin front and the cloudscape side together.
    return {'o': [outline], 'p': p, 'v': 300, 'g': g}
