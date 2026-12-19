"""CIAP, Genk: since November 2023 the art centre Jester (formed in 2021 from the merger of CIAP and FLACC) works from a
new group of three low pavilions on the C-mine site, Schachtboklaan 11, west of the old Winterslag colliery
(51N4E with Point Supreme; invited competition 2018, design 2019 to 2022, built 2022 to 2023; 1,800 m2 built).

The three pavilions stand on either side of the Schachtboklaan, the lane that runs east from the open platform
towards LUCA and the C-mine cultural centre. North of the lane: the Kunsthal (exhibition building) at the west, the
artist residence at the east, and between them a walled garden. South of the lane: the long workshop and studio
building. The sources were 51N4E's project page (its site plan, its ground-floor plan with dimensions, and
photographs), and OpenStreetMap, which outlines all three (way 1219515580, tagged Jester, Schachtboklaan 11; way
1219515578, Schachtboklaan 10; way 1219515579, unnamed) but gives no heights. The mapped outlines agree with the plan
to within 0.3 m (Kunsthal 22.97 m wide, residence 12.90 m, workshop block 42.04 m) and are used as they are.

Views seen: the Kunsthal's west elevation (corrugated metal, the headframes behind it), its south front with three
double doors, the corner of its walled outdoor room with a window cut in the fence, the brick front of the workshop
block's cafe with a striped awning and the metal-clad workshops behind it, a corrugated volume on a brick plinth,
and the timber and brick single-storey fronts along the lane.

Published: the plan dimensions above. Estimated from the photographs, scaled by doors and by the plan widths: the
Kunsthal's west bay (storage room) 4.2 m, its exhibition hall and east bay 5.9 m (the west elevation and the south
front both give them as 1.4 times the storage bay), the fence of its outdoor room (the north-west corner, open to the
sky) 2.7 m; the workshop block's north row of studios and its corridor 4.0 m, its south row of large workshops,
metal-clad over a brick plinth, 6.8 m; the residence 3.6 m. All roofs flat.

`along` runs east (bearing 91), along the Schachtboklaan; `out` runs south. The origin is the workshop block's
north-west corner; the lane lies between out = -11 (the Kunsthal's south front) and out = 0. The record's pin is on
the Energiegebouw (C-mine 10), where CIAP worked from 2020 to 2023, about 250 m east-north-east of these pavilions.
"""


def draw(h):
    s = h.site(91, 50.9816876, 5.487016)
    part = h.part
    p = []

    # Workshop and studio block (OpenStreetMap way 1219515580), with the recess at the corridor's east door.
    block = s.ring([(0.0, 0.0), (42.7, 0.0), (42.7, 9.0), (41.8, 9.0), (41.8, 11.2), (42.7, 11.2), (42.7, 24.7),
                    (0.0, 24.7)])
    p.append(part(s.ring([(0.0, 0.0), (42.7, 0.0), (42.7, 9.0), (41.8, 9.0), (41.8, 11.2), (0.0, 11.2)]), 0, 4.0))
    p.append(part(s.box(0.0, 42.7, 11.2, 24.7), 0, 6.8))

    # Kunsthal (way 1219515578): storage bay at the south-west, the walled outdoor room north of it, then the
    # exhibition hall and the east bay at one height.
    kunsthal = s.box(-22.9, 0.1, -29.4, -11.1)
    p.append(part(s.box(-22.9, -15.2, -20.6, -11.1), 0, 4.2))
    p.append(part(s.box(-15.2, 0.1, -29.4, -11.1), 0, 5.9))
    p.append(part(s.box(-22.9, -15.2, -29.4, -29.1), 0, 2.7))     # outdoor room: north fence
    p.append(part(s.box(-22.9, -22.6, -29.1, -20.6), 0, 2.7))     # outdoor room: west fence

    # Artist residence (way 1219515579), across the garden.
    residence = s.box(26.9, 39.6, -35.8, -24.0)
    p.append(part(residence, 0, 3.6))

    return {
        'o': [block, kunsthal, residence],
        'p': p,
        'v': 60,
        'g': [
            '...........',
            '...........',
            '..#######..',
            '..#######..',
            '..#########',
            '..#########',
            '###########',
            '###########',
            '#..########',
            '###########',
            '...........',
        ],
    }
