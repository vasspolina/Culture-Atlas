"""Tower of David Museum: the Citadel by Jaffa Gate, Jerusalem (Herodian base of the northeast tower, 1st c. BC; walls and
towers Mamluk, 1310, and Ottoman, 1537-1541; minaret 1635-1655; museum since 1989).

From OpenStreetMap (relation 136164, "Tower of David": the walls as the outer way, the courtyard as its hole), C. R. Ashbee's
"Key Plan of the Citadel" (1920-1922, Wikimedia Commons), which names the towers round the court, and photographs on
Commons: "Old City Walls and Tower of David in Jerusalem (2019) 02.jpg" (the minaret's tower from the ramparts walk),
"Old Jerusalem Citadel" views from the courtyard, "The Jaffa Gate and Surroundings P1100900" and "Jaffa Gate, Jerusalem, 08"
(the minaret over the walls), "Facade of Migdal David.jpg" (the east gate and its bridge over the moat).
Published: the northeast tower about 22 by 18 m, standing about 20 m (Israel MFA); the outline and the courtyard (OSM).
Estimated from the photographs: the tower at 24 m, the walls and the halls behind them at 10 to 12 m, the corner towers at
14 to 17 m, the minaret's shaft (about 4.4 m across) from the southwest tower's roof at 17 m to 28.5 m and its top drum and
cap to 32.5 m. The archaeological courtyard inside the walls is open ground and has no part.
`along` runs north along the west wall (bearing 8); `out` runs east, away from the city wall; the pin is the origin, on the
east wall beside the entrance.
"""

OUTER = [[35.228378, 31.7759895], [35.228261, 31.7759898], [35.2282526, 31.7758715], [35.2282435, 31.7758139],
         [35.2282196, 31.7758143], [35.22821, 31.7757878], [35.2281568, 31.7757626], [35.2281446, 31.7757123],
         [35.2281223, 31.7757142], [35.2281016, 31.775684], [35.2279345, 31.7757142], [35.2279211, 31.7756624],
         [35.227917, 31.7756398], [35.2278789, 31.7755774], [35.227857, 31.7755401], [35.2277901, 31.7755952],
         [35.2276181, 31.7756242], [35.2276424, 31.7758826], [35.2277526, 31.7758753], [35.2278247, 31.7762886],
         [35.2276585, 31.7763937], [35.2277472, 31.7765077], [35.2278655, 31.7764525], [35.228066, 31.7765277],
         [35.2282599, 31.7766004], [35.2283302, 31.7764555], [35.2283726, 31.776472], [35.2283827, 31.7764494],
         [35.2284831, 31.7764945], [35.228538, 31.7763964], [35.2285443, 31.7763358], [35.2284061, 31.7762916],
         [35.2284017, 31.7762902], [35.2283937, 31.7760884], [35.228378, 31.7759895]]
COURT = [[35.2280776, 31.7764271], [35.2281704, 31.7764347], [35.2282158, 31.7763412], [35.2282563, 31.7762799],
         [35.2282616, 31.7762737], [35.228269, 31.7762489], [35.2282629, 31.7762231], [35.2282566, 31.7761866],
         [35.2281804, 31.775887], [35.2280758, 31.7757287], [35.2278822, 31.7757722], [35.2277775, 31.7758032],
         [35.2277882, 31.7758797], [35.2278181, 31.7758743], [35.2278314, 31.7759375], [35.2277937, 31.7759496],
         [35.2278633, 31.7762505], [35.2279059, 31.7762903], [35.2280776, 31.7764271]]


def draw(h):
    s = h.site(8)
    part = h.part
    p = []
    # The ranges round the court, between the outer walls and the courtyard's edge (corners from the OSM rings).
    east = [(29.5, 5.5), (28.9, 5.7), (6.6, 8.0), (-4.5, 8.1), (-6.0, -2.9), (-19.2, -1.8), (-18.4, -8.8), (15.6, -6.3),
            (22.6, -6.1), (25.9, -7.8)]
    north = [(25.9, -7.8), (32.1, -12.6), (41.8, -18.3), (39.7, -26.8), (22.4, -40.8), (17.5, -44.2), (21.1, -48.4),
             (39.7, -47.1), (50.7, -29.5), (61.2, -12.4), (46.2, -3.6), (46.2, -3.0)]
    west = [(21.1, -48.4), (17.5, -44.2), (-16.6, -46.0), (-17.5, -42.3), (-24.6, -42.6), (-24.4, -45.5), (-25.4, -48.7)]
    south = [(-24.4, -45.5), (-25.4, -48.7), (-26.0, -59.2), (-54.8, -57.5), (-55.7, -40.9), (-60.9, -33.8), (-56.5, -32.3),
             (-49.2, -29.7), (-46.6, -29.7), (-40.7, -29.2), (-41.9, -13.1), (-38.3, -11.6), (-37.3, -16.2), (-35.0, -35.0),
             (-33.0, -45.3)]
    southeast = [(-18.4, -8.8), (-19.2, -1.8), (-25.7, -1.8), (-25.9, -4.0), (-29.0, -4.5), (-32.5, -9.1), (-38.2, -9.5),
                 (-38.3, -11.6), (-37.3, -16.2)]
    p.append(part(s.ring(east), 0, 10.5))
    p.append(part(s.ring(north), 0, 11.5))
    p.append(part(s.ring(west), 0, 12.0))
    p.append(part(s.ring(south), 0, 10.0))
    p.append(part(s.ring(southeast), 0, 11.0))
    # The Tower of David itself, the northeast tower on its Herodian base, over the Jaffa Gate square.
    p.append(part(s.ring([(29.5, 5.5), (36.0, 18.3), (52.5, 10.1), (46.2, -3.0)]), 0, 24.0))
    # The northwest tower (Ashbee's "Hippicus"), standing out over the glacis toward the city wall.
    p.append(part(s.ring([(21.1, -48.4), (30.5, -65.6), (44.3, -59.1), (39.7, -47.1)]), 0, 15.0))
    # The east gate tower over the moat bridge, the second tower at the step in the east wall, the southeast tower.
    p.append(part(s.box(13, 21, 1, 8), 0, 14.0))
    p.append(part(s.box(-6, 3, -2.5, 8), 0, 14.5))
    p.append(part(s.box(-41, -31, -13, -5), 0, 14.5))
    # The mosque's hall in the southwest corner, a little above the south range.
    p.append(part(s.box(-54, -27, -57, -46), 0, 11.0))
    # The southwest tower and its minaret: the shaft, the railed gallery, the small top drum with its pointed dome.
    p.append(part(s.ring([(-49.2, -29.7), (-56.5, -32.3), (-60.9, -33.8), (-55.7, -40.9), (-48.0, -41.0)]), 0, 17.0))
    ma, mo = -54.0, -36.0
    p.append(part(s.circle(ma, mo, 2.2, 24), 17.0, 28.5))
    p.append(part(s.circle(ma, mo, 2.6, 24), 28.5, 29.0))
    p.append(part(s.circle(ma, mo, 1.25, 24), 29.0, 32.5, 1.6, 'dome'))
    # The ground the citadel covers: its walls, with the open courtyard as a hole.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '#.#.###.#.#',
            '###########',
            '####...####',
            '###########',
            '###########']
    # Seen from the west, over the city wall and glacis, as most photographs show it: the minaret to the right, the
    # Tower of David behind on the left.
    return {'o': [OUTER, COURT], 'p': p, 'v': 75, 'g': mark}
