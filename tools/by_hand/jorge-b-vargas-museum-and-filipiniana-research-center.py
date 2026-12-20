"""Jorge B. Vargas Museum and Filipiniana Research Center, Roxas Avenue, UP Diliman, Quezon City (built 1983 to 1987).

Sources: OpenStreetMap's way 29252614 (named Vargas Museum, height 16, three levels, 29.6 by 32.4 m, square to the
compass); Esri World Imagery at zoom 19, which shows the same square with a red hipped roof inside a thin parapet;
the photograph in the Wikipedia article (Wikimedia Commons, "UPmuseumjf3028_13.JPG"), taken from the car park to the
south-east. That photograph shows a concrete block: a deep, blank fascia band across the top, carried on a row of
square columns along every edge, with the three glazed floors recessed behind the columns, boxed window bays on the
top floor and a low plinth with steps. Published: the opening year and the three storeys. The 16 m height is
OpenStreetMap's. Estimated from the photograph: the fascia at about 3.5 m deep, the plinth at 1 m, the recess at
2.4 m, six columns on each side, the hipped roof's 1 m rise behind the parapet. `along` runs east, `out` runs south,
from the middle of the mapped square.
"""


def draw(h):
    s = h.site(90, 14.65331825, 121.0668113)
    part = h.part
    A, O = 14.75, 16.2                # half the square: east-west, north-south
    p = []
    # The plinth the building stands on.
    p.append(part(s.box(-A, A, -O, O), 0, 1.0))
    # The three glazed floors, set back behind the columns.
    r = 2.4
    p.append(part(s.box(-A + r, A - r, -O + r, O - r), 1.0, 12.5))
    # The top floor's boxed window bays, pushed out between the columns on each face.
    for i in range(5):
        a = -A + (i + 0.5) * (2 * A / 5)
        o = -O + (i + 0.5) * (2 * O / 5)
        p.append(part(s.box(a - 1.6, a + 1.6, -O + 1.0, -O + r), 9.0, 12.5))
        p.append(part(s.box(a - 1.6, a + 1.6, O - r, O - 1.0), 9.0, 12.5))
        p.append(part(s.box(A - r, A - 1.0, o - 1.6, o + 1.6), 9.0, 12.5))
        p.append(part(s.box(-A + 1.0, -A + r, o - 1.6, o + 1.6), 9.0, 12.5))
    # The columns along every edge, flush with the fascia.
    for i in range(6):
        a = -A + 0.4 + i * (2 * A - 0.8) / 5
        o = -O + 0.4 + i * (2 * O - 0.8) / 5
        for oo in (-O, O - 0.8):
            p.append(part(s.box(a - 0.4, a + 0.4, oo, oo + 0.8), 1.0, 12.5))
        if 0 < i < 5:
            for aa in (-A, A - 0.8):
                p.append(part(s.box(aa, aa + 0.8, o - 0.4, o + 0.4), 1.0, 12.5))
    # The blank fascia band across the top, the full width of the square.
    p.append(part(s.box(-A, A, -O, O), 12.5, 16.0))
    # The red hipped roof inside the parapet, seen from above.
    p.append(part(s.box(-A + 0.6, A - 0.6, -O + 0.6, O - 0.6), 16.0, 17.0, 1.0, 'hipped'))
    o = s.box(-A, A, -O, O)
    # Its mark: the heavy fascia on its row of columns.
    mark = ['###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the car park to the south-east, as in the photograph.
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
