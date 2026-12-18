"""Stratford Festival: the Festival Theatre, 55 Queen Street, Stratford, Ontario (Rounthwaite & Fairfield, Robert Fairfield
design architect; opened 1 July 1957 on the site of the 1953 tent; renewal and additions by KPMB Architects, 1997).

The record stands for the theatre company; its address and pin are the Festival Theatre, its main house, which
OpenStreetMap names (way 68829586, "Stratford Festival Theatre", wikidata Q56489597); the pin lies on its roof.
Sources: the Wikipedia article (a circular building of 34 bays, 200 ft (61 m) across, with a foyer round the outside),
the Docomomo Ontario entry (a folded-plate concrete roof "like a tent", with a coronet finial and flagpole) and its
photographs, the 2025 Commons photograph of the south entrance across the Arthur Meighen gardens, and Esri aerial
imagery, which shows a round roof about 66 m across over its eaves, folded into about 17 points.
Published: the 61 m diameter and 34 bays; a height of about 70 ft (21 m) to the top (one source). Estimated from the
photographs: the foyer at 5.5 m, the drum wall and the valleys of the folds at 12 m, the gable points at 17 m, the
roof's apex at 21 m, the coronet to 23.5 m (the flagpole above it is left out), and the backstage block on the north,
toward the river, at 10 m with a raised box to 13 m. The 17 gables are counted from the aerial view and the photographs
(two bays each). The ground outline is OpenStreetMap's; the roof's middle is taken from the aerial view.
`along` runs north from the roof's middle and `out` east, so a point at compass bearing b and radius r is
(r cos b, r sin b).
"""
import math


def draw(h):
    s = h.site(0, 43.374361, -80.968521)
    part = h.part

    def polar(r, b):
        b = math.radians(b)
        return (r * math.cos(b), r * math.sin(b))

    p = []
    # The ground as OpenStreetMap outlines it, in metres east and north of the roof's middle: the foyer that wraps the
    # drum on the south, east and west, and the straight backstage edge on the north.
    en = [(6.8, -47.9), (18.8, -44.3), (33.6, -36.0), (42.1, -22.0), (32.2, -18.7), (36.6, -7.9), (35.9, 1.0),
          (32.1, 10.4), (49.7, 18.5), (44.1, 49.3), (-34.0, 35.5), (-38.8, 29.9), (-32.4, 24.4), (-38.6, 11.1),
          (-40.2, 1.3), (-38.7, -13.2), (-33.7, -26.1), (-22.7, -38.7), (-8.7, -45.3)]
    o = s.ring([(n, e) for e, n in en])
    # The foyer: one storey of glass under a flat roof, round the whole ground.
    p.append(part(o, 0, 5.5))
    # The backstage block to the north, toward the Avon, and the raised box on its east end.
    back = [(32.1, 10.4), (49.7, 18.5), (44.1, 49.3), (-34.0, 35.5), (-38.8, 29.9), (-32.4, 24.4), (0, 28)]
    p.append(part(s.ring([(n, e) for e, n in back]), 0, 10.0))
    c, sn = math.cos(math.radians(30)), math.sin(math.radians(30))
    sq = [(-7, -7), (7, -7), (7, 7), (-7, 7)]
    p.append(part(s.ring([(38 + y * c - x * sn, 27 + x * c + y * sn) for x, y in sq]), 10.0, 13.0))
    # The drum: brick and timber walls of 34 bays, to the valleys of the roof's folds.
    p.append(part(s.ring([polar(30.0, 360 * i / 34) for i in range(34)]), 0, 12.0))
    # The folded roof: a shallow cone to the apex, with 17 gables standing out round its edge, their points outward.
    p.append(part(s.ring([polar(30.0, 360 * i / 34) for i in range(34)]), 12.0, 21.0, 9.0, 'cone'))
    half = 33.0 * math.sin(math.pi / 17) + 0.4
    for i in range(17):
        b = 360 * i / 17 + 10.6
        u = (math.cos(math.radians(b)), math.sin(math.radians(b)))
        w = (-u[1], u[0])
        corners = [(r * u[0] + t * w[0], r * u[1] + t * w[1]) for r, t in ((22.0, -half), (33.0, -half), (33.0, half), (22.0, half))]
        # across = 1: the ridge runs square to the long (tangential) side, so it points out from the middle.
        p.append([[s.ring(corners)], 12.0, 17.0, 5.0, 'gabled', None, 1])
    # The coronet on the apex.
    p.append(part(s.circle(0, 0, 3.0, 16), 20.0, 21.5))
    p.append(part(s.circle(0, 0, 2.2, 16), 21.5, 23.5))
    # Its mark: the entrance front, the flagpole and coronet over the folded roof's gables and the long foyer.
    mark = ['.....#.....',
            '....#.#....',
            '....###....',
            '..#######..',
            '.#.#####.#.',
            '###.###.###',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#']
    # The entrance faces south-south-east across the gardens, so the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 346, 'g': mark}
