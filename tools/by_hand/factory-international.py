"""Aviva Studios, Factory International, Water Street, Manchester (OMA, Ellen van Loon; built 2017 to 2023, opened 2023).

Three parts in a row from the River Irwell eastwards, as Architectural Record describes them and the photographs in
Dezeen (19 Oct 2023: from across the Irwell, from the railway bridge to the north-west, from above Liverpool Road
station to the south) and OMA's plans and exploded axonometric show: the Hall, a faceted 1,603-seat theatre clad in
corrugated metal, at the west end facing the river; the Warehouse, a tall box of precast concrete sheet piles, in the
middle; and a row of back-of-house towers at the east end. A truck lift stands north of the Hall.
OpenStreetMap (way 1089886229, "Aviva Studios") outlines the whole building correctly and to the same plan as OMA's
drawings, but gives it no height; its outline is kept, and the parts are placed by it.
Published: the Warehouse's inside, 108 by 210 ft and nearly 70 ft high (33 by 64 by 21 m; it stands on the restored
viaduct arches and the ground-floor foyer). Estimated from OMA's section and the photographs: the Warehouse roof at
28.6 m, its long edges rising to 30 m (the concave top seen from the north-west); the Hall's eaves at 18 m and its
low faceted roof at 24 m, its lower storey recessed under the flaring walls; the towers at 33 m, the truck lift at 13 m.
`along` runs north-north-east (bearing 15) along the Warehouse's long side; `out` runs east-south-east, from the
river towards the towers. The Warehouse lies from out = -9.3 to 32.3, the Hall west of it.
"""


def draw(h):
    s = h.site(15, 53.47817, -2.25773)
    part = h.part
    p = []
    # The Warehouse: the tall concrete box, its two long edges standing a little above its sagging middle.
    p.append(part(s.box(-31.5, 42.0, -9.3, 32.3), 0, 28.6))
    p.append(part(s.box(-31.5, 42.0, -9.3, -5.5), 28.6, 30.0))
    p.append(part(s.box(-31.5, 42.0, 28.5, 32.3), 28.6, 30.0))
    # The Hall: a recessed ground storey, then faceted walls that flare outwards to the eaves, under a low hipped roof
    # that rises to a ridge; its prow points west at the river.
    p.append(part(s.ring([(-26, -10), (-26, -38), (-18, -42), (6, -42), (10, -36), (10, -10)]), 0, 5.0))
    p.append(part(s.ring([(-29, -10), (-29, -42), (-22, -45), (9, -45), (12, -40), (12, -10)]), 5.0, 10.0))
    p.append(part(s.ring([(-31.4, -9.3), (-31.4, -44), (-24, -46.9), (11, -46.9), (14, -42), (14, -9.3)]), 10.0, 18.0))
    p.append(part(s.ring([(-31.4, -9.3), (-31.4, -44), (-24, -46.9), (11, -46.9), (14, -42), (14, -9.3)]), 18.0, 24.0, 6.0, 'hipped'))
    # The truck lift north of the Hall, up to the Warehouse floor.
    p.append(part(s.box(14.0, 19.7, -41.1, -9.3), 0, 13.0))
    # The back-of-house towers on the east: a lower range along the whole strip, two towers and a narrower stair core.
    p.append(part(s.box(-18.8, 31.7, 32.3, 47.0), 0, 20.0))
    p.append(part(s.box(17.5, 31.7, 32.3, 47.0), 20.0, 33.0))
    p.append(part(s.box(1.0, 13.5, 32.3, 44.0), 20.0, 31.0))
    p.append(part(s.box(-18.8, -1.0, 32.3, 47.0), 20.0, 33.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = s.ring([(42.0, -9.3), (41.9, 33.4), (31.8, 33.4), (31.7, 47.0), (-18.9, 46.9), (-18.8, 32.4), (-31.7, 32.3),
                      (-31.4, -46.9), (14.1, -46.7), (14.1, -41.2), (19.7, -41.1), (19.6, -9.3)])
    # Its mark: the faceted Hall, flaring and narrowing, beside the tall Warehouse.
    mark = ['......#####',
            '......#####',
            '.#####.####',
            '##.###.####',
            '###.##.####',
            '####.#.####',
            '.####..####',
            '..###.#####',
            '...##.#####',
            '###########']
    # Seen from across the Irwell, as in the photographs: the camera looks east-south-east at the Hall's west face.
    return {'o': [outline], 'p': p, 'v': 105, 'g': mark}
