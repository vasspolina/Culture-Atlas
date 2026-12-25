"""Nxt Museum, Asterweg 22, Amsterdam-Noord: a museum for new media art, opened in 2020 in a former TV and recording studio.

An industrial building from about 1990 (BAG pand 0363100012134051, start date 1990) on the east side of the Asterweg,
next to Eye's Collection Centre: a two-storey front block in black brick and black panels, with a glazed bay standing
out towards the street, and behind it a taller hall in light grey panels. No architect is named in the sources.
OpenStreetMap puts the museum's node inside this building, and its outline is the BAG outline used here.

Measured: plan and heights come from 3DBAG (LoD 2.2 roof, from the AHN point cloud; ground at NAP -0.71 m): the hall,
about 31 by 44 m, flat at 11.0 m; the front block and its bay flat at 8.6 m.

Photograph: the museum's own picture of the outside (nxtmuseum.com/planyourvisit, NxtMuseum_Exterior.jpg), taken from
the pavement at the south-west corner. It shows the brick south end wall with a glazed double door and a pair of
windows on each floor; the street front south of the bay, with a row of windows on each floor between black panels
under a deep fascia; the bay, with a deep fascia, a wide corner post, glass in close upright fins to the street and in
large panes to the south, and two hanging signs on the corner; and the first stretch of the hall's south side, with a
downpipe and a roller door. Its camera was solved from the 3DBAG corners, and the positions and heights of all these
were read off with it, to about 0.3 m; the hall and the bay, not all used in the solving, came out at 10.7 to 11.0 m and
8.5 m, which bears out 3DBAG. The picture is from the time of the cafe Estaminet, before Cafe Restaurant Metro.

Aerial: the PDOK orthophoto (current, high resolution) gives the skylight domes, fans and vents on the two roofs.

Estimated: the depth of every relief (windows and doors on the brick and on the hall stand a few centimetres proud, so
that they show; in truth they lie slightly back), the number of fins and of windows near the bay, where a fence and
the foreshortening hide them, the bottom of the roller door, behind bicycles, and the heights of domes, fans and
vents. Not drawn, for want of a photograph: any opening in the street front north of the bay, in the bay's north side,
in the north and east walls, and in the rest of the hall's south side, where arrows point to the museum's entrance.
Left out: the raised lettering "Nxt Museum" on the brick, the fence, and the terrace covers now along the street front,
whose height no picture shows.

`along` runs along the Asterweg front, north-north-west (bearing 343); `out` runs east-north-east, away from the
street. The street front is at out -3.5 to -7.2; the hall lies at out 8 to 52. The pin (the OSM museum node) is on
the front block.
"""

HALL = [(14.1, 8.4), (-17.3, 8.0), (-17.7, 52.2), (12.6, 52.5)]
# The front block without its bay; south of the bay the wall behind the windows lies 0.2 m back.
FRONT = [(14.1, -3.2), (-2.2, -3.5), (-9.4, -3.6), (-9.4, -3.4), (-20.35, -3.3), (-20.4, 7.9), (-17.3, 8.0), (14.1, 8.4)]
OUTLINE = [(12.8, 52.0), (-17.6, 52.0), (-17.4, 8.4), (-20.5, 8.4), (-20.5, -3.9), (-9.7, -3.9), (-9.7, -7.2),
           (-2.3, -7.2), (-2.3, -3.8), (13.8, -3.8), (13.9, 6.5), (14.0, 8.3), (13.0, 8.4)]

# On the roofs, from the aerial photograph.
DOMES = [(10.2, 5.8), (6.5, 5.8), (6.5, 2.5), (2.9, 5.8), (-0.7, 5.8), (-12.2, 3.3), (-13.1, 6.2)]
FANS = [(7.8, 1.3), (7.9, 3.5), (-7.1, -1.8), (-11.6, -0.4), (-15.6, -0.1)]
VENTS = [(9.6, 31.0), (-6.1, 43.0), (-12.3, 42.9), (-15.8, 37.8), (-15.8, 28.8), (-15.9, 15.3), (-16.0, 50.2)]


