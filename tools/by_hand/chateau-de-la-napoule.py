"""Chateau de La Napoule: the castle on the shore that the American sculptor Henry Clews and Marie Clews rebuilt from 1918
(La Napoule Art Foundation, as quoted in search results): low flat-roofed ranges round a court, with old and new towers.

Measured: heights and plan, from IGN's LiDAR HD surface and aerial, counted from the level of the court (9 m above the sea). North-west
tower 22 m with a low tiled roof to 23.7; round sea tower 15; north-east tower 14.5; block in the middle of the sea range 9; the
other ranges 7, the round end of the range 8.3; the lower ranges on the court 4.5 to 5.5. OpenStreetMap's outline of the court is up
to 5 m off in the east and is not used.
Seen in photographs from the sea and the air: the square and the round tower with their wider tops, the flat roofs, the full round
end towards the beach; from the gatehouse (Panoramax): the ivy-covered wall with an arch that closes the court towards the garden.
The height where the round tower widens (12.3 m) is read on a photograph from the sea, between two heights known from the LiDAR.
Estimated: the width of the arch and the pointed roof of the round stair turret in the court.
The ground falls 2 to 8 m on the sea side, so the real sea front is taller than drawn. What stands below the court is left out: the
terrace on arches along the shore, its small towers and pavilion. So are the battlements, the garden, the gatehouse 80 m to
the north-west and the separate square tower on the shore to the west.

`along` runs north-east with the shore (bearing 56), `out` runs south-east, to the sea.
"""


def draw(h):
    s = h.site(56, 43.523333, 6.943055)
    b, r, part = s.box, s.ring, h.part
    p = [  # north-west tower, its top a little wider
         part(b(-49.6, -41.2, -24.4, -16.6), 0, 19.5),
         part(b(-50.1, -40.7, -24.9, -16.1), 19.5, 22),
         part(b(-49.4, -41.4, -24.2, -16.8), 22, 23.7, 1.7, 'pyramidal'),
         # west range, the lower one beside it and the stair turret
         part(b(-44.8, -36, -16.6, 3.5), 0, 7),
         part(r([(-41.2, -20), (-36, -19.5), (-29, -16.5), (-29, -5), (-36, -5)]), 0, 5.3),
         part(s.circle(-28.3, -14.6, 2.9, 20), 0, 7.6, 1.6, 'cone'),
         # sea range, the gallery in front of it on the court, the higher block in the middle
         part(b(-36, -12, -1.8, 6.6), 0, 7),
         part(b(-29, -12, -5, -1.8), 0, 4.3),
         part(b(-12.2, 5.8, -3.2, 8.2), 0, 9),
         part(r([(5.8, -.8), (15, -.8), (15, -2.8), (24.8, -2.8), (25.6, 1.8), (20.4, 8.8), (5.8, 8.2)]), 0, 7),
         # the round end of the range, towards the beach
         part(s.circle(20.4, 3.6, 5.6, 32), 0, 8.3),
         # round sea tower, its top a little wider, and the stair turret beside it
         part(s.circle(-27.2, 5.6, 3.7, 28), 0, 12.3),
         part(s.circle(-27.2, 5.6, 4.3, 28), 12.3, 15),
         part(s.circle(-30.6, 3.4, 1.4, 16), 0, 10.5),
         # east range and the north-east tower
         part(r([(11.8, -20.8), (20.2, -24.8), (25.2, -10), (24.8, -2.8), (15, -2.8), (13.6, -12)]), 0, 5.4),
         part(r([(13.8, -25), (13.8, -31.3), (20.4, -31.3), (20.2, -24.8)]), 0, 14.5),
         part(r([(11.8, -20.8), (13.8, -25), (20.2, -24.8)]), 0, 5.4),
         # the wall towards the garden with its arch
         part(r([(-34, -22.6), (-33.6, -24), (-17.4, -28.2), (-17, -26.8)]), 0, 4.8),
         part(r([(-17, -26.8), (-17.4, -28.2), (-14.2, -28.8), (-13.9, -27.4)]), 3.3, 4.8),
         part(r([(-13.9, -27.4), (-14.2, -28.8), (13.8, -29.8), (13.8, -28.4)]), 0, 4.8)]
    mark = ['###........',
            '###........',
            '###........',
            '###.......#',
            '###..##...#',
            '###..##...#',
            '###..##...#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '###########']
    o = r([(-50.1, -24.9), (-40.7, -24.9), (-40.7, -20), (-34, -22.6), (-33.6, -24), (-14.2, -28.8), (13.8, -29.8), (13.8, -31.3), (20.4, -31.3), (20.2, -24.8),
           (25.2, -10), (26, 3.6), (24.4, 7.6), (20.4, 9.2), (5.8, 8.2), (-12.2, 8.2), (-12.2, 6.6), (-23.7, 6.6), (-24.6, 8.8), (-27.2, 9.5), (-29.8, 8.8), (-31, 6.6), (-36, 6.6),
           (-36, 3.5), (-44.8, 3.5), (-44.8, -16.1), (-50.1, -16.1)])
    # From the sea, looking north-west.
    return {'o': [o], 'p': p, 'v': 326, 'g': mark}
