"""Musée Bonnat-Helleu, Bayonne: the stone museum on the corner of rue Jacques Laffitte and rue Frédéric Bastiat, with the
former school beside it and the extension that joined them (BLP, Brochet Lajus Pueyo; reopened in November 2025).

The corner is the building's face: two round-headed gables either side of a slate tower. Long slate mansards run back from
it. At the far end of rue Bastiat stands a glass bay shaped like the mansard's end, with a blank concrete wall behind it;
along rue Laffitte the school, whose court is closed by a tall stone wall and by planted terraces.
Sources: OpenStreetMap's outlines; the IGN's lidar heights and orthophoto (both from before or during the works);
photographs and a drone view from above on the architects' site (blp.archi) and the museum's (mbh.bayonne.fr).
Measured (lidar): cornice about 14.6 m, mansards 19.8 m, corner tower 21.3 m, patio roof 16 m, school ridge 18 m.
Estimated from photographs: the glass bay (20 m) and concrete block (18.6 m) on the plan of the low annexe they replaced,
the three terraces (5.2, 8.8, 12.6 m), the low planted strip on the lane, and the school's link to the museum.
`along` runs with rue Bastiat from the corner to the glass bay; `out` runs back along rue Laffitte.
"""


def draw(h):
    import math
    lat, lon = 43.4917, -1.4723
    s = h.site(113.5, lat + 61.7 / 111320, lon + 5.1 / (math.cos(math.radians(lat)) * 111320))
    part, ring = h.part, s.ring
    N, S, E, W = 23.5, 203.5, 113.5, 293.5      # which way a slope falls: rue Bastiat, the court, the glass bay, rue Laffitte
    p = []

    def slope(pts, lo, hi, way):
        p.append([[ring(pts)], lo, hi, hi - lo, 'skillion', way, 0])
    c = 14.6
    museum = [(9.5, 0.4), (35.5, 0.3), (34.9, 9.6), (32.6, 9.9), (32.6, 24.4), (1.6, 27.3), (1.1, 21.7), (0.8, 10.9), (0.8, 2)]
    p.append(part(ring(museum), 0, c))
    p.append(part(ring([(1.0, 0.0), (9.4, -0.2), (9.4, 9.6), (-0.6, 9.4), (-0.7, 1.4)]), 0, c))
    # Mansards on the two streets, their flat tops, and the slopes that fall in to the patio.
    slope([(9, 0.6), (35.3, 0.6), (35.1, 4), (9, 4)], c, 19.9, N)
    p.append(part(ring([(9, 4), (35.1, 4), (34.9, 9.6), (9, 9.6)]), c, 19.7))
    slope([(1.0, 9.4), (4.4, 9.4), (4.8, 27.0), (1.7, 27.3)], c, 19.2, W)
    slope([(4.4, 9.4), (9.6, 9.6), (9.6, 26.6), (4.8, 27.0)], c, 19.2, E)
    slope([(24.0, 9.6), (28, 9.6), (28, 24.9), (24, 25.2)], c, 19.4, W)
    slope([(28, 9.6), (32.6, 9.9), (32.6, 24.4), (28, 24.9)], 17.2, 19.4, E)
    p.append(part(ring([(28, 9.6), (32.6, 9.9), (32.6, 24.4), (28, 24.9)]), c, 17.2))
    slope([(9.6, 20.8), (24, 20.8), (24, 25.2), (9.6, 26.6)], c, 18.8, N)
    # The patio's glass roof, and the long skylights.
    p.append(part(s.box(11.5, 22.5, 11.4, 20.2), c, 16.9, 1.8, 'gabled'))
    p.append(part(s.box(11.5, 30.5, 4.7, 8.0), 19.7, 20.0))
    # The corner: slate tower between two round-headed gables.
    tower = [(1.4, 0.8), (8.8, 0.8), (8.8, 9.0), (0.2, 9.0), (0.2, 1.8)]
    p.append(part(ring(tower), c, 21.3, 5.2, 'mansard'))
    p.append(part(s.box(3.4, 6.6, 3.4, 6.6), 21.0, 21.7))
    for z0, z1, w in ((c, 15.8, 4.1), (15.8, 16.8, 3.6), (16.8, 17.5, 2.8), (17.5, 18.0, 1.7)):
        p.append(part(s.box(5.3 - w, 5.3 + w, -0.6, 1.8), z0, z1))
        p.append(part(s.box(-1.1, 1.3, 5.4 - w, 5.4 + w), z0, z1))
    p.append(part(s.box(2.4, 8.2, -1.2, 0), 4.9, 6.0))            # balconies
    p.append(part(s.box(-1.7, 0, 2.5, 8.3), 4.9, 6.0))
    # The glass bay at the end of rue Bastiat, and the concrete block behind it.
    p.append(part(ring([(35.4, 0.2), (40.1, 0.3), (39.5, 9.7), (34.9, 9.6)]), 0, c))
    slope([(35.4, 0.2), (40.1, 0.3), (39.9, 4), (35.2, 4)], c, 20.3, N)
    p.append(part(ring([(35.2, 4), (39.9, 4), (39.5, 9.7), (34.9, 9.6)]), c, 20.3))
    p.append(part(ring([(32.6, 9.6), (39.5, 9.7), (38.2, 23.8), (32.6, 24.4)]), 0, 18.6))
    # The new galleries between museum and court: a tall stone wall, the roof rising behind it to a long skylight.
    p.append(part(ring([(9.6, 26.6), (33.4, 24.4), (32.8, 33.2), (11.0, 35.4)]), 0, 15.0))
    slope([(9.6, 26.6), (33.4, 24.4), (32.8, 33.2), (11.0, 35.4)], 15.0, 19.0, S)
    # The school: a long wing on rue Laffitte and one across its far end.
    p.append(part(ring([(1.7, 27.4), (10.2, 26.5), (14.2, 53), (16.0, 67.8), (29.9, 66.4), (29.9, 80), (7.9, 82.9), (4.6, 54.9)]), 0, 14.2))
    slope([(1.7, 27.4), (6.9, 26.9), (13.0, 77), (7.4, 78.5), (4.6, 54.9)], 14.2, 18.0, 287)
    slope([(6.9, 26.9), (10.2, 26.5), (16.0, 67.8), (11.9, 68.2)], 16.4, 18.0, 107)
    p.append(part(ring([(6.9, 26.9), (10.2, 26.5), (16.0, 67.8), (11.9, 68.2)]), 14.2, 16.4))
    p.append(part(ring([(11.9, 68.2), (29.9, 66.4), (29.9, 80), (13.4, 82.2)]), 14.2, 16.0))
    slope([(11.9, 68.2), (29.9, 66.4), (29.9, 80), (13.4, 82.2)], 16.0, 17.7, N)
    slope([(7.4, 78.5), (13.0, 77), (13.4, 82.2), (7.9, 82.9)], 14.2, 17.7, 287)
    p.append(part(ring([(3.9, 50.1), (4.6, 50.0), (5.4, 60.6), (5.0, 60.6)]), 0, 14.8))
    # Round the court: a glazed gallery with a planted roof, and two more terraces stepping up to the far wing.
    p.append(part(ring([(14.0, 52.6), (30.9, 51.2), (30.5, 56.4), (14.6, 57.6)]), 0, 5.2))
    p.append(part(ring([(27.6, 33.6), (32.8, 33.2), (31.5, 51.2), (26.9, 51.6)]), 0, 5.2))
    p.append(part(ring([(14.6, 57.6), (30.5, 56.4), (30.1, 62.2), (15.3, 63.2)]), 0, 8.8))
    p.append(part(ring([(15.3, 63.2), (30.1, 62.2), (29.9, 66.4), (16.0, 67.8)]), 0, 12.6))
    p.append(part(ring([(33.4, 30.2), (37.6, 30.5), (34.6, 73.7), (30.2, 73.7)]), 0, 4.2))
    o = [(1.0, 0), (9.4, -0.2), (40.1, 0.3), (38.2, 23.8), (33.6, 24.4), (33.5, 30.2), (37.6, 30.5), (34.6, 73.7), (29.8, 73.7),
         (29.9, 80), (7.9, 82.9), (4.6, 54.9), (1.6, 27.5), (0.8, 10.9), (-0.6, 9.4), (-0.7, 1.4)]
    court = [(11.0, 35.4), (27.6, 33.6), (26.9, 51.6), (14.0, 52.6)]
    mark = ['....###....',
            '....###....',
            '..#######..',
            '.###.#.###.',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the crossing in front of the corner, as in the photographs.
    return {'o': [ring(o), ring(court)], 'p': p, 'v': 158, 'g': mark}
