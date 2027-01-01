"""Bequia Heritage Museum (Bequia Boat Museum), above Friendship Bay, Bequia: two pavilions of the Bequia Heritage
Foundation, opened in 2013, for the island's whaleboats and an Amerindian canoe.

Both are single rooms under a hipped metal roof with a lower verandah roof all round on timber posts. The larger,
southern one is the boat shed, its sides closed with lattice; the smaller one, turned 45 degrees, has a walled room
with a whaleboat under its verandah. From photographs captioned as the museum (bequiabeachhotel.com: both pavilions
from the north-east with the bay between them; moneyformangos.com, islandinthenet.com, alamy.com: the verandah and the
boats; the foundation's own sign is on the gate pier) and OpenStreetMap's outlines (ways 504049056 and 1304564439,
beside the museum's own node), taken as the roofs' edges; Esri World Imagery (zoom 17 only) shows both white roofs
there. No height is published: eaves 2.7 m are read from the posts beside a door in the verandah photographs; the
ridges (5 m and 6.2 m) are estimates from the view of both pavilions. The verandah's depth (2.2 m) is an estimate.
The frame is at the record's pin, between the two: `along` runs east, `out` south.
"""

SHED = [(-0.2, 7.2), (14.0, 6.0), (15.6, 24.6), (1.4, 25.8)]
ROOM = [(-8.8, -2.3), (-2.2, -9.0), (6.6, -0.3), (0.1, 6.4)]


def draw(h):
    s = h.site(90)
    p = []
    for ring, ridge in ((SHED, 6.2), (ROOM, 5.0)):
        core = s.inset(ring, 2.2)
        p += [h.part(s.ring(core), 0, 3.3),
              h.part(s.ring(ring), 2.7, 3.4, 0.7, 'hipped'),          # the verandah roof
              h.part(s.ring(core), 3.3, ridge, ridge - 3.5, 'hipped')]
        post = s.inset(ring, 0.25)
        mid = [((post[i][0] + post[i - 1][0]) / 2, (post[i][1] + post[i - 1][1]) / 2) for i in range(4)]
        for a, o in post + mid:
            p.append(h.part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 2.7))
    mark = ['...........',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    return {'o': [s.ring(SHED), s.ring(ROOM)], 'p': p, 'v': 215, 'g': mark}
