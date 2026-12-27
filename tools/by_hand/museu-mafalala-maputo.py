"""Museu Mafalala, Rua 3.051, Mafalala, Maputo: the neighbourhood museum of the association IVERCA, a new building of
2019 on the site (press release of the bank BCI, which helped to pay for it, April 2019: Remigio Chilaule, architect of
the project).

Seen: three Flickr photographs (from the lane on the east: the tall orange block, the dark red sheet-clad volumes with
small gables beside it, the orange block beyond; from the yard on the north: the slant-topped orange block, the galleried
upper floor with its porch roof and outside stair; the west side from a neighbour's roof) and Esri's satellite view,
from which the roofs were traced. OpenStreetMap still maps it as under construction (way 538907955); the drawing stands
on that footprint, about 14 by 14 m.

Estimated from the photographs, by the doors and the people: the orange blocks (6 to 7.6 m), the red gables (7.2 and
8.4 m), the gallery (3.2 m), the yard walls (2.4 m). The single-storey houses at the north end of the yard are left out:
no source says they are the museum's.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    # The orange block on the lane, its top slanting down to the lane.
    p.append([[s.box(0.0, 6.2, 2.6, 7.8)], 0, 7.6, 1.2, 'skillion', 90, 0])
    # The orange block at the back of the yard, by the street on the south.
    p.append(part(s.ring([(-8.2, 5.6), (-2.6, 6.2), (-3.0, 14.0), (-8.6, 13.4)]), 0, 6.8))
    # Between them, the dark red sheet-clad volumes: one gabled and tall, one lower on the lane, one slatted.
    p.append(part(s.ring([(-0.7, 7.8), (3.0, 8.0), (2.7, 14.0), (-1.0, 13.8)]), 0, 8.4, 1.0, 'gabled'))
    p.append(part(s.ring([(3.0, 8.4), (5.6, 8.6), (5.2, 14.8), (2.7, 14.6)]), 0, 7.2, 0.9, 'gabled'))
    p.append(part(s.ring([(-2.6, 6.4), (-0.7, 6.5), (-1.0, 13.8), (-3.0, 13.6)]), 0, 6.0))

    # The gallery on the yard: deck, rail, posts, porch roof, and the stair down to the west.
    p.append(part(s.box(-6.4, 0.0, 3.6, 6.2), 2.9, 3.2))
    p.append(part(s.box(-6.4, 0.0, 3.6, 3.75), 3.2, 4.2))
    p.append([[s.box(-6.6, 0.0, 3.2, 6.2)], 5.6, 6.4, 0.7, 'skillion', 0, 0])
    for a in (-6.3, -3.2, -0.3):
        p.append(part(s.box(a - 0.1, a + 0.1, 3.6, 3.8), 0, 5.7))
    for i in range(6):
        p.append(part(s.box(-7.7, -6.4, -0.4 + 0.75 * i, 0.35 + 0.75 * i), 0, 0.5 + 0.52 * i))
    # The terrace in front of it.
    p.append(part(s.box(-6.4, 0.0, 1.0, 3.6), 0, 0.5))

    # The orange yard walls, along the neighbours and along the lane.
    p.append(part(s.box(-8.3, -8.0, -6.0, 5.6), 0, 2.4))
    p.append(part(s.ring([(6.0, 2.6), (6.3, 2.6), (8.3, -4.4), (8.0, -4.4)]), 0, 2.4))

    mark = ['...#.......',
            '..###......',
            '.######....',
            '.##########',
            '.##########',
            '##########.',
            '#.#######.#',
            '#.#######.#',
            '##########.',
            '###########']
    outline = s.ring([(-8.2, 3.2), (0.0, 3.2), (0.0, 2.6), (6.2, 2.6), (6.2, 7.8), (5.6, 8.6), (5.2, 14.8), (-8.6, 13.4)])
    # From the lane on the north-east: the tall orange block, the red gables to its left, the gallery on the yard.
    return {'o': [outline], 'p': p, 'v': 235, 'g': mark}
