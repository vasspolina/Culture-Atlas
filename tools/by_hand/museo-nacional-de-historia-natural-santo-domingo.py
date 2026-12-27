"""Museo Nacional de Historia Natural "Prof. Eugenio de Jesús Marcano", Plaza de la Cultura, Santo Domingo. Built in 1974,
opened to the public in 1982 (El Caribe). Architect not found.

Measured: the plan, from Esri World Imagery: four corner blocks with some rounded corners, a hall and links between them, the
entrance recess and its porch on the south, a small court on the north. OpenStreetMap has one plain rectangle, a little small
and about 5 m further west. From photographs (gpsmycity, WhichMuseum, Diario Libre; all of the south front): the south-west
block's blind upper wall carried out over a set-back wall with a mural, the rounded pier beside it, the two storeys of
windows between white bands in the recess, the porch on raking legs.
Estimated: all heights, from the porch, the storeys and a parked car. The south-east block is drawn as the mirror of the
south-west one; the overhangs on the east and west sides are drawn from the matching notches in the roof, not from a
photograph. The north side was not seen from the ground.
`along` runs with the south front (bearing 75), `out` runs to its right, south-southeast, both from the middle of the roof.
"""
import math


def draw(h):
    s = h.site(75, 18.470606, -69.908814)
    part, box = h.part, s.box

    def block(a0, a1, o0, o1, round_):
        """Corners in order: (a0,o0) (a1,o0) (a1,o1) (a0,o1); those named in round_ are rounded."""
        r, pts = 2.4, []
        for i, (a, o, da, do, t0) in enumerate(((a0, o0, 1, 1, 180), (a1, o0, -1, 1, 270), (a1, o1, -1, -1, 0), (a0, o1, 1, -1, 90))):
            if i in round_:
                for k in range(6):
                    t = math.radians(t0 + 18 * k)
                    pts.append((a + da * r + r * math.cos(t), o + do * r + r * math.sin(t)))
            else:
                pts.append((a, o))
        return s.ring(pts)

    p = []
    top, lip = 10.6, 5.4
    # South-west and south-east blocks: upper walls, set-back lower walls, rounded piers.
    p.append(part(block(-21.4, -7.8, 6.2, 23.3, (0, 2)), lip, top))
    p.append(part(box(-19.2, -8.2, 8.4, 21), 0, lip))
    p.append(part(block(-11.4, -7.8, 14, 23.3, (2,)), 0, lip))
    p.append(part(block(-21.4, -16, 6.2, 9.8, (0,)), 0, lip))
    p.append(part(block(7.6, 21, 4.8, 23.1, (1, 3)), lip, top))
    p.append(part(box(8, 18.8, 7, 20.8), 0, lip))
    p.append(part(block(7.6, 11.2, 14, 23.1, (3,)), 0, lip))
    p.append(part(block(16, 21, 4.8, 8.4, (1,)), 0, lip))
    # North-west and north-east blocks.
    p.append(part(block(-21.6, -8, -23.3, -8, (1, 3)), lip, top))
    p.append(part(block(-19.4, -8, -23.3, -10.2, (1,)), 0, lip))
    p.append(part(block(-21.6, -16, -11.6, -8, (3,)), 0, lip))
    p.append(part(block(7.4, 20.8, -23.7, -9.2, (0, 2)), lip, top))
    p.append(part(block(7.4, 18.6, -23.7, -11.4, (0,)), 0, lip))
    p.append(part(block(15, 20.8, -12.8, -9.2, (2,)), 0, lip))
    # The hall and what joins the blocks.
    p.append(part(box(-10.5, 11.5, -6.2, 14.2), 0, 9.4))
    p.append(part(box(-.5, 11.5, -12, -6.2), 0, 9.4))
    p.append(part(box(-8.2, -.5, -12, -6.2), 0, 5))
    p.append(part(box(-8.2, 10, -17.2, -14), 0, 9.4))
    p.append(part(box(-18.7, -10.5, -8, 6.2), 0, 8.8))
    p.append(part(box(11.5, 17, -9.2, 4.8), 0, 5))
    p.append(part(box(-2.8, 3.8, -5, -.8), 9.4, 10.2))
    # Entrance recess: white bands, the piers between them, the raised porch on raking legs.
    p.append(part(box(-7.8, 7.6, 14.2, 16.4), 7.6, 9.2))
    p.append(part(box(-7.8, 7.6, 14.2, 17.6), 3.9, 5.3))
    for a in (-7.6, -2.6, 2.4, 7):
        p.append(part(box(a, a + .5, 14.2, 16), 0, 7.6))
    p.append(part(box(-7.6, 3.4, 14.2, 22), 0, .8))
    p.append(part(s.ring([(-7.4, 17.6), (2.2, 17.6), (3, 23), (.6, 23), (-1, 21.4), (-7.4, 21.4)]), 3.8, 4.9))
    for a in (-6.8, -3.8, -.8, 1.8):
        p.append(part(box(a, a + .6, 20, 20.9), .8, 3.8))
    outline = s.ring([(-21.6, -23.3), (-8, -23.3), (-8, -17.2), (7.4, -17.2), (7.4, -23.7), (20.8, -23.7), (20.8, -9.2), (17, -9.2),
                      (17, 4.8), (21, 4.8), (21, 23.1), (7.6, 23.1), (7.6, 16.4), (-7.8, 16.4), (-7.8, 23.3), (-21.4, 23.3),
                      (-21.4, 6.2), (-18.7, 6.2), (-18.7, -8), (-21.6, -8)])
    mark = ['####...####',
            '###########',
            '####.#.####',
            '###########',
            '#.##...##.#',
            '#.#######.#',
            '#.##.#.##.#']
    return {'o': [outline], 'p': p, 'v': 8, 'g': mark}
