"""Overloon War Museum (Oorlogsmuseum Overloon): the great dark metal hall of the vehicles in the woods, the lower halls
beside it, and the slanting front building of 2006 with the entrance.

Sources: the national building register (buildings 0756100000000007 and 0756100000000088: outlines), 3DBAG (roof planes
measured from the air, 2024), the AHN lidar surface and the newest national aerial (PDOK); image-search copies of
photographs of the hall's side and of the entrance front (overloonnieuws.nl, tomasconceptcreation.com, alamy.com) and
of the model for the new facade (lamersenvisser.nl). Dutch Wikipedia for the extension of 2006.
Measured: the plan and the roofs: the hall's shallow ridge at 8.4 m, falling to 7.6 and 8.1 m, the lower halls at 5.3 m with
a glazed ridge to 7.2 m, the front building at 5.4 m, its slanting roof from 5.8 to 6.9 m and its raised block at 8.3 m.
Left out: the wing north-west of the front building, still in the lidar but gone from the newest aerial; the ticket gate
at the park's edge and the shed north of the front building; the bicycle bridge; the roof lights and solar panels.
`along` runs from the entrance through the hall, east (bearing 95); `out` runs to the right, south.
"""


def draw(h):
    s = h.site(95, 51.570277777, 5.957777777)
    part = h.part
    p = []
    N, S = 5, 185

    def flat(ring, top, base=0):
        p.append(part(s.ring(ring), base, top))

    def slope(ring, base, low, high, falls):
        q = part(s.ring(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        p.append(q)
    # the great hall
    slope([(-26.4, 10.5), (-25.9, -36.0), (108.7, -34.4), (108.3, 11.7)], 0, 7.6, 8.4, N)
    slope([(-26.4, 10.5), (108.3, 11.7), (108.2, 25.8), (-26.6, 24.6)], 0, 8.3, 8.4, S)
    slope([(33.4, 25.1), (108.2, 25.8), (107.8, 55.5), (33.1, 54.8)], 0, 8.1, 8.3, S)
    # the lower halls
    flat([(-73.8, 13.8), (-62.0, 4.4), (-46.2, 22.2), (-31.8, 22.3), (-31.5, 4.1), (-26.4, 4.0), (-26.6, 24.6), (33.4, 25.1), (33.1, 54.8),
          (32.8, 75.2), (-17.6, 74.6), (-17.5, 64.5), (-22.0, 64.4), (-22.1, 66.5), (-34.4, 66.4), (-34.1, 41.4), (-53.0, 41.1), (-72.5, 19.2)], 5.3)
    flat([(-16.8, 24.6), (-6.5, 24.8), (-6.4, 32.3), (-16.9, 31.6)], 6.5, 5.3)
    p.append(part(s.box(-6.5, 22.8, 46.9, 52.4), 5.3, 7.2, 1.9, 'gabled'))
    # the front building of 2006
    flat([(-45.0, -17.4), (-53.9, -10.1), (-62.9, -20.6), (-74.8, -11.2), (-62.0, 3.3), (-42.2, -14.2)], 5.4)
    flat([(-45.0, -17.4), (-53.7, -27.2), (-62.4, -19.9), (-53.9, -10.1)], 8.3)
    slope([(-86.8, -0.6), (-73.2, 14.3), (-61.5, 4.0), (-74.8, -11.2)], 0, 5.8, 6.9, 318)
    flat([(-73.8, 13.8), (-86.8, -0.6), (-88.3, 0.8), (-84.3, 5.3), (-85.7, 6.5), (-82.1, 10.5), (-83.5, 11.8), (-78.3, 17.6)], 5.2)
    flat([(-73.8, 13.8), (-83.5, 22.2), (-80.3, 26.2), (-72.5, 19.2)], 5.0)
    o = [(-26.4, 4.0), (-25.9, -36.0), (108.7, -34.4), (107.8, 55.5), (33.1, 54.8), (32.8, 75.2), (-17.6, 74.6), (-17.5, 64.5), (-22.1, 66.5),
         (-34.4, 66.4), (-34.1, 41.4), (-53.0, 41.1), (-72.5, 19.2), (-80.3, 26.2), (-83.5, 22.2), (-78.3, 17.6), (-83.5, 11.8), (-82.1, 10.5),
         (-85.7, 6.5), (-84.3, 5.3), (-88.3, 0.8), (-62.9, -20.6), (-53.7, -27.2), (-42.2, -14.2), (-62.0, 4.4), (-46.2, 22.2), (-31.8, 22.3), (-31.5, 4.1)]
    mark = ['....#######',
            '....#######',
            '....#######',
            '....#######',
            '.#..#######',
            '###.#######',
            '#######....',
            '.######....',
            '...####....',
            '...####....']
    return {'o': [s.ring(o)], 'p': p, 'v': 70, 'g': mark}
