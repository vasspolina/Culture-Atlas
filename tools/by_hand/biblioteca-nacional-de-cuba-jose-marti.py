"""Biblioteca Nacional de Cuba José Martí, Avenida Independencia y 20 de Mayo, Plaza de la Revolución, Havana
(Evelio Govantes and Félix Cabarrocas, built 1952 to 1957, opened 1958).

From three photographs on Wikimedia Commons, all taken from the plaza side: "Library on Revolution Square, Havana, Cuba
LCCN2010638760.jpg" (head-on), "Coco taxis.JPG" and "Auto am Revolutionsplatz, Havanna, Kuba.jpg" (both from the
south-west), and OpenStreetMap's outline (way 1068759361) with its three parts. The photographs show a stone slab, the
book stack, its broad face to the plaza: a band of tall windows between solid end bays, and a crown one storey high
that stops short of the ends, so the top corners step down. In front of it a low block with a tall entrance portico in
the middle and a small curved parapet on the portico's roof; behind it, out of sight from the plaza, low reading-room
wings round a court (OpenStreetMap: two levels).
Published: the stack is given as 15 floors (OpenStreetMap, press) or 17 (1950s press). Estimated from the photographs
against the slab's mapped length (49 m): the slab 36.5 m to the shoulders and 40 m to the crown, the crown set in 4.5 m
from each end, the solid end bays 9 m wide, the window band set back 0.5 m; the front block 10 m, the portico 11 m on
three piers, the rear wings 9 m. The footprints of the slab, the front block and the wings are OpenStreetMap's three
parts, which are square and match the photographs; only the portico is added in front of them.
`along` runs with the slab's long axis, from south-south-west to north-north-east (bearing 12); `out` runs square to it,
away from the plaza (east-south-east): the front block's face to the plaza is at out = -35.6, the slab from out = -18.5
to -1.8, the wings to out = 36.7.
"""
import math


def draw(h):
    s = h.site(12, 23.12389, -82.38331)
    part = h.part
    p = []
    # The book stack: the two solid end bays, the window band between them set a little back on both broad faces,
    # and the crown set in from both ends.
    p.append(part(s.box(-25.7, -16.7, -18.5, -1.8), 0, 36.5))
    p.append(part(s.box(14.5, 23.5, -18.5, -1.8), 0, 36.5))
    p.append(part(s.box(-16.7, 14.5, -18.0, -2.3), 0, 36.5))
    p.append(part(s.box(-21.2, 19.0, -18.5, -1.8), 36.5, 40.0))
    # The front block on the plaza, two storeys.
    p.append(part(s.box(-22.5, 20.5, -35.6, -18.5), 0, 10.0))
    # The entrance portico in the middle of the front, standing a little forward and higher,
    # with the curved parapet on its roof.
    for a0, a1 in ((-7.0, -5.8), (-1.6, -0.4), (3.8, 5.0)):
        p.append(part(s.box(a0, a1, -38.0, -35.6), 0, 10.0))
    p.append(part(s.box(-7.0, 5.0, -38.0, -35.6), 10.0, 11.0))
    half = [(-1.0 + 4.5 * math.cos(math.radians(a)), -35.6 - 2.2 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    p.append(part(s.ring(half), 11.0, 12.2))
    # The reading-room wings behind the stack, round a court that opens to the east-south-east.
    wings = [(-22.8, -1.8), (-22.8, 35.9), (-11.3, 35.9), (-11.3, 14.8), (7.6, 14.8), (7.6, 36.7), (20.3, 36.7), (20.3, -1.8)]
    p.append(part(s.ring(wings), 0, 9.0))
    # The ground the building covers: OpenStreetMap's outline.
    outline = [(20.5, -18.5), (20.5, -35.6), (-22.5, -35.6), (-22.5, -18.5), (-25.7, -18.5), (-25.7, -1.8), (-22.8, -1.8),
               (-22.8, 35.9), (-11.3, 35.9), (-11.3, 14.8), (7.6, 14.8), (7.6, 36.7), (20.3, 36.7), (20.3, -1.8),
               (23.5, -1.8), (23.5, -18.5)]
    # Its mark: the slab's face with its stepped crown and window band, over the front block and its door.
    mark = ['..#######..',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.#########.',
            '###########',
            '####...####',
            '####...####']
    # Seen from the plaza, as in the photographs: the camera looks east-south-east at the slab's broad face.
    return {'o': [s.ring(outline)], 'p': p, 'v': 102, 'g': mark}
