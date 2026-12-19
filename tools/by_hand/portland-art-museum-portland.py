"""Portland Art Museum, SW Park Avenue between Jefferson and Main Streets, Portland, Oregon: the Belluschi Building
(Pietro Belluschi: Ayer Wing 1932, Hirsch Wing 1939, Hoffman Wing 1968-70), the Mark Building (the former Masonic
Temple, Sutton, Whitney, Aandahl & Fritsch, 1924-26; the museum's since 1992) and, between them on the vacated stretch
of SW Madison Street, the Mark Rothko Pavilion (Vinci Hamp Architects with Hennebery Eddy Architects, opened
20 November 2025), which joins the two at every floor.

Sources: OpenStreetMap ways 31742332 "South Wing" (old name Belluschi Building), 31742333 "North Wing" (Masonic Temple;
Mark Building) and 1361354028 "Mark Rothko Pavilion"; their outlines fit one another and the street grid, and are
used as they are, except that the Belluschi outline gains the new art-delivery volume in its south-east corner, which
OpenStreetMap does not have yet. Hennebery Eddy's level 1 and level 4 plans and sections A (lengthwise, through the
middle of the block) and B (across the pavilion, with the Mark Building's south elevation behind), published by Dezeen
on 3 August 2026 with a scale bar; every height here is measured off those drawings. Photographs seen: Jeremy
Bittermann's for Metropolis and Dezeen (the pavilion from the Park Blocks, from 10th Avenue with the gold ring, the
breezeway, the Belluschi east front from the north-east, the white delivery volume from Jefferson Street) and
Wikimedia Commons "Portland Art Museum Mark Building - Oregon" and "Portland Art Museum, Portland, Oregon".

Published: the pavilion's floor area (about 22,000 sq ft), its 28 ft glass panels, the open passage along the Mark
Building's south face under the cantilevered upper floors, the terraces. Measured off the drawings (to about 1 m):
pavilion ground floor 4.4 m high under a 13.3 m upper box, top gallery 18.1 m, east terrace box 6 m; Belluschi
galleries about 11 m to the parapet, the north block 14.5 m, its white gabled roof volumes to about 19.5 m, the tall
roof behind the entrance hall 16 m, the hall's pitched skylight 16.5 m; Mark Building rusticated base 9.3 m, main walls
14.6 m, setback storey 18.3 m, the attic over the Park Avenue colonnade and the west range 24.3 m, the raised block over
the ballroom 26.5 m. Estimated: the white roof volumes' extent across the block, the glass penthouse on the Mark
Building's south range (seen in photographs, height from them), the skylight monitors, and the plan of the upper parts.

Frame: h.site(21) at the pin, which stands in the pavilion: `along` runs north-north-east up SW Park Avenue, `out`
runs east-south-east toward the Park Blocks, in metres. Park Avenue's kerb is at out 33, 10th Avenue's at out -36.
The famous side is the Park Avenue front, so the camera looks west-north-west.
"""

BELLUSCHI = [[-122.683808, 45.516568], [-122.683859, 45.516475], [-122.683846, 45.516471], [-122.683853, 45.516458],
             [-122.683867, 45.516461], [-122.683901, 45.516399], [-122.683885, 45.516394], [-122.683893, 45.51638],
             [-122.683909, 45.516384], [-122.683974, 45.516264], [-122.683952, 45.516258], [-122.683963, 45.516238],
             [-122.683985, 45.516244], [-122.684058, 45.516111], [-122.683537, 45.515971], [-122.683569, 45.515912],
             [-122.683443, 45.515878], [-122.683337, 45.516072], [-122.683308, 45.516064], [-122.683239, 45.516191],
             [-122.68327, 45.516199], [-122.683162, 45.516396], [-122.683287, 45.51643], [-122.683333, 45.516346],
             [-122.683426, 45.516371], [-122.68338, 45.516454], [-122.683643, 45.516524], [-122.683808, 45.516568]]
PAVILION = [[-122.68338, 45.516454], [-122.683643, 45.516524], [-122.683553, 45.516688], [-122.683543, 45.516706],
            [-122.683385, 45.516664], [-122.683391, 45.516653], [-122.683341, 45.51664], [-122.683302, 45.516629],
            [-122.683296, 45.51664], [-122.683188, 45.516611], [-122.683198, 45.516593], [-122.683208, 45.516575],
            [-122.683153, 45.51656], [-122.683213, 45.516451], [-122.683267, 45.516465], [-122.683287, 45.51643],
            [-122.683333, 45.516346], [-122.683426, 45.516371], [-122.68338, 45.516454]]
