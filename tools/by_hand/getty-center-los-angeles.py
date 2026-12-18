"""Getty Center, 1200 Getty Center Drive, Los Angeles (Richard Meier & Partners, 1984 to 1997; Central Garden by
Robert Irwin, 1997).

A hilltop campus of separate low buildings, not one block. OpenStreetMap's relation, which is what the mapped file
holds, runs them together as one flat slab 8 m high with two parts of the South Pavilion. The buildings themselves
are mapped one by one in OpenStreetMap, and their footprints are taken from there (read 18 Dec 2026, simplified to
0.7 m): the museum's entrance hall and its five pavilions (North, East, South, West, Exhibitions) round the courtyard,
the Research Institute's open ring to the south-west, the restaurant building and the tram's canopy on the arrival
plaza, and to the north the auditorium with the two office buildings (the Conservation Institute and the Foundation).
The massing was read from an aerial photograph taken from the south (Wikimedia Commons, "Aerial Getty Museum.jpg").

Published: the pavilions are two-storey towers on a common base (the building's Wikipedia article); the Central
Garden is 134,000 square feet. Every height here is an estimate from the photograph, counting storeys at about 4.5 m
and the two tall gallery floors of a pavilion at about 8 m each: pavilions 15 to 17 m with their rooflight boxes to
19 m, the entrance rotunda 19 m, the Research Institute 13 m stepping down to 9 m, the northern buildings 9 to 14 m.
The rotunda's circle (11.5 m radius) and the garden's bowl are fitted to the mapped curves. The garden is not a
building: it is drawn as a hedge-high ring and its round pool so that the campus reads from above.

The points are in metres east and north of the pin, which stands in the museum courtyard: the frame's bearing is 0, so
`along` runs north and `out` runs east, and the helper `en` takes (east, north).
"""

ENTRANCE = [(-57.3, 100.6), (-55.3, 88.6), (-58.3, 81.5), (-61.5, 78.5), (-64.9, 77.4), (-81.9, 73.9), (-84.2, 71.6),
            (-84.5, 66.7), (-88.3, 62.9), (-87.1, 59.0), (-66.8, 30.0), (-61.5, 29.9), (-56.5, 35.5), (-57.7,
            37.3), (-51.0, 41.8), (-53.5, 45.3), (-52.3, 46.1), (-47.3, 42.7), (-43.0, 42.0), (-36.8, 43.7),
            (-33.9, 46.2), (-31.5, 52.4), (-31.7, 56.3), (-34.2, 60.8), (-23.6, 68.3), (-21.7, 65.7), (-14.6,
            70.8), (-18.6, 76.3), (-14.1, 79.4), (-13.9, 82.8), (-16.7, 83.0), (-16.5, 86.5), (-19.8, 86.8),
            (-19.6, 90.0), (-22.3, 90.2), (-22.0, 94.2), (-25.1, 94.4), (-24.9, 98.1), (-27.8, 98.3), (-30.2,
            101.8), (-27.3, 103.8), (-35.3, 115.6)]
NORTH = [(11.3, 64.3), (27.3, 41.1), (4.0, 25.1), (-12.0, 48.2), (-10.7, 49.1), (-13.1, 53.6), (-8.1, 61.2), (-6.5,
         61.5), (-3.8, 59.8), (-2.1, 61.0), (0.6, 57.0)]
EAST = [(44.0, 28.4), (63.9, -0.0), (34.8, -20.4), (29.2, -12.1), (49.7, 2.4), (41.5, 14.5), (32.6, 8.3), (26.9, 16.3)]
SOUTH = [(55.5, -33.0), (32.2, -49.1), (48.5, -72.7), (71.9, -56.5), (64.7, -46.3), (68.3, -43.8), (70.5, -47.0), (88.1,
         -34.6), (90.2, -30.3), (86.3, -8.9), (83.4, -4.8), (69.2, 3.8), (53.5, -7.3), (58.5, -14.4), (54.7,
         -17.5), (54.7, -19.2), (55.9, -25.1), (59.3, -30.4)]
SOUTH_CUBE = [(55.5, -33.0), (61.1, -41.0), (65.2, -38.1), (66.8, -40.4), (74.4, -35.1), (78.7, -41.2), (70.5, -47.0),
              (68.3, -43.8), (64.7, -46.3), (71.9, -56.5), (48.5, -72.7), (32.2, -49.1)]
