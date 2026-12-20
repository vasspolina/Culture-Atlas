"""Gallen-Kallela Museum, Tarvaspää, Gallen-Kallelan tie 27, Espoo (Akseli Gallen-Kallela, his own studio castle, 1911-13).

There is no mapped file; OpenStreetMap way 29421642 (name Gallen-Kallelan Museo, wikidata Q1636905) gives the outline used
here: a studio block about 18 by 13 m, ridge running east and west, and a single-storey wing running south-east from its
east end. Massing from the Wikimedia Commons photographs "Tarvaspää (Gallen-Kallelan museo. Gallen-Kallela Museum) 2017 01"
and "Tarvaspaa January 23 2009 01" (both from the south-west: the steep shingled roof sweeping down almost to the ground
with two dormers, the west gable, the arcade of four arches to the right, the octagonal tower behind), the museum's own
archive photographs on Commons from the east and the south-west (the arcade, the tower reaching down the slope), and Esri
aerial imagery (the tower's octagon at the junction of block and wing, the wing's flat roof with skylights).
No dimensions are published that I found: every height is estimated from the photographs, using the doors (about 2 m)
and the arcade (about 4.5 m): eaves about 3.5 m, ridge about 13.5 m, tower about 7 m across and some 19.5 m to its
battlements. `along` runs east (bearing 99) along the studio's north wall from its north-west corner; `out` runs south.
"""
import math


def draw(h):
    s = h.site(99, 60.2065639, 24.8387043)      # the studio's north-west corner, as OpenStreetMap maps it
    part = h.part
    p = []
    # The studio: one great shingled roof, the south slope sweeping down to low eaves.
    p.append(part(s.box(0, 15.2, 0, 12.5), 0, 13.5, 10.0, 'gabled'))
    # Two dormers on the south slope.
    for a in (3.4, 9.0):
        p.append(part(s.box(a, a + 2.4, 8.0, 10.6), 6.4, 10.4, 0.8, 'gabled'))
    # The small gabled porch with the red door, at the west end of the south side.
    p.append(part(s.box(1.0, 4.4, 12.0, 15.0), 0, 4.6, 1.8, 'gabled'))
    # The lower part at the east end of the studio, under the tower.
    p.append(part(s.box(15.2, 18.6, 0, 12.3), 0, 8.5, 3.5, 'hipped'))
    # The wing south-east: its arcade faces south-west; behind it a flat-roofed hall with a low dark roof.
    w = h.site(148.2, *reversed(s.at(12.7, 12.3)))    # along runs down the arcade, out to the south-west
    p.append(part(w.box(0, 11.6, -12.5, -2.6), 0, 4.6))
    p.append(part(w.box(-5.6, 0, -12.4, -4.5), 0, 4.6))                 # its north end, against the studio and the tower
    p.append(part(w.box(1.0, 10.6, -11.5, -3.6), 4.6, 5.8, 1.2, 'hipped'))
    p.append(part(w.box(0, 11.6, -2.6, 0), 3.4, 4.6))                   # the arcade's roof and parapet
    for i in range(5):                                                  # its piers, four arches between them
        a = i * 10.8 / 4
        p.append(part(w.box(a, a + 0.8, -0.8, 0), 0, 3.4))
    # The tower: an octagon, a wider top storey over a string course, cornice and battlements.
    ta, to = 20.0, 1.5
    p.append(part(s.circle(ta, to, 3.3, 8), 0, 14.0))
    p.append(part(s.circle(ta, to, 3.55, 8), 14.0, 18.2))
    p.append(part(s.circle(ta, to, 3.8, 8), 18.2, 18.8))
    for i in range(8):
        x = math.radians(22.5 + 45 * i)
        ca, co = ta + 3.35 * math.cos(x), to + 3.35 * math.sin(x)
        p.append(part(s.box(ca - 0.6, ca + 0.6, co - 0.6, co + 0.6), 18.8, 19.6))
    # The ground it covers: OpenStreetMap's outline.
    o = s.ring([(0, 0), (18.2, 0.1), (29.6, 12.4), (21.8, 19.7), (20.3, 21.1), (15.7, 15.8), (12.7, 12.3), (7.6, 12.3),
                (7.6, 13.5), (2.9, 13.5), (2.9, 14.5), (0, 14.5)])
    mark = ['......#.#.#',
            '......#####',
            '...#..#####',
            '..###.#####',
            '.#####.####',
            '#######.###',
            '#.....##...',
            '#.....#####',
            '#.....#.#.#',
            '#.....#.#.#',
            '###########']
    # Seen from the south-west, as in the photographs: the long roof, the arcade and the tower behind it.
    return {'o': [o], 'p': p, 'v': 35, 'g': mark}