def draw(h):
    s = h.site(343)
    P = h.part
    p = [P(s.ring(HALL), 0, 11.0), P(s.ring(FRONT), 0, 8.6)]

    # The street front south of the bay: the brick end wall's edge, then sill, middle panels and fascia, with uprights
    # between the windows.
    p.append(P(s.box(-20.4, -20.1, -3.55, -3.3), 0, 8.6))
    for lo, hi in ((0, 2.1), (3.95, 6.3), (7.7, 8.6)):
        p.append(P(s.box(-20.1, -9.4, -3.55, -3.3), lo, hi))
    for a in (-18.65, -16.45, -14.65, -12.65, -10.75):
        for lo, hi in ((2.1, 3.95), (6.3, 7.7)):
            p.append(P(s.box(a - 0.25, a + 0.25, -3.5, -3.3), lo, hi))

    # The south end wall: the double door, and a pair of windows on each floor.
    for o0, o1, lo, hi in ((-2.4, -0.95, 0.4, 3.85), (-0.85, 0.6, 0.4, 3.85), (3.9, 5.35, 2.1, 3.85), (5.5, 6.95, 2.1, 3.85),
                           (3.9, 5.35, 5.95, 7.75), (5.5, 6.95, 5.95, 7.75)):
        p.append(P(s.box(-20.48, -20.3, o0, o1), lo, hi))

    # The glazed bay: glass a little back, under a deep fascia, with wide corner posts.
    p.append(P(s.box(-9.2, -2.3, -6.85, -3.4), 0, 7.6))
    p.append(P(s.box(-9.4, -2.1, -7.05, -3.4), 7.6, 8.6))
    p.append(P(s.box(-9.4, -8.95, -7.05, -6.7), 0, 7.6))
    for i in range(12):                                     # the fins to the street
        a = -8.45 + i * 0.53
        p.append(P(s.box(a - 0.04, a + 0.04, -7.0, -6.85), 0, 7.6))
    for z in (1.95, 3.75, 5.85):                            # and the rails behind them
        p.append(P(s.box(-8.95, -2.3, -6.93, -6.85), z - 0.05, z + 0.05))
    for o in (-5.98, -5.29, -4.6, -3.9):                          # the uprights and rails of the south side
        p.append(P(s.box(-9.32, -9.2, o - 0.04, o + 0.04), 0, 7.6))
    for z in (3.55, 4.75, 5.95):
        p.append(P(s.box(-9.32, -9.2, -6.7, -3.55), z - 0.05, z + 0.05))
    # The two hanging signs on its corner.
    p.append(P(s.box(-9.35, -9.25, -7.9, -7.05), 4.15, 4.7))
    p.append(P(s.box(-9.35, -9.25, -7.67, -7.05), 3.55, 4.1))

    # The hall's south side: a downpipe and the roller door.
    p.append(P(s.box(-17.55, -17.3, 16.7, 16.9), 0, 10.9))
    p.append(P(s.box(-17.55, -17.3, 17.6, 20.8), 0, 5.2))

    # Skylight domes and fans on the front block, vents on the hall.
    p += [P(s.circle(a, o, 0.6, 12), 8.6, 9.0, 0.4, 'dome') for a, o in DOMES]
    p += [P(s.box(a - 0.25, a + 0.25, o - 0.4, o + 0.4), 8.6, 9.4) for a, o in FANS]
    p += [P(s.circle(a, o, 0.35, 10), 11.0, 12.2) for a, o in VENTS]

    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 35,   # from the south-west corner, as in the museum's own photograph
        'g': [
            '...........',
            '.......####',
            '###########',
            '#.#.#######',
            '#.#.#.#.###',
            '#.#.#######',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#####.#',
            '###########',
            '...........',
        ],
    }
