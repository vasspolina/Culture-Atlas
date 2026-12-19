"""National Asian Culture Center (Asia Culture Center, ACC), 38 Munhwajeondang-ro, Gwangju (Kyu Sung Woo Architects,
competition 2005, built 2008 to 2014, opened November 2015), on the site of the former South Jeolla Provincial Office.

The ACC is almost all below ground: the jjan.kr architecture series (2024) puts the buildings about 25 m down, four
storeys below and four above, round a sunken plaza of about 50 by 50 m; the Korean Wikipedia article says 90 per cent
of the main facilities lie underground with parks on their roofs. What stands above the street is therefore little:
the old provincial office and police buildings on the May 18th Democracy Square (restored to their 1980 state and
reopened on 18 May 2026; the ACC Culture Exchange occupied them, and who runs them now was still disputed at the
reopening), the ACC Theater's mesh-clad box with a garden on its roof and the mesh drum beside it, and the ACC
Creation, whose lawn roof (the Sky Garden) slopes up towards Dongmyeong-dong to a solar canopy at its north end.
The roofs of the Archive, the Children's centre and the rest are gardens at street level, with glass cube skylights.
Sources: OpenStreetMap (the site outline, way 248192696, and the outlines of the old buildings, the Theater box, the
drum, the canopy and the small pavilions), Esri World Imagery at zoom 19 for the Creation block, the plaza walls,
the bridge and the glass strips, and three photographs: the panorama from a tower to the south-east (Wikimedia
Commons, "Asian culture complexp.jpg"), the Sky Garden from the south ("문화창조원.PNG") and the Theater court
("예술극장.PNG").

Published: the 25 m depth, the 50 m plaza, the floor counts. Every height above the street is estimated from the
photographs and from shadows in the aerial view: the old buildings at 8 to 15 m (two to four storeys), the Theater box
8 m above the street, the drum 11 m, the Creation lawn rising from 1.5 m at its south end to 10 m, the canopy at
about 15 m, the street-level roofs drawn as 1 m plates so the complex reads round the open plaza, which is left empty.
Heights are taken from the low (west) side, the square; the ground rises to the east.

`along` runs east and `out` south, from the pin (on the old provincial office's main building); positions below are
written as (east, north) in metres. The Creation block is set out in its own frame turned 7 degrees east of north.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # The old provincial office group, as OpenStreetMap outlines it (the main building is where the pin stands).
    old = [
        ([(26.6, 11.7), (20.6, 22.3), (-18.6, 0.2), (-12.7, -10.4)], 13.0),                 # main building (1930)
        ([(24.2, 8.6), (33.3, -7.4), (0.2, -26.1), (-8.8, -10.3)], 14.0),                   # former police HQ
        ([(53.4, -14.1), (28.1, -28.7), (24.1, -32.5), (-10.1, -50.8), (-16.8, -39.3), (15.4, -20.7),
          (22.1, -16.0), (46.8, -2.7)], 12.0),                                               # the long block on the plaza
        ([(-45.0, -14.3), (-56.2, -20.4), (-70.8, -28.3), (-68.3, -32.8), (-69.3, -33.4), (-63.5, -44.2),
          (-52.6, -38.3), (-55.3, -33.3), (-39.4, -24.7)], 15.0),                            # the annex on the square
        ([(56.7, -11.1), (67.6, -5.0), (52.5, 21.1), (41.6, 14.7)], 8.5),
        ([(32.9, 17.2), (47.8, 25.6), (34.4, 49.4), (19.5, 41.0)], 8.5),
    ]
    for pts, top in old:
        p.append(part(ring(pts), 0, top))
    # Sangmugwan, the hall on the square's north side, with its low pitched roof.
    p.append(part(ring([(-5.9, 96.3), (19.5, 111.0), (8.9, 129.3), (-16.5, 114.5)]), 0, 10.0, 2.5, 'gabled'))

    # The ACC Theater: the mesh-clad box with a garden on its roof, standing out of its sunken court.
    p.append(part(ring([(13.0, 168.3), (49.4, 189.2), (78.2, 139.1), (41.9, 118.2)]), 0, 8.0))
    # The mesh drum beside the Creation block.
    drum = [(78.7, 205.3), (75.1, 203.2), (72.4, 200.1), (70.9, 196.2), (70.7, 192.0), (71.9, 188.1), (74.3, 184.6),
            (77.7, 182.2), (81.7, 181.0), (85.9, 181.2), (89.8, 182.7), (93.0, 185.4), (95.1, 189.0), (96.0, 193.1),
            (95.4, 197.2), (93.6, 201.0), (90.6, 203.9), (86.9, 205.7), (82.8, 206.2)]
    p.append(part(ring(drum), 0, 11.0))

    # The ACC Creation: the Sky Garden lawn, one roof sloping up from the south to the north, then a level terrace
    # under the solar canopy. Its own frame: along runs 7 degrees east of north from the block's south-west corner.
    c = h.site(7, *reversed(s.at(100.0, -150.0)))
    p.append([[c.box(0, 104, 0, 58)], 0, 10.0, 8.5, 'skillion', 187, 0])
    p.append(part(c.box(104, 132, 0, 58), 0, 10.0))
    canopy = [(113.9, 260.4), (169.9, 250.4), (173.7, 271.5), (117.6, 281.5)]
    p.append(part(ring(canopy), 14.3, 15.0))
    for e, n in ((118, 263), (167, 254), (121, 278), (170, 269), (143, 259), (146, 274)):
        p.append(part(ring([(e - 0.4, n - 0.4), (e + 0.4, n - 0.4), (e + 0.4, n + 0.4), (e - 0.4, n + 0.4)]), 10.0, 14.3))

    # The roofs at street level, as plates round the open plaza (the plaza itself, from the old buildings to the
    # east wall at 107 m and the south wall, is left empty).
    plates = [
        [(107, -50), (107, 50), (125, 135), (160, 140), (161, -50)],                          # Archive garden, east
        [(15, -87), (107, -50), (161, -50), (161, -119), (153, -129.7), (20, -198), (4, -178), (-13, -103)],  # south garden
        [(-88, -95), (-42, -80), (5, -188), (-26, -217.5), (-46.3, -214), (-53.5, -194.3), (-52.1, -186),
         (-80.8, -108.3)],                                                                    # Children's roof park
    ]
    for pts in plates:
        p.append(part(ring(pts), 0, 1.0))
    # The Plaza Bridge, from the square side over the Theater court to the crossing on Jebong-ro.
    p.append(part(ring([(28, 89), (32, 81), (164, 144), (160, 152)]), 0, 1.4))
    # Glass strips: the sawtooth roof along the south road and the long roof light along Jebong-ro.
    p.append(part(ring([(22, -193), (135, -134), (138.2, -140.2), (25.2, -199.2)]), 0, 3.0))
    p.append(part(ring([(152, -100), (159, -100), (159, -12), (152, -12)]), 0, 2.5))
    # Pavilions on the roofs: the square one in the south garden, the glass one on the east side, the drum by the
    # Children's park.
    p.append(part(ring([(21, -104), (47, -116), (35, -142), (9, -130)]), 0, 5.0))
    p.append(part(ring([(130.5, 32.1), (130.5, 18.8), (156.2, 18.8), (156.2, 34.3), (130.5, 34.3)]), 0, 4.0))
    tower = [(-54.0, -82.6), (-58.8, -80.8), (-61.4, -76.4), (-60.9, -71.8), (-57.8, -68.3), (-53.2, -67.3),
             (-48.9, -69.1), (-46.6, -72.4), (-46.4, -76.7), (-49.1, -81.0)]
    p.append(part(ring(tower), 0, 6.0))

    # The ground the complex covers: the ACC's site as OpenStreetMap outlines it (way 248192696).
    site = [(-64.5, 138.8), (-100.2, 106.5), (-74.9, 90.7), (-55.3, 79.2), (-43.1, 74.9), (-33.0, 74.0), (-24.0, 74.7),
            (-7.8, 76.8), (13.9, 80.4), (39.5, 87.5), (46.9, 90.2), (53.2, 92.5), (55.0, 89.2), (59.9, 79.9),
            (62.7, 74.5), (49.7, 67.2), (-78.1, -6.1), (-75.5, -10.2), (-100.3, -23.6), (-111.9, -29.6),
            (-112.0, -37.2), (-111.2, -41.3), (-107.5, -51.6), (-103.7, -56.4), (-99.8, -60.8), (-97.8, -62.7),
            (-88.7, -86.4), (-87.9, -93.0), (-88.7, -96.8), (-86.5, -104.0), (-80.8, -108.3), (-52.1, -186.0),
            (-53.5, -194.3), (-46.3, -214.1), (-38.4, -220.3), (-33.6, -220.2), (-26.0, -217.5), (10.8, -200.2),
            (19.9, -199.2), (153.0, -129.7), (159.7, -122.9), (161.0, -119.0), (161.3, -102.2), (161.4, 132.5),
            (162.8, 154.6), (180.2, 259.4), (180.9, 268.6), (178.4, 275.4), (174.1, 281.0), (171.6, 283.3),
            (141.5, 307.3), (133.8, 308.8), (126.8, 305.5), (67.7, 260.7), (66.1, 256.3), (10.5, 205.1),
            (4.9, 203.5), (-9.2, 191.3), (-19.1, 177.4), (-23.7, 172.8)]
    o = ring(site)

    # Its mark: the Sky Garden's lawn sloping up to the solar canopy.
    mark = ['......#####',
            '.......#..#',
            '.....######',
            '...########',
            '.##########',
            '###########']
    # From the May 18th Democracy Square, looking south-east at the old provincial office with the complex behind.
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