SOUTH_TERRACE = [(53.5, -7.3), (58.5, -14.4), (54.7, -17.5), (54.7, -19.2), (55.9, -25.1), (59.3, -30.4), (55.5, -33.0), (61.1,
                 -41.0), (65.2, -38.1), (66.8, -40.4), (74.4, -35.1), (78.7, -41.2), (89.8, -32.5), (90.2,
                 -27.7), (87.5, -12.4), (85.0, -6.8), (81.1, -3.1), (69.2, 3.8)]
SOUTH_STAIR = [(62.5, -68.4), (53.2, -74.9), (52.5, -77.2), (45.9, -83.7), (38.8, -83.9), (32.8, -75.3), (34.3, -74.2), (32.8,
               -72.1), (43.2, -65.0), (45.4, -68.1), (38.6, -72.8), (41.0, -76.3), (47.8, -71.6), (48.5, -72.7),
               (60.0, -64.8)]
WEST = [(20.3, -45.4), (37.0, -69.2), (24.0, -78.4), (18.7, -70.9), (14.9, -73.6), (9.5, -65.9), (2.7, -70.7), (-3.4,
        -62.1), (-10.7, -63.6), (-15.5, -40.6), (-6.4, -38.7), (-6.1, -40.3), (8.9, -37.2), (14.0, -39.0),
        (19.1, -46.2)]
EXHIBITIONS = [(-60.1, 26.2), (-46.7, 35.5), (-16.2, -8.9), (-22.9, -18.8), (-26.4, -19.7), (-32.3, -18.5), (-32.5, -17.3),
               (-51.5, -21.3), (-55.8, -0.9), (-53.2, -0.3), (-54.3, 7.3), (-52.3, 9.3), (-61.6, 22.9), (-59.0,
               24.6)]
FAMILY = [(25.5, 10.2), (28.5, -3.8), (14.9, -6.7), (11.9, 7.2)]
BAR_A = [(-27.3, 103.8), (3.7, 59.1), (0.6, 57.0), (-14.6, 79.1), (-13.9, 82.8), (-16.7, 83.0), (-16.5, 86.5), (-19.8,
         86.8), (-19.6, 90.0), (-22.3, 90.2), (-22.0, 94.2), (-25.1, 94.4), (-24.9, 98.1), (-27.8, 98.3),
         (-30.2, 101.8)]
BAR_B = [(-32.5, 111.5), (-28.2, 114.7), (-1.3, 75.4), (-5.4, 72.3)]
RESEARCH = [(-128.1, -40.2), (-136.3, -41.7), (-136.4, -43.9), (-143.0, -43.6), (-149.3, -41.9), (-160.7, -33.9), (-162.0,
            -35.0), (-168.0, -27.0), (-171.8, -12.9), (-167.6, -12.5), (-166.9, -3.7), (-165.1, 1.7), (-158.7,
            11.1), (-156.8, 9.4), (-154.3, 11.7), (-155.3, 13.4), (-150.2, 16.8), (-149.5, 15.8), (-147.5,
            16.6), (-147.0, 15.3), (-142.1, 16.7), (-141.8, 14.4), (-132.9, 14.5), (-132.7, 17.0), (-129.4,
            16.2), (-126.7, 24.5), (-119.9, 29.1), (-117.5, 25.5), (-115.8, 26.7), (-112.4, 22.2), (-111.2,
            23.2), (-106.7, 16.5), (-114.1, 9.4), (-109.7, 3.0), (-107.5, -2.7), (-118.6, -5.9), (-119.1, -4.0),
            (-120.6, -4.9), (-121.9, -2.1), (-127.7, -5.7), (-132.5, -1.7), (-138.1, -0.5), (-144.4, -3.9),
            (-147.0, -9.0), (-146.1, -15.8), (-141.7, -20.6), (-134.0, -21.4), (-132.8, -25.0), (-128.4, -23.4),
            (-124.5, -31.1), (-129.9, -33.8)]
RESEARCH_SOUTH = [(-158.0, -72.4), (-125.1, -65.1), (-124.8, -66.8), (-123.2, -66.5), (-120.4, -74.7), (-123.0, -77.5), (-127.7,
                  -77.8), (-128.1, -76.5), (-150.8, -81.3), (-151.5, -78.9), (-156.3, -80.0)]
