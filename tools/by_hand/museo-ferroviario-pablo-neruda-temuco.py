"""Museo Nacional Ferroviario Pablo Neruda, Temuco: the engine roundhouse, a brick and concrete ring of stalls around a
turntable, with the white membrane dome put over its yard in the 2018 project by Chauriye Stager Arquitectos (ArchDaily).

Sources: OpenStreetMap's outline of the ring (way 95040797: centre and outer radius, 54 m, are measured from it); Esri
World Imagery (radii of the upper roof and the dome); ArchDaily's drone photographs of the south side and from above;
photographs of the inside. No height is published: the heights are scaled from the drone photograph of the south side by
the dome's measured width, and checked against the carriages inside. All are estimates.
From outside in: a low roof over the ends of the stalls, a higher roof above a band of windows, a white drum, the dome
and its small cap. The way in is a gap in the south side under a canopy with a zigzag edge.
Not drawn: the ticket office beside it and the concrete coal tower 240 m to the south, both on the museum's ground.
`along` runs north and `out` runs east, from the centre of the dome.
"""


def draw(h):
    s = h.site(0, -38.725896, -72.570973)
    part = h.part
    p = [
        # the outer ring, open on the south between the bearings 152 and 182
        part(s.arc(0, 0, 45.5, 53.9, 181.8, 512.4, 66), 0, 7.0),
        part(s.arc(0, 0, 46.0, 50.0, 181.8, 512.4, 66), 7.0, 7.6),
        # the higher ring: windows, then its roof
        part(s.circle(0, 0, 45.6, 60), 0, 10.2),
        part(s.circle(0, 0, 46.8, 60), 10.2, 10.8),
        # drum and dome
        part(s.circle(0, 0, 35.0, 54), 10.8, 14.4),
        part(s.circle(0, 0, 39.3, 64), 14.0, 21.8, 7.6, 'dome'),
        part(s.circle(0, 0, 4.6, 24), 21.0, 22.8, 1.0, 'dome'),
        # the way in: brick walls either side, the canopy and its posts
        part(s.ring([(-44.5, 0.6), (-51.0, 0.6), (-51.0, 1.6), (-44.5, 1.6)]), 0, 9.6),
        part(s.ring([(-41.2, 18.4), (-46.6, 21.0), (-46.2, 21.9), (-40.8, 19.3)]), 0, 9.6),
        part(s.ring([(-44.0, 0.4), (-50.0, 0.4), (-49.0, 4.0), (-52.0, 8.2), (-48.6, 11.2), (-49.8, 15.4), (-46.2, 19.6),
                     (-41.5, 18.4)]), 9.4, 10.9),
        part(s.box(-51.4, -50.6, 7.7, 8.5), 0, 9.4),
        part(s.box(-49.4, -48.6, 14.7, 15.5), 0, 9.4),
    ]
    g = ['...........',
         '.....#.....',
         '...#####...',
         '.#########.',
         '###########',
         '..#######..',
         '.#########.',
         '.#.#.#.#.#.',
         '###########',
         '#.#.....#.#',
         '###.....###']
    return {'o': [s.arc(0, 0, 45.6, 53.9, 181.8, 512.4, 66)[:67] + [s.at(-41, 18.5), s.at(-49.8, 15.4), s.at(-52, 8.2), s.at(-50, 0.4),
                  s.arc(0, 0, 45.6, 53.9, 181.8, 512.4, 66)[0]]],
            'p': p, 'v': 349, 'g': g}
