"""V&A East Museum, Waterfront Square, East Bank, Queen Elizabeth Olympic Park, Stratford (O'Donnell + Tuomey,
topped out 2023, opened 2025-26). The V&A East Storehouse at Here East is a separate building and is not drawn here.

From the architects' plans and section published by Dezeen (April 2026: ground floor, roof plan and section A-A, each
with a 5 m bar and a north point), Dezeen's photographs from across the Waterworks River (March 2026), a Wikimedia
Commons view from the podium ("V&A East - 2025-08-24.jpg"), and OpenStreetMap (way 1042201707, "V&A East Museum", and
its building parts, which put the crown at 14 levels, the north-west and river sides at 10 and the side toward the
London College of Fashion at 5). The building is a faceted block clad in precast concrete panels: its north-west and
north-east faces stand nearly upright; the faces toward the river (south-west) and toward the college (south-east) lean
in as they rise, so the block narrows to a flat roof; on the roof stands a crown, clad in the same panels, with the
V&A sign over a dark recessed terrace on the river side. Published: the full height, 42.5 m (V&A, topping out). From
the drawings: the roof outline and the crown's plan (the roof plan), the lean of the south-east face, about 8 m in
from the ground to the roof (section A-A). Estimated: the roof at 30 m (in the section and in the river photographs it
stands at about 0.7 of the full height; the section's own bar gives 28 m to the roof and 40 m to the top, a little
short of the published figure); the terrace recess, 30 to 33.5 m, about 2 m deep. The plans are placed on the map by
a best fit of the roof plan's outer corners to OpenStreetMap's outline (2 m at worst; plan up runs to 40 degrees east
of north). Points are given in the plan's own pixels and turned into metres by `pt`; the frame is h.site(0) at the
pin, so `along` runs north and `out` east.
"""

# Plan pixels (x right, y down) to metres east and north of the pin: the fit described above.
A, B, C, D = 0.126199, -0.105370, 10.875, 114.724


def pt(x, y):
    e = A * x + B * y + C
    n = B * x - A * y + D
    return (n, e)


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The ground outline (the roof plan's outer line: the facets' feet) and, vertex for vertex, the roof outline at
    # 30 m: the river and college sides drawn in to the crown's walls, the north-west and north-east sides upright.
    ground = [(352.5, 442.5), (460, 450), (462.5, 490), (492.5, 507), (507.5, 520), (525, 615), (520, 710),
              (425, 715), (352.5, 742.5), (285, 705), (272.5, 627.5), (300, 550), (272.5, 520), (302.5, 459)]
    roof = [(352.5, 442.5), (460, 450), (462, 490), (462, 507), (462, 520), (462, 615), (462, 687),
            (397, 676), (352, 667), (303, 657), (272.5, 627.5), (300, 550), (272.5, 520), (302.5, 459)]
    o = s.ring([pt(*q) for q in ground])
    # The faceted body, in eight steps from the ground outline to the roof outline.
    steps, top = 8, 30.0
    for i in range(steps):
        t = i / (steps - 1)
        ring = [(g[0] + (r[0] - g[0]) * t, g[1] + (r[1] - g[1]) * t) for g, r in zip(ground, roof)]
        p.append(part(s.ring([pt(*q) for q in ring]), top * i / steps, top * (i + 1) / steps))
    # The crown: its walls carry on up from the north-west and north-east faces; on the river side a dark terrace
    # under the sign, set back about 2 m, and the crown proper above it to 42.5 m.
    crown = [(330, 473), (397, 453), (462, 453), (462, 687), (303, 657), (273, 628), (330, 551)]
    recess = [(330, 473), (397, 453), (462, 453), (462, 675), (305, 645), (276, 620), (330, 551)]
    p.append(part(s.ring([pt(*q) for q in recess]), 30.0, 33.5))
    p.append(part(s.ring([pt(*q) for q in crown]), 33.5, 42.5))
    # The mark: the river front, the crown on the leaning block, the two lifted feet at the ground.
    mark = ['....#####..',
            '....#####..',
            '....#####..',
            '..########.',
            '..########.',
            '.#########.',
            '.##########',
            '.##########',
            '.###.####.#',
            '.##...##..#',
            '.#.....#..#']
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
