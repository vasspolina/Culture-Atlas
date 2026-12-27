"""Slovak National Theatre, the new building on Pribinova, Bratislava (Peter Bauer, Martin Kusy, Pavol Panak; opened 14 April
2007): two white stone blocks, opera and drama, with a stage tower each, split by a glazed passage and scooped out on the
river side by a round forecourt with a curved glass wall under a sloping stone brim.

The plan is OpenStreetMap's, which maps the blocks, the two towers, the roof storeys and the brim; checked on the aerial
picture. No height is published and no open height model of the city could be reached. The heights are scaled from a
photograph taken across the Danube before Eurovea hid the front, against the mapped lengths of the two sides it shows:
blocks 21 m, glass wall 13.5, west tower 33.5, east tower 36 and its dark cap 39; expect an error of about 2 m. The roof
storeys, the deck on the north side (5 m) and the glass stair domes are estimates from photographs.
`along` runs east-south-east with the river front (bearing 96.3), `out` runs to the river.
"""
import math


def draw(h):
    s = h.site(96.3, 48.1413643, 17.1235003)
    b, part, ring = s.box, h.part, s.ring
    west = [(-8.3, -18.1), (-8.2, 12.5), (-17.2, 13.4), (-26.5, 17.9), (-32.4, 23.6), (-37.8, 31.2), (-40.0, 38.3), (-40.7, 47.5), (-71.9, 47.7), (-71.6, -16.2), (-68.6, -18.8)]
    east = [(-1.3, -28.6), (-1.0, 9.1), (9.6, 10.2), (18.8, 13.5), (26.3, 20.6), (31.8, 28.8), (35.1, 36.5), (35.4, 47.0), (71.1, 47.3), (71.4, 37.3), (76.0, 37.2), (75.7, -26.8), (72.7, -29.9)]
    p = [
        # The two blocks, and the strip of lower building along their street sides.
        part(ring(west), 0, 21.0),
        part(ring(east), 0, 21.0),
        part(b(-77.0, -71.6, -20.0, 38.8), 0, 5.0),
        # Drama on the west: its roof storey and its stage tower with the two prows.
        part(ring([(-28.8, 6.8), (-15.7, 6.5), (-15.9, 1.7), (-23.7, 2.0), (-23.6, -5.3), (-29.6, -11.0), (-46.1, -11.2), (-50.6, -15.5), (-65.3, -0.7), (-68.4, 2.6), (-64.6, 7.0),
                   (-64.4, 23.7), (-57.9, 30.1), (-51.7, 30.1), (-51.6, 37.7), (-46.9, 37.7), (-46.6, 22.9), (-46.8, 20.5), (-32.1, 6.5)]), 21.0, 24.0),
        part(ring([(-59.5, 6.4), (-59.6, 15.1), (-51.4, 22.9), (-46.6, 22.9), (-46.8, 20.5), (-32.1, 6.5), (-28.8, 6.8), (-28.9, -0.4), (-36.7, -7.3), (-45.5, -7.6)]), 21.0, 33.5),
        # Opera on the east: the roof storeys before and behind, the stage tower and its dark cap.
        part(ring([(51.2, 12.2), (51.3, 31.2), (41.3, 31.5), (41.3, 29.3), (45.7, 25.4), (20.8, -0.9), (16.2, 3.3), (13.4, 3.5), (13.3, -6.1), (27.2, -6.6), (29.4, -4.2)]), 21.0, 24.0),
        part(ring([(61.0, 2.5), (64.9, 6.7), (69.7, 2.1), (66.7, -0.6), (66.5, -6.6), (75.7, -15.7), (75.7, -26.8), (72.7, -29.9), (58.7, -30.1), (51.0, -22.2), (46.1, -21.9),
                   (42.6, -25.4), (38.2, -20.9), (44.6, -19.3), (63.6, -0.1)]), 21.0, 25.0),
        part(ring([(44.6, -19.3), (26.4, -1.2), (45.3, 18.0), (63.6, -0.1)]), 21.0, 39.0, 3.0, 'mansard'),
        # The glazed passage between the blocks, its arched end on the forecourt and its canopy on the north deck.
        part(b(-8.3, -1.1, -14.0, 24.0), 0, 19.0, 3.0, 'round'),
        part(b(-8.3, -1.1, 24.0, 31.2), 0, 15.0, 3.5, 'round'),
        part(b(-8.4, -1.3, -31.8, -14.0), 5.0, 9.5, 3.0, 'round'),
        # The barrel of glass on the east side of the forecourt, rising from its arch to the roof.
        part(b(15.9, 19.0, 47.0, 55.5), 0, 15.0, 3.5, 'round'),
        part(b(19.0, 22.5, 47.0, 55.5), 0, 18.0, 3.5, 'round'),
        part(b(22.5, 46.3, 47.0, 55.5), 0, 21.5, 3.5, 'round'),
        part(s.circle(22.4, 55.4, 3.5, 20), 0, 10.0),
        # The river front's low outworks: the terrace storeys, the long canopy, the stair at the west corner.
        part(ring([(46.3, 47.1), (76.0, 47.0), (77.7, 55.9), (61.1, 59.2), (61.1, 62.1), (26.5, 62.5), (26.5, 55.5), (46.3, 55.5)]), 0, 4.0),
        part(b(-71.4, -40.7, 47.5, 57.5), 0, 4.0),
        part(b(-71.4, -16.6, 50.7, 54.4), 5.0, 5.8),
        # The deck of the north entrance, its two glass stair domes and two vents.
        part(ring([(-17.2, -20.0), (-21.6, -22.9), (-21.7, -43.4), (-24.3, -43.3), (-23.6, -55.1), (-20.9, -60.4), (-16.1, -63.9), (-9.3, -64.8), (-1.0, -65.0), (4.6, -63.7), (9.5, -60.3),
                   (12.1, -55.0), (12.1, -46.3), (11.3, -31.9), (-1.3, -28.6), (-1.3, -14.1), (-8.3, -14.1), (-8.3, -18.1)]), 0, 5.0),
        part(s.circle(-23.9, -38.9, 2.4, 16), 0, 11.0, 2.4, 'dome'),
        part(s.circle(13.7, -44.5, 2.4, 16), 0, 11.0, 2.4, 'dome'),
        part(b(-10.9, -7.4, -58.6, -49.6), 5.0, 8.0),
        part(b(-2.4, 1.1, -58.5, -49.5), 5.0, 8.0),
    ]
    # The curved glass wall and the stone brim over it, rising outward to the roofs, on each side of the passage.
    n = 5
    for k in range(n):
        r0, r1 = 20.6 + 16.0 * k / n, 20.6 + 16.0 * (k + 1) / n
        top = round(13.5 + 7.3 * k / (n - 1), 1)
        gap = [math.degrees(math.asin(4.0 / r)) for r in (r0, r1)]
        g = (gap[0] + gap[1]) / 2
        p.append(part(s.arc(-4.6, 48.0, r0, r1, 180, 270 - g, 16), 0, top))
        p.append(part(s.arc(-4.6, 48.0, r0, r1, 270 + g, 360, 16), 0, top))
    outline = ring([(-26.3, 47.5), (-26.3, 57.0), (-71.4, 57.5), (-87.2, 54.8), (-87.3, 38.8), (-77.0, 38.8), (-78.4, -22.6), (-21.6, -22.9), (-21.7, -43.4), (-24.3, -43.3), (-23.6, -55.1),
                    (-20.9, -60.4), (-16.1, -63.9), (-9.3, -64.8), (-1.0, -65.0), (4.6, -63.7), (9.5, -60.3), (12.1, -55.0), (12.1, -46.3), (11.3, -31.9), (78.4, -32.7), (78.4, -0.1),
                    (76.0, 0.6), (76.0, 55.2), (77.7, 59.1), (61.1, 62.1), (15.7, 62.8), (15.9, 47.0), (13.7, 44.1), (11.7, 38.0), (6.7, 33.4), (0.5, 31.2), (-8.1, 31.3), (-13.9, 32.5),
                    (-19.3, 35.8), (-22.6, 40.1)])
    # From the river: the two stage towers, the taller on the right, and the round forecourt scooped out between.
    mark = ['.......###.',
            '.......###.',
            '.###...###.',
            '.###...###.',
            '###########',
            '####...####',
            '####.#.####',
            '#.#.###.#.#',
            '####.#.####',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 12, 'g': mark}