RESEARCH_WEST = [(-191.1, -22.0), (-189.1, -31.5), (-180.4, -29.7), (-181.6, -23.8), (-174.5, -22.0), (-175.3, -19.3)]
RESTAURANT = [(-146.1, 102.8), (-136.0, 109.7), (-129.6, 100.3), (-125.2, 103.3), (-117.9, 92.5), (-121.2, 90.3), (-117.8,
              85.2), (-131.4, 76.0), (-128.7, 71.9), (-130.9, 70.5), (-136.4, 78.5), (-140.4, 75.7), (-144.1,
              75.0), (-159.5, 87.6), (-161.3, 97.5), (-159.4, 100.9), (-148.2, 108.4), (-146.7, 106.1), (-147.8,
              105.3)]
TRAM = [(-151.2, 110.2), (-139.8, 117.8), (-146.5, 127.8), (-157.9, 120.1)]
AUDITORIUM = [(-82.3, 225.3), (-87.5, 249.8), (-97.6, 247.6), (-97.3, 246.1), (-111.3, 243.1), (-109.9, 236.7), (-115.9,
              235.5), (-113.1, 222.2), (-116.9, 221.4), (-118.0, 215.5), (-117.7, 209.2), (-114.6, 199.0),
              (-108.2, 189.3), (-85.1, 194.3), (-87.7, 206.0), (-83.2, 206.9), (-86.9, 224.3)]
AUD_STAGE = [(-97.4, 250.4), (-85.3, 253.1), (-77.6, 215.8), (-82.4, 213.9), (-83.4, 210.7), (-81.8, 207.2), (-83.2, 206.9),
             (-86.9, 224.3), (-82.3, 225.3), (-87.5, 249.8), (-96.8, 247.8)]
AUD_WEST = [(-120.6, 199.2), (-123.1, 209.2), (-122.0, 224.6), (-118.9, 225.1), (-115.8, 242.1), (-111.3, 243.1), (-109.9,
            236.7), (-115.9, 235.5), (-113.1, 222.2), (-116.9, 221.4), (-118.0, 215.5), (-117.7, 209.2),
            (-115.2, 200.3)]
AUD_NW = [(-122.0, 224.6), (-118.2, 245.8), (-97.4, 250.4), (-97.3, 246.1), (-115.8, 242.1), (-118.9, 225.1)]
NORTH_BUILDING = [(-65.6, 196.1), (-27.3, 204.5), (-29.6, 214.2), (-31.3, 213.9), (-32.3, 218.5), (-40.6, 216.6), (-45.2, 221.4),
                  (-48.2, 221.6), (-48.3, 223.5), (-56.2, 224.2), (-72.1, 223.2), (-73.1, 227.5), (-79.8,
                  225.9), (-77.6, 215.8), (-82.4, 213.9), (-83.4, 210.7), (-79.2, 201.3), (-75.1, 202.1),
                  (-74.3, 199.2), (-66.7, 200.9)]
EAST_BUILDING = [(-52.4, 159.3), (-47.9, 138.5), (-15.9, 145.3), (-22.7, 180.5), (-20.0, 185.7), (-21.2, 189.7), (-23.3, 191.8),
                 (-27.9, 192.7), (-46.1, 188.8), (-45.3, 185.4), (-52.1, 184.1), (-50.9, 179.0), (-48.7, 178.1),
                 (-43.6, 178.0), (-38.6, 180.4), (-36.0, 169.1), (-37.3, 168.9), (-38.3, 172.4), (-41.2, 172.0),
                 (-42.1, 170.1), (-46.0, 171.4), (-47.8, 169.1), (-47.1, 166.6), (-49.3, 166.2), (-48.4, 162.4),
                 (-46.9, 162.8), (-46.3, 160.5)]
