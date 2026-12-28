"""Castello di San Giusto, Piazza della Cattedrale 3, Trieste: the hilltop fortress over the Roman forum, a triangle of walls round one great court: a round
bastion with a square tower on it at the north-west, a pointed bastion at the south, a broad one at the north-east, and the long residential wing between
the round bastion and the cathedral.

Measured, from the region's open 1:5,000 map (volumes with foot and eaves levels, spot levels): the plan and the levels. In metres above the ground at the
cathedral (61.6 m above the sea), on which the drawing stands: court 9.8, deck of the round bastion 15.2, its tower 24.8, long wing 20.4 at the eaves,
walls 17.8 and 19.7, south-west and south houses 18.9 and 20, north-east bastion 14.5 with its two pavilions 18.2, south bastion 11.2. The outlines agree with
the region's 10 cm true orthophoto within about half a metre; the two bastions and the roof lines are drawn from it.
Estimated: how far the roofs rise, the roof of the wing's south half, the buttress tower beside the round bastion, the parapets and the outer slope of the south
bastion. The hill falls to the south and east, so the walls there are really up to about 10 m taller than drawn.
Left out: the ruins of the forum, the battlements' openings, the stairs in the court.

`along` runs east (bearing 90), `out` south.
"""


def draw(h):
    s = h.site(90, 45.646902, 13.773503)
    r, b, part = s.ring, s.box, h.part
    N, EA, S, W = 0, 90, 180, 270

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    c, o, R = -44.3, -67.6, 19
    neck = [(-54.6, -56), (-53.2, -44), (-44, -44), (-30, -54), (-26.5, -58)]
    ne = [(26.7, -55.9), (40.8, -53.6), (99, -43.5), (99.6, -41.5), (54.5, 6.5), (45.8, -.8), (40, -8.5), (37, -34)]
    south = [(-16.8, 45.5), (-49.6, 61.9), (-48.7, 79.2), (-31.2, 74), (1.9, 87.6), (13.2, 60), (.8, 50.8), (4.3, 45)]
    # court
    p = [part(r([(-31, -56), (-24, -55), (22, -36), (38, -33), (49, -25), (39, -9), (4, 44), (-6, 55), (-24, 24), (-38, -1)]), 0, 9.8)]
    # round bastion, parapet, tower, buttress tower
    p += [part(s.circle(c, o, R, 40), 0, 15.2), part(r(neck), 0, 15.2),
          part(s.arc(c, o, R - 1.1, R, 124, 392, 34), 15.2, 16.2),
          part(r([(-45.2, -58.6), (-40.4, -58), (-34.2, -58.6), (-34.5, -69), (-46.2, -70)]), 0, 24.8), part(b(-53, -44.8, -50.6, -44), 0, 19.5)]
    # long wing: north half gabled, south half with a terrace on the court side
    p += [part(r([(-45.4, -58.6), (-32.5, -58.6), (-30.1, -23.8), (-43.2, -23.1)]), 0, 20.4), part(r([(-43.2, -23.1), (-36.9, -23.1), (-35.6, -.7), (-41.7, -.2)]), 0, 19.3),
          part(r([(-31.5, -23.8), (-36.9, -23.1), (-35.6, -.7), (-29.6, -1.6)]), 0, 17.4),
          lean([(-45.8, -57.6), (-39.2, -57.6), (-36.8, -23.4), (-43.5, -23.1)], 20.4, 22.8, 266), lean([(-32.2, -57.6), (-39.2, -57.6), (-36.8, -23.4), (-29.8, -23.6)], 20.4, 22.8, 86),
          lean([(-43.4, -23.1), (-36.7, -23.1), (-35.3, -.6), (-42, -.1)], 19.3, 20.4, 86)]
    # walls
    p += [part(r([(-26.1, -55.5), (-25.6, -57.8), (22.1, -38.7), (26.5, -55.7), (40.7, -53.6), (39.9, -49.5), (37.2, -33.8), (47.6, -26.9), (50.6, -24.8), (39.9, -8.4), (38.4, -9.1), (47, -23.5), (35.1, -31.6), (21.4, -35.4), (20.8, -33.5), (-19.2, -49.9)]), 0, 19.7),
          part(r([(-41.7, -.2), (-27.6, 25), (-25.6, 23.5), (-15, 42.5), (-11.5, 40.5), (-23.2, 22.9), (-36, -.6)]), 0, 17.8),
          part(r([(.8, 41.9), (4.3, 45), (39.9, -8.4), (38.4, -9.1), (40.5, -12.5), (38.6, -14), (8.4, 30.2), (7, 29.5), (8.3, 27.3), (4, 24.4), (-6.5, 33.3), (-2.9, 36.9)]), 0, 17.8)]
    # houses at the south corner
    p += [part(r([(-23.2, 22.9), (-18.4, 19.1), (-6.5, 33.3), (-2.9, 36.9), (-6.7, 39.2), (-7.4, 38.1), (-13.5, 41.6)]), 0, 17.8),
          part(r([(-18.4, 19.1), (-8, 31.3), (-.2, 24.4), (-10, 12.5)]), 0, 18.9),
          part(r([(4.3, 45), (.8, 41.9), (-2.9, 36.9), (-6.7, 39.2), (-7.4, 38.1), (-15, 42.5), (-25.6, 23.5), (-27.6, 25), (-16.8, 45.5), (-9.3, 55.8), (-7.1, 57.4), (-5.3, 57.3), (-1, 53.3)]), 0, 20)]
    # north-east bastion with its parapet and pavilions
    p += [part(r(ne), 0, 14.5), part(r([(40.8, -53.6), (99, -43.5), (99.6, -41.5), (97.8, -41.8), (97.3, -42.7), (40.7, -52.4)]), 14.5, 15.5),
          part(r([(99.6, -41.5), (54.5, 6.5), (53.7, 5.6), (98.3, -41.9)]), 14.5, 15.5),
          part(r([(39.9, -49.5), (53.6, -44.9), (47.6, -26.9), (37.2, -33.8)]), 0, 18.2), part(r([(39.9, -49.8), (54, -45.1), (47.7, -26.5), (37, -33.6)]), 18.2, 19.7, 1.5, 'hipped'),
          part(r([(50.6, -24.8), (63.5, -15.8), (54, -1.5), (47.9, -2.7), (39.9, -8.4)]), 0, 18.2), lean([(49.2, -4.8), (53.9, -1.4), (63.7, -15.9), (57.4, -20)], 18.2, 19.4, 124)]
    # south bastion: outer slope and gun terrace
    p += [part(r(south), 0, 10.2), part(r([(-45.4, 61.9), (-44.9, 71.6), (-29.9, 67.7), (-2.4, 80.2), (4.2, 61.1), (-2, 52), (-16.5, 48.5)]), 0, 11.2)]
    ring = [(c + R * m, o + R * n) for m, n in ((-.6, .8), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87), (0, -1), (.5, -.87), (.87, -.5), (.95, .3))]
    out = [(-41.7, -.2), (-43.2, -23), (-44.6, -44), (-53.2, -44)] + ring + [(-25.6, -57.8), (22.1, -38.7), (26.7, -55.9), (40.8, -53.6), (99, -43.5), (99.6, -41.5), (54.5, 6.5), (45.8, -.8), (40, -8.4), (4.3, 45), (.8, 50.8), (13.2, 60), (1.9, 87.6), (-31.2, 74), (-48.7, 79.2), (-49.6, 61.9), (-16.8, 45.5), (-27.6, 25)]
    return {'o': [r(out)], 'p': p, 'v': 75,
            'g': ['...........',
                  '...###.....',
                  '...###.....',
                  '...########',
                  '...##.#.#.#',
                  '###########',
                  '###########',
                  '###########',
                  '###########',
                  '###########',
                  '...........']}
