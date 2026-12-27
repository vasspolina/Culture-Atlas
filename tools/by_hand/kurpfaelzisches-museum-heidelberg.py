"""Kurpfaelzisches Museum, Hauptstrasse 97, Heidelberg: the Palais Morass of 1712 on the main street and, round a garden behind
it, a chain of older wings leading to the new building of 1991 by Dieter Quast (the museum's own history page).

The new building, which the Heidelberger Kunstverein shares, is two long halls with tiled roofs, a strip of glass along each
ridge that runs down the gable as a tall glass slot, and a low flat hall between them.

Measured: walls, eaves and ridges from the state survey's building model (LoD2, basemap.de); the plan from the same model and
OpenStreetMap, which agree. The model shortens the two halls' tall roofs at the garden end; they are carried through to
the gables here, as the museum's photograph of the garden front and the air photograph show. Seen in photographs: the street
front (Flickr), the garden front of the new building (the museum's site), all roofs from above (Esri World Imagery).
Estimated: the size of the glass strips and slots, the dormers, the street balcony. The older wings on the garden were seen
from the air only; they are drawn as far as OpenStreetMap gives them to the museum. Left out, because no source seen shows
they are the museum's: Bauamtsgasse 5 and the narrow roof in the yard east of the flat link.

`along` runs east-north-east with the street (bearing 77), `out` south-south-east, from the new building to the street.
"""


def draw(h):
    s = h.site(77, 49.4120, 8.70278)
    part, box = h.part, s.box
    p = []

    def lean(a0, a1, o0, o1, top, rise, to):
        p.append([[box(a0, a1, o0, o1)], 0, top, rise, 'skillion', to, 0])

    # The palace on the street: three storeys under a tall roof, dormers, and the balcony on columns over the door.
    p.append([[s.ring([(-19.3, 61.2), (7.2, 60.8), (7.2, 74.9), (-18.5, 75.3)])], 0, 24.2, 6.2, 'gabled', None, 0])
    for i in range(5):
        a = -15.6 + 4.9 * i
        p.append([[box(a - .8, a + .8, 70.9, 74)], 18.4, 21.2, .7, 'gabled', None, 1])
    p.append(part(box(-8.4, -3.6, 75.1, 76.4), 5.8, 6.4))
    for a in (-7.8, -6.7, -5.3, -4.2):
        p.append(part(s.circle(a, 75.9, .3, 8), 0, 5.8))
    # The west wing behind it, the round stair, and the block with the glass lantern at its end.
    p.append([[s.ring([(-26.6, 44.6), (-19.8, 45.4), (-19.1, 59.6), (-25.8, 59.6)])], 0, 13.9, 2.1, 'gabled', None, 0])
    p.append(part(box(-25.8, -16, 59.5, 61.3), 0, 12.5))
    p.append([[s.circle(-16.6, 57.7, 2.9, 20)], 0, 13.6, 1.8, 'cone', None, 0])
    p.append([[s.ring([(-31.6, 36.6), (-18.3, 38.1), (-19.1, 45.5), (-32.1, 43.8)])], 0, 16.4, 3, 'hipped', None, 0])
    # The east wing, and the flat link to the old wing on the garden.
    lean(-2.7, 1.4, 42.5, 60.9, 15.1, 4.2, 257)
    lean(1.4, 7.5, 42, 60.9, 15.1, 1.1, 77)
    p.append(part(s.ring([(7.1, 29.6), (20.2, 30.3), (19.9, 38.8), (7.6, 41.6)]), 0, 12.8))
    # The old wing (the fencing hall and restaurant): an arm towards the street and a broad block across its end.
    p.append([[s.ring([(9.7, 19.5), (21.1, 19.9), (20.6, 30.3), (9.3, 29.7)])], 0, 18.7, 4.6, 'hipped', None, 0])
    p.append(part(box(9.9, 23.2, 15.6, 19.8), 0, 16.6))
    p.append([[box(13.2, 17.6, 15.6, 19.9)], 16.6, 18.2, 1.6, 'gabled', None, 0])
    lean(10.8, 31, -4.4, 6.5, 17.2, 6.9, 347)
    p.append(part(box(10.8, 31, 6.5, 12.2), 0, 17.2))
    lean(10.8, 31, 12.2, 16.2, 17.2, 2, 167)
    lean(31, 36.8, -4, 16.2, 17.2, 4.5, 77)
    # The new building: the west hall, its two slopes unequal, with the steps in its outer wall.
    lean(-31.5, -24.6, -29, 2, 14.3, 3.8, 257)
    lean(-36.7, -31.5, -16.3, -3.4, 10.4, 2.8, 257)
    lean(-24.6, -18.2, -29, 2, 14.3, 4.1, 77)
    # The east hall.
    lean(-1.3, 5.1, -28.4, 1.5, 14.2, 3.7, 257)
    lean(5.1, 11.7, -28.4, 1.5, 14.2, 3.8, 77)
    # The glass along the ridges, and the slots at the garden ends.
    for a, o0 in ((-24.6, -29.4), (5.1, -28.8)):
        p.append([[box(a - .9, a + .9, o0, 2.8)], 13, 15.3, .9, 'gabled', None, 0])
        p.append([[box(a - 1.1, a + 1.1, 2, 3)], 0, 15.3, .9, 'gabled', None, 1])
    # The low hall between them.
    p.append(part(box(-18.2, -1.3, -22.8, .5), 0, 10.2))
    p.append(part(box(-17.5, -8.7, -25.5, -22.8), 0, 5))

    outline = [s.ring([(-19.3, 61.2), (-19.1, 59.6), (-25.8, 59.6), (-26.6, 44.6), (-32.1, 43.8), (-31.6, 36.6), (-18.3, 38.1), (-19.1, 45.5), (-19.1, 54.8), (-13.7, 57.7),
                       (-16, 61.1), (-2.7, 60.9), (-2.7, 42.5), (7.6, 41.6), (7.1, 29.6), (9.3, 29.7), (10.8, 15.6), (10.8, 1.5), (-1.3, 1.5), (-1.3, .5), (-18.2, .5), (-18.2, 2),
                       (-31.5, 2), (-31.5, -3.4), (-36.7, -3.4), (-36.7, -16.3), (-31.5, -16.3), (-31.5, -29), (-18.2, -29), (-18.2, -22.8), (-1.3, -22.8), (-1.3, -28.4), (11.7, -28.4),
                       (11.7, -4.4), (36.8, -4), (36.8, 16.2), (23.2, 16.2), (21.1, 19.9), (20.6, 30.3), (19.9, 38.8), (7.8, 42), (7.2, 74.9), (-18.5, 75.3)])]
    # The palace front: dormers, two rows of tall windows, the balcony over the door.
    mark = ['.#..#.#..#.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 347, 'g': mark}