MARK = [[-122.683302, 45.516629], [-122.683296, 45.51664], [-122.683188, 45.516611], [-122.683089, 45.516584],
        [-122.683038, 45.516678], [-122.682986, 45.516664], [-122.682845, 45.516923], [-122.682878, 45.516932],
        [-122.682821, 45.517036], [-122.683396, 45.517191], [-122.683454, 45.517085], [-122.683521, 45.517103],
        [-122.683588, 45.516979], [-122.683656, 45.516855], [-122.683598, 45.516839], [-122.683654, 45.516736],
        [-122.683543, 45.516706], [-122.683385, 45.516664], [-122.683391, 45.516653], [-122.683341, 45.51664],
        [-122.683302, 45.516629]]


def draw(h):
    s = h.site(21)
    P = h.part

    # The Belluschi outline with the delivery volume (along -70.5..-63.5, out 6.3..13.9) filled in: its two corners
    # at out 13.9 move to out 6.3.
    bel = [list(p) for p in BELLUSCHI]
    for i in (14, 15):
        a, _ = s.of(bel[i])
        bel[i] = s.at(a, 6.3)

    parts = [
        # Belluschi Building
        P(bel, 0, 11.0),                                         # galleries round the old courts, to the parapet
        P(s.box(-70.5, -8.8, 13.9, 24.2), 0, 11.5),              # Park Avenue range (Ayer and Hirsch wings)
        P(s.box(-47.4, -32.3, 13.9, 26.8), 0, 12.5),             # entrance block, three tall doorways
        P(s.box(-69.0, -10.5, 16.0, 22.0), 11.5, 13.0),          # skylight monitors over the Park Avenue galleries
        P(s.box(-70.5, -63.5, 6.3, 13.9), 0, 12.0),              # white delivery volume, 2025
        P(s.box(-47.4, -32.3, -8.0, 8.0), 11.0, 16.5, 5.0, 'gabled'),   # pitched skylight over the entrance hall
        P(s.box(-47.4, -28.6, -29.7, -8.3), 0, 16.0),            # tall roof on the 10th Avenue side
        P(s.box(-28.6, -8.8, -29.7, 6.0), 0, 14.5),              # north block, four storeys on 10th Avenue
        P(s.box(-28.6, -18.8, 6.0, 13.9), 0, 14.5),
        P(s.box(-28.6, -18.7, -28.0, -3.0), 14.5, 19.5, 5.0, 'gabled'),  # white gabled roof volumes, 2025
        P(s.box(-18.7, -8.8, -28.0, -3.0), 14.5, 19.5, 5.0, 'gabled'),

        # Mark Rothko Pavilion: glass, the breezeway along the Mark Building (along 8.3..12.8) open at the ground
        P(s.box(-9.0, 8.3, -11.0, 13.8), 0, 4.4),                # ground floor, the community commons
        P(s.box(-18.8, -8.8, 6.0, 13.8), 0, 11.5),               # stair and lift core in the Belluschi's corner
        P(s.box(-6.0, 8.4, 13.8, 18.3), 0, 6.0),                 # east entrance box, terrace on its roof
        P(s.box(-9.0, 12.8, -15.9, 13.8), 4.4, 13.3),            # upper box, cantilevered over both plazas
        P(s.box(-7.5, 11.5, -5.0, 6.5), 13.3, 18.1),             # top gallery, the Rothko room

        # Mark Building (former Masonic Temple)
        P(MARK, 0, 14.6),                                        # rusticated base and main walls
        P(s.box(14.3, 65.7, -23.7, 20.5), 14.6, 18.3),           # setback storey
        P(s.box(26.5, 53.1, -28.6, 24.8), 14.6, 18.3),
        P(s.box(14.5, 23.0, -22.0, 19.0), 18.3, 21.8),           # glass penthouse on the south range
        P(s.box(24.0, 54.8, 16.0, 26.3), 14.6, 19.5),            # Park Avenue colonnade to its entablature
        P(s.box(24.0, 54.8, 13.0, 24.0), 19.5, 24.3),            # attic over the colonnade
        P(s.box(25.0, 54.6, -28.6, -18.0), 18.3, 24.3),          # west range attic
        P(s.box(30.7, 46.1, -21.0, 8.0), 18.3, 26.5),            # raised block over the ballroom
    ]

    return {
        'o': [bel, PAVILION, MARK],
        'p': parts,
        'v': 291,
        'g': ["........##.",
              ".......####",
              ".......####",
              ".......#.#.",
              "....###.#.#",
              "....###.#.#",
              "#####.#.#.#",
              "#...#.#####",
              "#.#.#.#####",
              "#.#.#.##.##",
              "#.#.#.##.##"],
    }
