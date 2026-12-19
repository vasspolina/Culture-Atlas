"""Zeppelin Museum, Friedrichshafen: the former Hafenbahnhof (harbour station), Karl Hagenmayer, 1929 to 1933, rebuilt
after the war damage of 1944, converted to the museum 1993 to 1996.

A long, flat-roofed white block of the Neue Sachlichkeit on the harbour quay, its long front facing south-east onto
the lake, with a square clock tower at its south-west end. OpenStreetMap outlines it well (way 35929714) and maps the
tower (way 738264366) and the canopy along the quay (way 762563200), but gives the block 9.6 m and the tower 16 m.
Here the three mapped rings are kept and the heights taken from a photograph of the lake front taken from the water
(Wikimedia Commons, "Aussenansicht Zeppelin Museum"), scaled by the front's mapped length of 76 m: the block to its
cornice about 12.8 m (three storeys), the tower about 21 m with a small box on its roof to about 22.4 m, the canopy
over the quay-side ground floor at about 4 m. A view from the harbour mole (Commons, "Friedrichshafen
Zeppelinmuseum") and aerial imagery give the roof: a raised flat-topped roof over the big hall in the back half,
about 1.5 m above the cornice, and a small glazed hipped rooflight beside the tower. No dimensions are published; all
heights are estimates, plan positions are OpenStreetMap's.

`along` runs north-east along the lake front (bearing 52), from the tower (along -45) to the north-east end
(along 37); `out` runs south-east, square to it, towards the lake: the quay front stands at out = 16, the track side
at out = -25.
"""

OUTLINE = [[9.4828948, 47.6504549], [9.4828467, 47.6504952], [9.4828193, 47.6504808], [9.4827912, 47.650466],
           [9.4827846, 47.6504626], [9.4827371, 47.6505037], [9.4827711, 47.6505215], [9.4826036, 47.6506638],
           [9.4827783, 47.650758], [9.4828537, 47.6507988], [9.4827832, 47.6508507], [9.4828819, 47.6509083],
           [9.4831574, 47.6510556], [9.4832562, 47.6511198], [9.4833253, 47.6510642], [9.4833453, 47.6510768],
           [9.4833954, 47.6511078], [9.4834539, 47.6510619], [9.4836351, 47.6509199], [9.483691, 47.6508761],
           [9.4834942, 47.6507741], [9.483072, 47.6505493], [9.4828948, 47.6504549]]
TOWER = [[9.4827371, 47.6505037], [9.4827711, 47.6505215], [9.4828589, 47.6505676], [9.4829064, 47.6505265],
         [9.4828467, 47.6504952], [9.4828193, 47.6504808], [9.4827912, 47.650466], [9.4827846, 47.6504626],
         [9.4827371, 47.6505037]]
CANOPY = [[9.4827912, 47.650466], [9.4828552, 47.6504109], [9.4835164, 47.6507589], [9.4834942, 47.6507741],
          [9.483072, 47.6505493], [9.4828948, 47.6504549], [9.4828467, 47.6504952], [9.4828193, 47.6504808],
          [9.4827912, 47.650466]]


def draw(h):
    s = h.site(52, 47.65079, 9.48317)
    part = h.part
    p = [
        # The station block, to its cornice.
        part(OUTLINE, 0, 12.8),
        # The clock tower at the south-west end, and the small box on its roof.
        part(TOWER, 0, 21.0),
        part(s.box(-43.0, -38.5, 6.5, 10.0), 21.0, 22.4),
        # The canopy over the quay-side ground floor, carrying the restaurant terrace.
        part(CANOPY, 3.6, 4.2),
        # The raised roof over the big hall in the back half.
        part(s.box(-8.0, 21.0, -22.0, -2.0), 12.8, 14.3),
        # The glazed rooflight beside the tower.
        part(s.box(-30.0, -21.0, -8.0, 2.0), 12.8, 14.6, 1.8, 'hipped'),
    ]
    # Its mark: the tall clock tower at the left end of the long low station front.
    mark = ['...........',
            '###........',
            '#.#........',
            '###........',
            '###........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###########']
    # From the water, looking north-west at the lake front with the tower at its left.
    return {'o': [OUTLINE], 'p': p, 'v': 322, 'g': mark}
