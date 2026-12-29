"""Museu de História Natural, Maputo: the white neo-Manueline building on Praça Travessia do Zambeze.

The museum moved into it in 1933 (press reports of the 2025 reopening). From five Flickr photographs of the front, one of
them oblique, and Esri World Imagery for the plan and the roofs: a narrow front, two wings that open from it like a V, a
lower hall between them with a raised clerestory, closed at the back by a faceted wall. The outline is OpenStreetMap's
and fits the imagery. No height is published. Those of the front are measured off the photographs against the 13 m width
of its middle bay: wings about 11.6 m, bay 13 m, its centre 14.2 m, pinnacles to about 17 m. The hall and its
clerestory (9 and 11 m) are estimates; the photographs do not show them, only the imagery does.
In the first frame points are (north, east) of the middle of the building. In the second, `along` runs into the building
from the front and `out` along the front, to the south.
"""

OUTLINE = [(-24.2, 9.5), (-13.7, 12.7), (-3.6, 21.2), (5.7, 20.0), (13.8, 9.6), (23.2, 3.4), (8.9, -18.3), (3.2, -17.4),
           (2.8, -21.4), (-10.1, -19.6), (-9.7, -16.2), (-15.4, -15.5)]


def draw(h):
    s = h.site(0, -25.97716, 32.58695)
    f = h.site(82, *reversed(s.at(-3.65, -20.5)))
    p = []

    def pinnacle(site, a, o, top, r=0.55, base=0):
        p.append(h.part(site.circle(a, o, r, 8), base, top - 2.6))
        p.append(h.part(site.circle(a, o, r * 0.85, 8), top - 2.6, top, 2.4, 'cone'))

    # The hall between the wings, to the faceted back wall, and its clerestory.
    p.append(h.part(s.ring([(-22, 8), (-13.7, 12.7), (-3.6, 21.2), (5.7, 20.0), (13.8, 9.6), (8, -10), (-10, -10)]), 0, 9))
    p.append(h.part(s.ring([(2, -5.5), (3.6, 14.5), (-3.2, 15), (-5.6, -5)]), 9, 11))
    p.append(h.part(s.box(8, 11.5, 6, 9.5), 9, 10.6))
    p.append(h.part(s.box(-12, -8.5, 9, 12.5), 9, 10.6))
    # The two wings and the front between them.
    p.append(h.part(s.ring([(8.9, -18.3), (23.2, 3.4), (13.8, 9.6), (2.8, -9), (-1, -16.7)]), 0, 11.6))
    p.append(h.part(s.ring([(-15.4, -15.5), (-24.2, 9.5), (-13.7, 12.7), (-7, -8), (-4, -16.8)]), 0, 11.6))
    p.append(h.part(s.ring([(8.9, -18.3), (2, -8), (-8, -7), (-15.4, -15.5)]), 0, 11.6))
    # The middle bay, stepped up over the door, with the balcony.
    p.append(h.part(f.box(0, 8, -6.5, 6.5), 0, 13))
    p.append(h.part(f.box(-0.3, 4, -2.7, 2.7), 0, 14.2))
    p.append(h.part(f.box(-1.3, 0, -2.3, 2.3), 6.4, 7.6))
    p.append(h.part(f.box(-2.6, 0, -2.6, 2.6), 0, 0.9))
    # Pinnacles: single beside the centre, in pairs at the corners of the bay, of the front and of the wings' far ends.
    for o in (-2.9, 2.9):
        pinnacle(f, -0.4, o, 17, 0.65)
    for o in (-6.6, 6.6):
        pinnacle(f, -0.3, o, 16.2, 0.6)
        pinnacle(f, 1.0, o, 16.2, 0.6)
    for a, o in ((8.9, -18.3), (8.3, -16.9), (-15.4, -15.5), (-14.4, -16.0), (23.2, 3.4), (22.0, 4.2), (-24.2, 9.5), (-23.0, 9.9)):
        pinnacle(s, a, o, 14.6, 0.5)
    # The front: four pinnacles, the raised centre, the door.
    mark = ['...#...#...',
            '.#.#...#.#.',
            '.#.#####.#.',
            '.#########.',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 82, 'g': mark}
