"""Inverleith House, Royal Botanic Garden Edinburgh, Arboretum Place (David Henderson, designed 1773, built 1774 for
James Rocheid; altered by W W Robertson 1877; extended 1974). A contemporary art gallery inside the garden.

A plain Georgian house of rubble with dressed quoins: three storeys, attics and basement, five bays on the south front,
which faces the lawn and the view to the city. A piended (hipped) slate roof with two axial chimney stacks and a small
bowed lantern dormer at the middle of the front slope. On the north side a semi-elliptical projection holds the stair,
with a later porch (listing text, britishlistedbuildings.co.uk 200365515). The listing also names two-storey north
pavilions joined by diagonal screen walls; they are neither mapped nor clear on the aerial, so they are not drawn.

Sources: OpenStreetMap way 57709519 "RBGE Inverleith House" (wikidata Q16931444): a main block 20.2 m by 11 m and a
rear block about 12 m wide reaching 5 to 6.5 m north; its outline is used as the footprint. Esri World Imagery
(house roof and lawn to the south-east, no clear detail of the north side). Photograph seen: Wikimedia Commons
"Maison Inverleith Jardin Botanique Royal Edimbourg 7" (the south front, square on). Published: the date, architect,
storeys and the north stair projection (listing). Estimated from the photograph, scaled on the 20 m front: eaves
11.5 m, roof rise 3.5 m, chimney tops 16.3 m, lantern 14.5 m. The stair bow's size and height and the rear block's
height (5 m) are guesses.

Frame: h.site(59.93) at the south-west corner of the main block (55.9649045, -3.2102427): `along` runs east-north-east
along the south front, `out` runs south-south-east (negative out is towards the north side), in metres.
"""

import math

LAT, LON, BEARING = 55.9649045, -3.2102427, 59.93


def draw(h):
    s = h.site(BEARING, LAT, LON)
    p = h.part
    # OpenStreetMap's outline, in the frame
    outline = s.ring([(0.0, -11.2), (0.0, 0.0), (9.8, 0.0), (20.2, 0.0), (20.2, -10.9), (14.0, -10.9), (14.0, -17.5),
                      (5.7, -17.5), (5.7, -16.1), (1.9, -16.1), (1.9, -11.2)])
    parts = [
        p(s.box(0.0, 20.2, -11.1, 0.0), 0, 15.0, 3.5, 'hipped'),             # main block, piended roof
        p(s.box(6.2, 7.2, -6.8, -4.3), 14.0, 16.3),                          # west chimney stack
        p(s.box(12.4, 13.4, -6.8, -4.3), 14.0, 16.3),                        # east chimney stack
        p(s.circle(10.1, -3.2, 1.1, 12), 12.6, 14.5, 0.5, 'dome'),          # lantern dormer on the front slope
        p(s.box(1.9, 14.0, -16.1, -11.0), 0, 5.0),                           # rear block (porch, later additions)
        p(s.box(5.7, 14.0, -17.5, -16.0), 0, 5.0),
    ]
    # semi-elliptical stair projection on the north side, on the middle axis
    pts = [(10.1 + 3.4 * math.cos(math.radians(t)),
            -11.0 - 4.6 * math.sin(math.radians(t))) for t in range(0, 181, 15)]
    parts.append(p(s.ring(pts), 0, 12.0, 1.5, 'hipped'))
    g = [
        '...#...#...',
        '...#.#.#...',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': parts, 'v': 329.9, 'g': g}
