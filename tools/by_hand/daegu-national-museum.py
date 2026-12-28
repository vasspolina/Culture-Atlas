"""Daegu National Museum (opened 7 December 1994, reopened after works in July 2010).

A long two-storey building of red-brown brick against a wooded hill, its flank to the street. Three parallel halls run north
to south behind brick parapets, each with a low ridged green roof, the middle one the highest; the entrance is a wide recess
between piers in the front hall. Flat-roofed rooms fill the north end and the hillside. Plan: OpenStreetMap's outline, with
the halls read off the Esri aerial (2 to 6 m off the map, moved to fit). Seen: the front from the street and part of its
wall close by (Wikimedia Commons); the back and the north end only from above. The two storeys are published
(Encyclopedia of Korean Culture); no height is. The brick wall 10 m, front roof 12.5 and middle roof 14 m are estimated off
the photographs; the flat rooms, 5 to 9.5 m, are guesses, and so are the exact ends of the recess.
Left out: the skylights, the pagodas, the gate and the small houses by the car park.
`along` runs north (bearing 14) from the pin, `out` runs east to the street.
"""


def draw(h):
    s = h.site(14, 35.845839, 128.637983)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The front hall: brick walls with the recess for the door, its piers, the low green roof inside the parapet.
    add(s.box(-54.3, 23, 3, 14.6), 0, 10)
    add(s.box(-54.3, -31, 14.6, 18.6), 0, 10)
    add(s.box(-9, 23, 14.6, 18.2), 0, 10)
    add(s.box(-31, -9, 14.6, 18.4), 4.8, 10)
    for k in range(1, 5):
        a = -31 + 22 * k / 5
        add(s.box(a - .6, a + .6, 17, 18.2), 0, 4.8)
    add(s.box(-52, 21, 4.6, 17), 10, 12.5, 2.5, 'gabled')
    # The middle hall in three lengths.
    add(s.box(-59, -27, -13.6, 2), 0, 14, 4, 'gabled')
    add(s.box(-27, 13, -14, 2), 0, 12.5, 3, 'gabled')
    add(s.box(13, 43.5, -14, 0), 0, 14, 4, 'gabled')
    # The back hall: a flat strip along the hill, the ridged roof beside it.
    add(s.box(-46.5, 12, -40, -27.5), 0, 9.5)
    add(s.box(-46.5, 12, -27.5, -16), 0, 13, 3.5, 'gabled')
    # The flat rooms: the north end, its raised block, the front rooms beside the hall, the south end.
    add(s.box(12, 39, -41.5, -17.5), 0, 9)
    add(s.ring([(39, -41.8), (61.2, -42), (61.3, -36.5), (76.3, -36.8), (76.6, -20.5), (63.3, -20.2), (63.5, 0), (43.5, 0), (43.5, -17.5), (39, -17.5)]), 0, 8)
    add(s.box(63.4, 74, -14, 0), 0, 9)
    add(s.ring([(33, 0), (63.5, 0), (63.7, 7.2), (50, 7.5), (50, 12.3), (33, 12.6)]), 0, 8)
    add(s.box(23, 33, 0, 17.6), 0, 5)
    add(s.box(-68.6, -59, -11.6, 0), 0, 6)
    add(s.box(-77.3, -54.3, -0.5, 16.2), 0, 5)
    o = [(-54.3, 18.6), (28.5, 17.6), (28.4, 12.7), (50, 12.3), (50, 7.5), (63.7, 7.2), (63.5, 0), (74, 0), (74, -14), (63.4, -14), (63.3, -20.2),
         (76.6, -20.5), (76.3, -36.8), (61.3, -36.5), (61.2, -42), (-46.5, -40), (-46.5, -13.8), (-59, -13.6), (-59, -11.6), (-68.6, -11.6),
         (-68.6, -0.5), (-77.3, -0.5), (-77.3, 16.2), (-54.3, 16.2)]
    # From the street: the long roofs, the brick wall, the piers of the entrance.
    mark = ['..#######..',
            '###########',
            '...........',
            '###########',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 284, 'g': mark}
