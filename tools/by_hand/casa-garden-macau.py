"""Casa Garden, Macau: the villa of 1770 beside the Camoes Garden, once the house of the East India Company's
supercargoes, since 1988 the Macau seat of the Fundacao Oriente: a long white and pink front of one tall floor over a
basement, a porch in the middle one step higher than the rest, reached by a wide stone stair from the garden, and the
foundation's flat-roofed galleries behind.

The plan is OpenStreetMap's outline (Praca de Luis de Camoes 13, tagged as a foundation's office). Its tagged height of
22.4 m is not the building's: photographs of the garden front with the foundation's flags and name (Fundacao Oriente's
own pages, macautravelhub.com, Alamy) show a stair of about fourteen steps (2.4 m) to the main floor and about twice
that from the floor to the top of the parapet, so 8.4 m, with the porch at about 9.6 m; both are read from the stair
and the people on it. The back, which no photograph found shows, is given the same height as the front; the roof light
on it is placed from the Esri aerial picture and its rise is an estimate.
`along` runs east-north-east with the garden front (bearing 77), `out` runs south-south-east, into the garden.
"""


def draw(h):
    s = h.site(77, 22.200132, 113.539855)
    part, box = h.part, s.box
    plan = [(-4.0, -49.6), (16.2, -47.4), (17.5, -6.2), (8.8, -6.5), (8.8, -2.9), (2.6, -3.1), (2.3, 0.4), (-2.0, 0.3), (-2.8, -2.8),
            (-9.1, -3.1), (-9.0, -5.9), (-16.7, -6.0), (-16.3, -20.2), (-6.4, -20.0)]
    p = [
        part(s.ring(plan), 0, 8.4),
        # The porch in the middle of the front, a step higher.
        part(box(-2.9, 2.7, -3.4, 0.4), 0, 9.6),
        # The roof light over the galleries behind.
        part(box(2.0, 10.0, -38.0, -23.5), 8.4, 10.0, 1.6, 'hipped'),
        # The stair from the garden: a landing at the door, three flights between stone cheeks, wide steps at the foot.
        part(box(-2.6, 2.6, 0.4, 2.6), 0, 2.4),
        part(box(-2.6, 2.6, 2.6, 4.6), 0, 1.8),
        part(box(-2.9, 2.9, 4.6, 6.6), 0, 1.2),
        part(box(-3.3, 3.3, 6.6, 8.6), 0, 0.7),
        part(box(-5.0, 5.0, 8.6, 10.6), 0, 0.3),
    ]
    # The long front with its arched windows, the higher porch and the stair widening to the garden.
    mark = ['....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '###.....###',
            '..#######..',
            '.#########.',
            '...........']
    return {'o': [s.ring(plan)], 'p': p, 'v': 347, 'g': mark}
