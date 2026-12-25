"""The Menil Collection, main building, 1533 Sul Ross Street, Houston (Renzo Piano with Richard Fitzgerald & Partners,
engineers Ove Arup; built 1983 to 1987).

A long, low gallery block in grey cypress clapboard under a flat roof of curved ferro-cement "leaves" hung from
ductile-iron trusses with glass above them. The leaf roof runs out past the walls on slender white steel columns as a
porch on every side, and is open over eight small gardens. The walls step in and out below it: the middle galleries
stand back from the north lawn behind planted strips, the glazed main entrance is recessed further between them, and
three glazed bays are set back on the south. Along the south side only, lifted clear of the leaf roof, runs the
"treasure house", the closed upper floor where the collection is kept.

Sources:
- the architects' drawings published by the Fondazione Renzo Piano: the floor plan and the treasure house plan of March
  1987 (the grid, the walls, the recesses, the porch, the upper floor's place and size, the garden wall in the north-east),
  the north and south elevations (the heights), section B and the east and west elevations of December 1981 (the
  mechanical floor in the gap under the treasure house);
- photographs seen: Wikimedia Commons, from the north lawn, the south-west and south-east corners and the south side
  (2011 to 2013), which show the porch columns, the recesses and the gap under the upper floor; an oblique aerial
  photograph from the west on the Fondazione's page, which shows the roof openings and the hatch on the upper roof;
- OpenStreetMap relation 21270446 (fetched December 2026): the roof's outline and its eight openings;
- Esri World Imagery, zoom 19.

The grid is 40 ft (12.19 m) along the building, ten bays, with 16 ft (4.88 m) porches at the ends; across it, seven
bays of 20 ft (6.10 m) with 12 ft (3.66 m) porches north and south. Published: the overall height, 13.4 m, which the
south elevation confirms. Scaled from the south elevation, to about 0.2 m: the walls and the leaves' lower edge
(5.5 m), the top of the glass over the trusses (7.5 m), the treasure house's underside (8.35 m) and the hatch.
Estimated: how far the mechanical floor stands back in the gap, and the thickness of the columns.

`along` runs east along the building's long side (bearing 89.4, the mapped outline's long edge); `out` runs south,
from the north lawn towards Branard Street. The frame's origin is close to the middle of the mapped outline.
"""


def draw(h):
    s = h.site(89.4, 29.737282, -95.398470)
    part = h.part
    LEAF, GLASS, UNDER, TOP = 5.5, 7.5, 8.35, 13.4

    # The architects' grid, set on the mapped outline: axes 1 to 13 from west to east, rows K to A from north to south.
    ax = {n: 0.1 + 12.19 * (n - 7) for n in range(2, 13)}
    ax[1], ax[13] = -65.1, 65.3      # the end porches' columns, just inside the roof's edge
    row = {r: 21.0 - 6.096 * i for i, r in enumerate('BCDEFGHJ')}
    row['A'], row['K'] = row['B'] + 3.66, row['J'] - 3.66
    row['R'] = row['B'] - 2.2       # the glazed bays set back on the south side

    p = []
    # The ground floor's walls, one storey, stepping in at the north gardens, the entrances and the two end courts.
    walls = [(2, 'J'), (4, 'J'), (4, 'H'), (6, 'H'), (6, 'F'), (7, 'F'), (7, 'H'), (10, 'H'), (10, 'J'), (12, 'J'),
             (12, 'E'), (11, 'E'), (11, 'D'), (12, 'D'), (12, 'B'), (10, 'B'), (10, 'R'), (9, 'R'), (9, 'B'), (7, 'B'),
             (7, 'R'), (6, 'R'), (6, 'B'), (5, 'B'), (5, 'R'), (4, 'R'), (4, 'B'), (2, 'B'), (2, 'D'), (3, 'D'),
             (3, 'E'), (2, 'E')]
    p.append(part(s.ring([(ax[n], row[r]) for n, r in walls]), 0, LEAF))
    # The wall that closes the north-east garden from the lawn.
    a0, a1, o0, o1, t = ax[8], ax[10], row['J'], row['H'], 0.4
    p.append(part(s.ring([(a0, o0), (a1, o0), (a1, o0 + t), (a0 + t, o0 + t), (a0 + t, o1), (a0, o1)]), 0, LEAF))
    # The porch columns: one to each axis on the long sides, one to each row at the ends.
    posts = [(n, r) for r in 'KA' for n in range(1, 14)] + [(n, r) for n in (1, 13) for r in 'JHGFEDCB']
    for n, r in posts:
        a, o = ax[n], row[r]
        p.append(part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, LEAF))
    # The leaf roof, leaves, trusses and glass together, out to the mapped edge, with its eight mapped openings.
    openings = [(-60.4, -49.3, 2.7, 8.2), (49.5, 60.3, 2.8, 8.3),               # the west and east courts
                (-11.4, -0.6, -16.2, -6.6),                                     # before the main entrance
                (-36.4, -25.0, -21.2, -17.7), (-23.7, -12.5, -21.2, -17.7),     # the north gardens
                (0.7, 11.5, -21.2, -17.6), (12.9, 23.9, -21.2, -17.6), (25.1, 35.9, -21.2, -17.6)]
    roof = part(s.box(-65.3, 65.5, -25.9, 25.3), LEAF, GLASS)
    roof[0] += [s.box(*c) for c in openings]
    p.append(roof)
    # The treasure house: the mechanical floor standing back in the gap, then the closed upper floor, two bays deep.
    p.append(part(s.box(ax[2] + 1.5, ax[12] - 1.5, row['D'] + 1.5, row['B'] - 1.5), GLASS, UNDER))
    p.append(part(s.box(ax[2] - 0.3, ax[12] + 0.3, row['D'] - 0.3, row['B'] + 0.3), UNDER, TOP))
    # The low hatch on its roof, just east of the middle.
    p.append(part(s.box(ax[7], ax[7] + 6.2, 11.5, 17.0), TOP, 13.8))
    # The outline: the mapped multipolygon's outer ring (the leaf roof's edge).
    outline = [[-95.3991479, 29.7375095], [-95.3985544, 29.7375148], [-95.3985171, 29.7375152], [-95.3977953, 29.7375217],
               [-95.3977897, 29.7370598], [-95.398347, 29.7370546], [-95.3985483, 29.7370528], [-95.3991423, 29.7370473],
               [-95.3991479, 29.7375095]]
    # Its mark: the long low front on the lawn, the leaf roof on its thin columns, the treasure house behind.
    mark = ['...........',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#']
    # Seen from the north lawn, as in most photographs: the camera looks south at the long porch.
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
