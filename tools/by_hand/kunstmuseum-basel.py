"""Kunstmuseum Basel, St. Alban-Graben 16 and 20, Basel: the Hauptbau (Rudolf Christ and Paul Bonatz, 1931 to 1936)
and, across the Dufourstrasse, the Neubau (Christ & Gantenbein, competition 2010, opened 2016), joined underground.

There is no mapped file for this record. The outlines are OpenStreetMap's (Geodaten Kanton Basel-Stadt): relation
5279724, "Kunstmuseum Basel | Hauptbau", with its two courts as inner rings, and way 295287955, "Kunstmuseum Basel |
Neubau". The record's pin lies inside the Hauptbau's south-east wing. In the Hauptbau's own frame the plan is almost
exactly square: a block of 47.8 by 67.1 m round the main court (21.5 by 34.4 m), wings 13 m deep and a 19.5 m south wing,
and behind it a lower annex of 36 by 28 m (and 27.5 by 10 m beyond) round a small second court.

Photographs (Wikimedia Commons: the St. Alban-Graben front from the north-east, 2017; the same front from the west with
the Neubau behind; the Dufourstrasse from the north with both buildings) show a grey limestone block of three tall
storeys under a plain cornice, an open arcade of ten round arches on columns along the St. Alban-Graben front (a solid
bay at the Dufourstrasse corner), a low roof behind the cornice with glazed lanterns at the corners, and at the west end
of the front a lower stone wing with a tiled roof. The Neubau is a flat-topped block of grey brick with canted faces.

Published: three storeys above ground for both; the Neubau's eaves "correspond to those of the Hauptbau"
(Hochbauamt Basel-Stadt, project sheet 2016), whose above-ground wall area (3,637 m2) over the outline's perimeter
(173 m) gives 21 m. Estimated from that and the photographs: cornice of both 21 m, the Hauptbau's low roofs to 23.5 m,
lanterns to 25 m, arcade 8.5 m high and 4.5 m deep, the lower west wing 14 m with its roof to 17.5 m, the south annex
16 m (it was not seen in any photograph or aerial view; height a guess). `along` runs east-north-east along the
St. Alban-Graben front from the Hauptbau's north-west corner; `out` runs south-south-east, into the block.
"""


def draw(h):
    # The Hauptbau's north-west corner on the St. Alban-Graben; the front runs at 64.8 degrees.
    s = h.site(64.8, 47.5542254, 7.593719)
    part = h.part
    p = []
    court = s.box(13.1, 34.6, 13.2, 47.6)
    court_s = s.box(18.2, 29.2, 73.0, 88.0)
    hauptbau = s.ring([(0, 0), (47.8, 0), (47.8, 67.1), (41.8, 67.1), (41.8, 95.4), (37.4, 95.4), (37.4, 105.7),
                       (9.9, 105.7), (9.9, 95.4), (5.7, 95.4), (5.8, 67.1), (0, 67.1)])
    neubau = s.ring([(85.5, 0.4), (97.3, 0.4), (100.7, -4.0), (103.9, -8.1), (112.5, 0.6), (114.6, 2.7), (136.9, 16.2),
                     (132.9, 19.9), (121.2, 31.1), (113.2, 26.3), (100.6, 41.4), (86.9, 34.4), (76.9, 31.7),
                     (81.9, 13.2)])

    # The lower stone wing at the west end of the front, under a tiled hipped roof.
    p.append(part(s.box(0, 8.0, 0, 13.2), 0, 17.5, 3.5, 'hipped'))
    # The front wing over the arcade: the hall behind the arches, the floors above, the solid corner bay.
    p.append(part(s.box(8.0, 43.0, 4.5, 13.2), 0, 8.5))
    p.append(part(s.box(8.0, 43.0, 0, 13.2), 8.5, 21.0))
    p.append(part(s.box(43.0, 47.8, 0, 13.2), 0, 21.0))
    # The columns of the ten arches, and the pier at the west end.
    p.append(part(s.box(8.0, 9.6, 0, 1.2), 0, 8.5))
    for i in range(1, 10):
        a = 8.0 + 3.5 * i
        p.append(part(s.box(a - 0.5, a + 0.5, 0.2, 1.2), 0, 8.5))
    # The west, east and south wings round the main court.
    p.append(part(s.box(0, 13.1, 13.2, 67.1), 0, 21.0))
    p.append(part(s.box(34.6, 47.8, 13.2, 67.1), 0, 21.0))
    p.append(part(s.box(13.1, 34.6, 47.6, 67.1), 0, 21.0))
    # Low roofs behind the cornice, one over each wing.
    for a0, a1, o0, o1 in ((8.0, 47.8, 0, 13.2), (0, 13.1, 13.2, 67.1), (34.6, 47.8, 13.2, 67.1), (13.1, 34.6, 47.6, 67.1)):
        p.append(part(s.box(a0 + 0.6, a1 - 0.6, o0 + 0.6, o1 - 0.6), 21.0, 23.5, 2.5, 'hipped'))
    # The glazed lanterns at the corners of the roof.
    for a0, a1, o0, o1 in ((2.0, 11.0, 3.0, 11.0), (36.5, 45.8, 3.0, 11.0), (2.0, 11.0, 55.0, 64.0), (36.5, 45.8, 55.0, 64.0)):
        p.append(part(s.box(a0, a1, o0, o1), 21.0, 25.0))
    # The lower annex behind the south wing, round its small court.
    annex = s.ring([(5.8, 67.1), (41.8, 67.1), (41.8, 95.4), (37.4, 95.4), (37.4, 105.7), (9.9, 105.7), (9.9, 95.4),
                    (5.7, 95.4)])
    p.append([[annex, court_s], 0, 16.0, 0, '', None, 0])
    # The Neubau across the Dufourstrasse, its eaves level with the Hauptbau's.
    p.append(part(neubau, 0, 21.0))

    # Its mark: the St. Alban-Graben front, the cornice, the windows, the arcade of round arches.
    mark = ['..##....##.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from across the St. Alban-Graben, looking south-south-east at the arcade, the Neubau to the left.
    return {'o': [hauptbau, court, court_s, neubau], 'p': p, 'v': 150, 'g': mark}
