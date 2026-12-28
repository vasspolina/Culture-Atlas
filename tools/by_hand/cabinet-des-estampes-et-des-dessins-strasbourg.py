"""Cabinet des Estampes et des Dessins, 1 allee Kathe Kollwitz, Strasbourg: the print room has its study rooms in the
Pole d'etude et de conservation of the city's museums, the former Union Sociale warehouse of the Coop d'Alsace in the
Port du Rhin. Adolphe Schule for the Union des cooperateurs d'Alsace, about 1956 to 1959; converted and raised by a
storey by Alexandre Chemetoff & Associes, 2018 to 2021 (Archi-Wiki; SPL Deux-Rives). The whole building belongs to the
city's museums: stores, workshops, documentation and the print room.

Photographs seen: from the tower to the south-west, looking down on the west and south sides (SPL Deux-Rives, June
2021); the west canopy during the works (Pierre Frigeni, same site); street views from the north, north-east and
south-west (Panoramax, 2024 and 2026); IGN's aerial.

Measured (IGN LiDAR HD, metres above the street on the north side): the block is 37.7 x 46.9 m; its roof is seven
saw-teeth that run across the block, each about 6.2 m deep, high edge 19.9 m on the north, low edge 18.1 m on the south,
then a flat strip at 17.7 m along the south wall; stair tower 15.7 m; plant in the middle of the roof to 23 m; the awning
on the south at 5.1 m; the east canopy at 4.5 m; the red box under the west canopy 4 m; the raised pavement 0.9 m.
Estimated: the outer edge of the west canopy, an open steel grid the laser falls through (its extent from the aerial,
its rise towards the street from the photographs), and all thicknesses.

`along` runs east-south-east (bearing 121) along the north front, `out` runs south-south-west. The pin stands on the
building.
"""


def draw(h):
    s = h.site(121, 48.574847, 7.790334)
    part, box = h.part, s.box
    south = 211

    def lean(ring, base, top, roof, falls):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = falls
        return q

    a0, a1, o0, o1 = -2.3, 35.4, -33.9, 13.0
    p = [
        # The raised pavement on the west and south sides, with one step.
        part(box(-16.0, a1, o0, 17.4), 0, .45),
        part(box(-15.0, a1, o0, 16.2), .45, .9),
        # The block to the foot of its saw-teeth.
        part(box(a0, a1, o0, o1), 0, 17.7),
    ]
    edges = (-33.9, -27.5, -21.3, -15.1, -8.9, -2.7, 3.5, 9.6)
    for n, f in zip(edges, edges[1:]):
        low = 18.1 if f < 9 else 17.75
        p.append(lean(box(a0, a1, n, f), 17.7, 19.9 if f < 9 else 19.3, (19.9 if f < 9 else 19.3) - low, south))
    p += [
        # The plant and the roof housing in the middle.
        part(box(19.0, 28.3, -15.2, -9.6), 17.7, 22.6),
        part(box(11.5, 15.2, -15.2, -11.8), 17.7, 21.6),
        part(box(15.5, 24.0, -7.6, -3.0), 17.7, 19.95),
        # The stair tower at the south-west corner.
        part(box(-8.3, a0, 8.7, 13.2), 0, 15.7),
        # The awning along the south side.
        part(box(a0, 36.5, o1, 15.4), 4.8, 5.1),
        # The canopy on the east.
        part(box(a1, 46.0, -32.0, 10.5), 4.2, 4.5),
        # The red box under the west canopy, and the canopy, higher towards the street.
        part(box(-13.0, -7.6, -14.6, 2.6), .9, 4.0),
        part(box(-7.0, a0, -33.0, 8.7), 4.1, 4.4),
        part(box(-15.2, -7.0, -35.0, 9.8), 4.5, 4.8),
    ]
    return {
        'o': [s.ring([(-16, o0), (46, o0), (46, 10.5), (36.5, 10.5), (36.5, 17.4), (-16, 17.4)])],
        'p': p,
        'v': 75,
        'g': [
            "#..#..#..#.",
            "##.##.##.##",
            "###########",
            "#.##.##.###",
            "###########",
            "#.##.##.###",
            "###########",
            "........###",
            "###########",
            "#.#.#.#.###",
        ],
    }
