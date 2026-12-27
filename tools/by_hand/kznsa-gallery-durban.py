"""KZNSA Gallery, 166 Bulwer Road, Glenwood, Durban: the KwaZulu-Natal Society of Arts' building by Cindy Walters and
Michal Cohen (Walters & Cohen), chosen in an international competition in 1994 and opened on 12 May 1996 (the
architects' project page; theluvvie.com, 20 May 2016).

Seen: Roger Jardine's evening photograph from the cafe terrace (Get It magazine, 2024: the high louvred steel corner under
a single sloping roof, the white street front to its left), the architects' own interior photographs (the roof rising
toward the louvred garden side, the mezzanine), and Esri's satellite view, in which the plan was traced over
OpenStreetMap's outline (way 445674742).

From the satellite view: the plan, 36 m long and 11 to 16 m wide, the white sheet roof set a little askew to the straight
wall on the car park side, and the wedge of lower concrete roof with its row of vents between the two.
Estimated from the photographs, by doors and chairs: the high eave (7.5 m), the low eave (5.6 m), the white walls (6 m).

`along` runs south-east down the long walls to Bulwer Road, `out` runs south-west to the car park.
"""


def draw(h):
    s = h.site(137.6)
    p = []

    # The long concrete wedge on the car park side: a straight wall, a lower roof behind it, a row of vents.
    p.append(h.part(s.ring([(-15.4, 5.7), (19.0, 2.1), (19.7, 7.5), (-16.4, 7.5)]), 0, 4.9))
    p.append(h.part(s.box(-16.4, 19.8, 7.4, 7.8), 0, 6.0))
    p.append(h.part(s.ring([(-16.8, -6.0), (-16.4, -6.0), (-16.0, 7.8), (-16.4, 7.8)]), 0, 6.0))
    for i in range(7):
        a = -6.0 + 3.4 * i
        p.append(h.part(s.box(a - 0.3, a + 0.3, 6.2, 6.8), 4.9, 5.7))

    # The gallery, shop and cafe under one roof, falling from the louvred garden side to the south-west.
    hall = [(-16.0, -6.0), (17.4, -8.2), (18.6, 2.1), (-15.4, 5.7)]
    p.append(h.part(s.ring(hall), 0, 5.3))
    roof = [(-16.6, -6.5), (18.0, -8.8), (19.2, 2.0), (-15.6, 5.8)]
    p.append([[s.ring(roof)], 5.3, 7.5, 1.9, 'skillion', 224, 0])

    # The white walls of the street front, standing past the roof.
    p.append(h.part(s.ring([(18.6, -3.0), (20.4, -3.0), (19.8, 7.8), (18.6, 7.8)]), 0, 6.0))

    mark = ['.........##',
            '......#####',
            '...########',
            '##########.',
            '##.#.#.#.#.',
            '##.#.#.#.#.',
            '##########.',
            '##.#.#.#.#.',
            '##.#.#.#.#.',
            '###########']
    o = s.ring([(-16.8, -6.5), (18.0, -8.8), (18.6, -3.0), (20.4, -3.0), (19.8, 7.8), (-16.4, 7.8)])
    # From the terrace on the east: the high louvred corner toward the viewer.
    return {'o': [o], 'p': p, 'v': 265, 'g': mark}
