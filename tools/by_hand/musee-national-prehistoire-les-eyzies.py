"""Musée national de Préhistoire, Les Eyzies: a stepped group under the cliff, from the street up to the old castle.

The entrance building stands low on the forecourt; behind it a stone terrace, a white round tower and the long stone wall
of the galleries with a zinc-coloured roof set back on top (Jean-Pierre Buffi, opened in 2004). Two plain stone blocks with
slit windows by Yves-Marie Froidevaux (1950s and 1960s) stand on the street. The castle, the museum's first home, stands
on a ledge to the west with a ruined front beside it.
Sources: OpenStreetMap's outlines; the IGN's lidar surface, terrain and orthophoto; an air view and the buildings' history
in Archeologia, July-August 2023 (PDF on culture.gouv.fr); photographs of the entrance and the castle (Wikimedia Commons).
Measured (lidar, above the forecourt at 70 m): entrance roof 6.8 m, terrace 13.7 m, long wall 17 m, gallery roof 18.9 m,
street blocks 10 and 12.3 m, castle 28.5 m. The site climbs the hill and the map is flat, so the rock the galleries and
the castle stand on is drawn as part of them.
Estimated from photographs: the round tower (17.6 m), the ruined front (21 m) and its ledge, the canopy at the door.
`along` runs east with the long wall; `out` runs south, toward the street.
"""


def draw(h):
    s = h.site(91, 44.936268, 1.013903)
    part, box, ring = h.part, s.box, s.ring
    p = []
    # The galleries: the long wall, the block at its east end, the lower room at its west end, the roof set back.
    p.append(part(box(-6, 57.6, 0.6, 2.2), 0, 17.2))
    p.append(part(box(3.3, 57.0, -13.6, 0.6), 0, 16.6))
    p.append(part(box(3.3, 47.6, -13.0, 0.2), 16.6, 18.9))
    for a in range(8, 47, 5):
        p.append(part(box(a - 0.6, a + 0.6, -3.4, -2.0), 18.9, 19.15))
    p.append(part(box(-6, 3.3, -11.5, 0.6), 0, 14.6))
    p.append(part(box(-4.5, 2.5, -4.5, 0.6), 14.6, 16.4))
    # The terrace in front of them, sloping down to the east, and the round tower on it.
    p.append(part(ring([(-24.5, -5), (-6, -12), (-6, 2.2), (-6, 5.5), (-11.7, 5.3), (-20, 2.7), (-25.5, -2)]), 0, 13.7))
    p.append(part(box(-6, 3, 2.2, 5.4), 0, 12.7))
    p.append(part(box(3, 9.5, 2.2, 5.3), 0, 11.4))
    p.append(part(box(9.5, 16, 2.2, 5.1), 0, 10.2))
    p.append(part(s.circle(-12, -8.5, 2.7, 24), 13.7, 17.6))
    p.append(part(s.arc(-12, -8.5, 4.6, 5.0, 100, 250, 12), 13.7, 15.6))
    # The entrance building: the low stone front, the roof behind it and the canopy over the door.
    p.append(part(ring([(-43.8, 3.5), (-25.8, 20.2), (-22.8, 17.0), (-40.8, 0.3)]), 0, 4.5))
    p.append(part(ring([(-41.6, -0.4), (-39.5, -7.5), (-36, -7), (-25.5, -2), (-20, 2.7), (-11.7, 5.3), (-15.8, 9.6), (-26.5, 13.4)]), 0, 6.2))
    p.append(part(ring([(-41.6, -0.4), (-39.5, -7.5), (-36, -7), (-25.5, -2), (-20, 2.7), (-11.7, 5.3), (-22.4, 16.8), (-23.6, 16.2)]), 6.2, 6.8))
    p.append(part(ring([(-48.5, -1.7), (-45.2, -5.0), (-42, -2), (-45.8, 1.7)]), 0, 3.4))
    # The two older blocks on the street.
    p.append(part(ring([(-9.9, 8.0), (4.3, 10.7), (2.3, 21.6), (-12.2, 18.6)]), 0, 10.0))
    p.append(part(ring([(-12.2, 18.6), (2.3, 21.6), (1.8, 24.6), (-12.7, 21.7)]), 0, 5.7))
    p.append(part(ring([(-12.7, 21.7), (1.8, 24.6), (1.5, 26.6), (-13.1, 23.5)]), 0, 7.0))
    p.append(part(ring([(8.3, 9.2), (16.3, 9.8), (15.8, 27.2), (7.3, 26.4)]), 0, 12.3))
    p.append(part(ring([(3.8, 13.0), (8.2, 12.5), (7.7, 21.0), (2.4, 21.0)]), 0, 6.5))
    # The castle on its ledge, and the ruined front beside it.
    castle = [(-31.0, -17.4), (-22.2, -16.6), (-26.1, -2.2), (-36.1, -6.7)]
    p.append(part(ring(castle), 0, 27.4))
    p.append([[ring(castle)], 27.4, 28.7, 1.3, 'gabled', 101, 0])
    p.append(part(ring([(-48.5, -17.5), (-31.0, -17.4), (-36.1, -6.7), (-40.2, -9.5), (-47.7, -14.1)]), 0, 14.2))
    p.append(part(ring([(-46, -15.6), (-39, -11.6), (-39.3, -11.0), (-46.3, -15.0)]), 14.2, 21.0))
    p.append(part(ring([(-39, -11.6), (-35, -9.4), (-35.3, -8.7), (-39.3, -11.0)]), 14.2, 18.4))
    p.append(part(s.circle(-46.2, -14.9, 0.9, 12), 14.6, 17.0))
    o = [(-48.5, -17.5), (-22.2, -17), (-6, -12), (3.3, -13.6), (57.0, -13.6), (57.6, 2.2), (16, 2.2), (16.0, 9.8), (15.8, 27.2), (7.3, 26.4), (7.7, 21.0), (2.4, 21.0),
         (1.5, 26.6), (-13.1, 23.5), (-9.9, 8.0), (-11.7, 5.3), (-25.8, 20.2), (-43.8, 3.5), (-48.5, -1.7), (-45.2, -5), (-40.2, -9.5), (-47.7, -14.1)]
    mark = ['.###.......',
            '.###.......',
            '.###.#####.',
            '.#########.',
            '...########',
            '...########',
            '....####.##',
            '###.####.##',
            '#######..##',
            '######.####',
            '######.####']
    # From the south, over the street, as in the air view: the castle to the left, the long wall behind.
    return {'o': [ring(o)], 'p': p, 'v': 10, 'g': mark}