LINK = [(-52.1, 184.1), (-69.4, 180.5), (-68.9, 178.1), (-51.6, 181.8)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def en(pts):
        return s.ring([(n, e) for e, n in pts])

    def shrunk(pts, f, de=0, dn=0):
        """The same shape drawn smaller about its middle: a set-back upper storey or a rooflight box."""
        ce, cn = sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
        return en([(ce + de + (e - ce) * f, cn + dn + (n - cn) * f) for e, n in pts])

    def disc(e, n, radius, k=36):
        return s.circle(n, e, radius, k)

    # The museum. The entrance hall: a low body towards the arrival plaza, and the glazed rotunda on the courtyard.
    p.append(part(en(ENTRANCE), 0, 9.0))
    p.append(part(shrunk(ENTRANCE, 0.55, 6, 14), 9.0, 13.0))
    p.append(part(disc(-42.5, 51.5, 11.5), 0, 17.5))
    p.append(part(disc(-42.5, 51.5, 8.5), 17.5, 19.0))
    # The two bars that run from the entrance hall along the north-east edge to the North Pavilion.
    p.append(part(en(BAR_A), 0, 12.0))
    p.append(part(en(BAR_B), 0, 9.0))
    # The five pavilions: stone cubes two tall storeys high, each with a rooflight box set back on top.
    for ring, top, box in ((NORTH, 15.0, 0.62), (EAST, 16.0, 0.62), (WEST, 16.0, 0.6), (EXHIBITIONS, 15.0, 0.55)):
        p.append(part(en(ring), 0, top))
        p.append(part(shrunk(ring, box), top, top + 2.5))
    # The South Pavilion: the cube (mapped as a part), the curved terraces that step down to the east, and the
    # stair at its south corner above the cactus promontory.
    p.append(part(en(SOUTH), 0, 6.0))
    p.append(part(en(SOUTH_CUBE), 0, 17.0))
    p.append(part(shrunk(SOUTH_CUBE, 0.6), 17.0, 19.5))
    p.append(part(en(SOUTH_TERRACE), 0, 10.0))
    p.append(part(en(SOUTH_STAIR), 0, 8.0))
    p.append(part(en(FAMILY), 0, 4.5))

    # The Research Institute: a ring open to the east round a small court, three storeys, its inner band a storey
    # higher, with the low wing below it on the south slope.
    p.append(part(en(RESEARCH), 0, 9.0))
    p.append(part(s.arc(-10.5, -137.5, 12.0, 26.0, 20, 320), 9.0, 13.0))
    p.append(part(en(RESEARCH_SOUTH), 0, 7.0))
    p.append(part(en(RESEARCH_WEST), 0, 4.5))
    # The arrival plaza: the restaurant building and the tram's canopy.
    p.append(part(en(RESTAURANT), 0, 9.0))
    p.append(part(shrunk(RESTAURANT, 0.6, 3, -2), 9.0, 12.0))
    p.append(part(en(TRAM), 4.0, 5.0))

    # The north end: the auditorium (the tall hall with its stage block), the North Building and the East Building.
    p.append(part(en(AUDITORIUM), 0, 12.0))
    p.append(part(en(AUD_STAGE), 0, 14.0))
    p.append(part(en(AUD_WEST), 0, 8.0))
    p.append(part(en(AUD_NW), 0, 9.0))
    p.append(part(en(NORTH_BUILDING), 0, 10.0))
    p.append(part(shrunk(NORTH_BUILDING, 0.7), 10.0, 13.0))
    p.append(part(en(EAST_BUILDING), 0, 10.0))
    p.append(part(shrunk(EAST_BUILDING, 0.7), 10.0, 13.0))
    p.append(part(en(LINK), 4.0, 8.0))

    # Irwin's Central Garden, below the museum: the round bowl's hedge and the pool with its azalea maze.
    p.append(part(s.arc(-78.0, -70.5, 34.0, 40.0, 0, 360, 48), 0, 1.5))
    p.append(part(disc(-70.5, -78.0, 14.0), 0, 0.8))
    p.append(part(disc(-70.5, -78.0, 7.0), 0.8, 1.6))

    # Its mark: the Research Institute's drum and the stepped cubes of the pavilions, the round garden below.
    mark = ['.......##..',
            '.###..####.',
            '#####.#####',
            '#.#.#.#####',
            '#####.#####',
            '...........',
            '...#####...',
            '..#.....#..',
            '..#..#..#..',
            '..#.....#..',
            '...#####...']
    # Seen from the south across the garden, as in the aerial photograph: the camera looks north.
    return {'o': h.mapped['o'], 'p': p, 'v': 0, 'g': mark}
