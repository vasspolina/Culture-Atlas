"""Nxt Museum, Asterweg 22, Amsterdam-Noord: a museum for new media art, opened in 2020 in a former TV and recording studio.

An industrial building from about 1990 (BAG pand 0363100012134051, start date 1990) on the east side of the Asterweg,
next to Eye's Collection Centre: a two-storey front block in black brick and black panels, with a glazed bay standing
out towards the street, and behind it a taller hall in light grey panels. No architect is named in the sources.
OpenStreetMap puts the museum's node inside this building, and its outline is the BAG outline used here.

Measured: plan and heights come from 3DBAG (LoD 2.2 roof, from the AHN point cloud; ground at NAP -0.71 m): the hall,
about 31 by 44 m, flat at 11.0 m; the front block and its bay flat at 8.6 m.

Photograph: the museum's own picture of the outside (nxtmuseum.com/planyourvisit, NxtMuseum_Exterior.jpg), taken from
the pavement at the south-west corner. It shows the brick south end wall, the street front south of the bay, the bay
itself and the first stretch of the hall's south side. Its camera was solved from the 3DBAG corners; the hall and the
bay, not all used in the solving, came out at 10.7 to 11.0 m and 8.5 m, which bears out 3DBAG.

Only the three volumes are drawn. Left out: windows, doors, panels, fins, the downpipe, the signs and lettering, the
fence and terrace covers, and the small skylights, fans and vents that the PDOK orthophoto shows on the two roofs.

`along` runs along the Asterweg front, north-north-west (bearing 343); `out` runs east-north-east, away from the
street. The street front is at out -3.5 to -7.2; the hall lies at out 8 to 52. The pin (the OSM museum node) is on
the front block.
"""

HALL = [(14.1, 8.4), (-17.3, 8.0), (-17.7, 52.2), (12.6, 52.5)]
# The front block without its bay.
FRONT = [(14.1, -3.2), (-2.2, -3.5), (-9.4, -3.6), (-20.4, -3.55), (-20.4, 7.9), (-17.3, 8.0), (14.1, 8.4)]
OUTLINE = [(12.8, 52.0), (-17.6, 52.0), (-17.4, 8.4), (-20.5, 8.4), (-20.5, -3.9), (-9.7, -3.9), (-9.7, -7.2),
           (-2.3, -7.2), (-2.3, -3.8), (13.8, -3.8), (13.9, 6.5), (14.0, 8.3), (13.0, 8.4)]


def draw(h):
    s = h.site(343)
    P = h.part
    p = [P(s.ring(HALL), 0, 11.0), P(s.ring(FRONT), 0, 8.6)]
    # The glazed bay, standing out towards the street.
    p.append(P(s.box(-9.4, -2.1, -7.05, -3.5), 0, 8.6))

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
