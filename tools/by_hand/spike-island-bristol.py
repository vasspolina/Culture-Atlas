"""Spike Island, 133 Cumberland Road, Bristol: the former Brooke Bond tea-packing factory (built about 1960), taken over
by artists in 1992 and converted by Niall Phillips Architects (opened 1998); remodelled by Caruso St John, 2003-2006.

The building is one long low block on the north side of Cumberland Road, about 128 m of street front, its plan a
trapezium: the west end leans back to the north-west, the east end to the north-west too. Along the road, from the
west: a shed of five barrel vaults running north-south, their arched ends to the road; the brick front range with the
SPIKE ISLAND letters, in front of the former tea-packing hall (now the two main galleries, with a long glazed rooflight);
a stair tower standing up behind the hall; and the east block of studios, two storeys under five barrel vaults that run
east-west. Along the north side there is a low office range at the west end and a taller single-storey range with
rooflights in the middle.

Sources: Caruso St John's drawings of the scheme (as-built first-floor plan at 1:200, and the north, south, west and
east elevations, on carusostjohn.com); photographs on Wikimedia Commons of the brick front on Cumberland Road
("Picnic tables at Spike Island", geograph 4716455; "Spike Island Cafe", geograph 7971054; the side entrance at the
west end, geograph 6752823); the Esri World Imagery aerial view at zoom 19. Published: the floor area (7,000 m2, Caruso
St John). Measured from the drawings, scaled to OpenStreetMap's outline: the five west vaults about 8.4 m wide, the
east vaults about 8.2 m, the tower about 6.5 by 7 m, the front range 9 m deep, the hall 19 m deep. Heights estimated
from the elevations (scaled by the plan, so good to a metre or so): west vaults 4.8 m at the eaves and 7.4 m at the
crown; brick front range 8.2 m; hall 8.6 m with its rooflight to 9.4 m; north middle range 8 m; low north ranges
5 to 5.2 m; east block 7 m at the eaves and 10.8 m at the crowns, its street front 9.9 m; stair tower 15.5 m.

The outline is OpenStreetMap's (way 130404546, tagged Spike Island), which matches the aerial view; the small building
in the notch on the north side is mapped apart ("Spike Sculpture") and left out. `along` runs east along the Cumberland
Road front from the south-west corner; `depth` runs north from that front into the block (the frame's `out` is minus
depth).
"""


def draw(h):
    # The south-west corner, on Cumberland Road (OpenStreetMap's node).
    s = h.site(83.5, 51.4468018, -2.6114465)
    part = h.part

    def ring(pts):
        return s.ring([(a, -d) for a, d in pts])

    def box(a0, a1, d0, d1):
        return ring([(a0, d0), (a1, d0), (a1, d1), (a0, d1)])

    def east(d):
        # Where the east wall stands at a given depth (it leans back to the north-west).
        if d <= 8.1:
            return 127.7 - 2.4 * d / 8.1
        if d <= 44.2:
            return 125.3 - 11.2 * (d - 8.1) / 36.1
        return 114.1 - 2.4 * (d - 44.2) / 7.8

    p = []
    # The west shed: five barrel vaults running north-south, their arched ends to the road, and the wedge of the leaning
    # west wall beside the first.
    for i in range(5):
        p.append(part(box(8.4 * i, 8.4 * (i + 1), 0, 28), 0, 7.4, 2.6, 'round'))
    p.append(part(ring([(0, 0), (0, 28), (-7.4, 28)]), 0, 4.8))
    # The low office range along the north-west side, and the low range with rooflights east of the notch.
    p.append(part(ring([(-7.4, 28), (26.0, 28), (26.0, 29.8), (26.4, 36.2), (-8.0, 30.1)]), 0, 5.2))
    p.append(part(ring([(26.0, 28), (42, 28), (42, 39.3), (34.3, 37.8), (34.1, 29.7), (26.0, 29.8)]), 0, 5.0))
    # The middle: the brick front range on the road, the former tea-packing hall behind it with its long rooflight,
    # and the taller single-storey range along the north side.
    p.append(part(box(42, 85.5, 0, 9), 0, 8.2))
    p.append(part(box(42, 85.5, 9, 28), 0, 8.6))
    p.append(part(box(50, 67, 14, 22), 8.6, 9.4))
    p.append(part(ring([(42, 28), (85.5, 28), (85.5, 43.6), (60.5, 42.9), (42, 39.3)]), 0, 8.0))
    # The stair tower behind the hall.
    p.append(part(box(79, 85.5, 28, 35), 0, 15.5))
    # The east block: its walls over the whole plan, a raised street front, and five barrel vaults running east-west.
    p.append(part(ring([(85.5, 0), (127.7, 0.2), (125.3, 8.1), (114.1, 44.2), (111.7, 52.0), (85.5, 47.3)]), 0, 7.0))
    p.append(part(ring([(85.5, 0), (127.7, 0.2), (east(6), 6), (85.5, 6)]), 7.0, 9.9))
    for i in range(5):
        d0, d1 = 6 + 8.2 * i, 6 + 8.2 * (i + 1)
        p.append(part(ring([(85.5, d0), (east(d0), d0), (east(d1), d1), (85.5, d1)]), 7.0, 10.8, 3.8, 'round'))
    # The ground it covers: OpenStreetMap's outline.
    outline = [[-2.6110174, 51.4471738], [-2.6110071, 51.4471018], [-2.6111224, 51.4470943], [-2.6111269, 51.4471522],
               [-2.61161, 51.4470623], [-2.6114465, 51.4468018], [-2.6108483, 51.4468405], [-2.6096176, 51.4469332],
               [-2.6096656, 51.4470018], [-2.6098845, 51.4473125], [-2.6099316, 51.4473792], [-2.6103148, 51.4473079],
               [-2.6103074, 51.4472753], [-2.6106504, 51.4472461], [-2.6110174, 51.4471738]]
    # Its mark: the road front, the row of vaults at the west, the front range, the tower and the taller east block.
    mark = ['......##...',
            '......##...',
            '......##...',
            '......##...',
            '......#####',
            '.#.#.######',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Looking north across Cumberland Road at the street front.
    return {'o': [outline], 'p': p, 'v': 348, 'g': mark}
