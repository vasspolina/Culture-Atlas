"""Munson-Williams-Proctor Arts Institute, Museum of Art, 310 Genesee Street, Utica (Philip Johnson, 1960), with
Fountain Elms (1850, Italianate house of the Williams family) and the 1995 education wing that joins the two.

Sources: the front view from Genesee Street (Wikimedia Commons, "Munson-Williams-Proctor Arts Institute, Utica NY.jpg"),
a view from the south-east corner ("Munson-Williams-Proctor Institute.jpg"), the front of Fountain Elms ("Fountain Elms in
Utica New York taken 09302012.JPG"), Esri aerial imagery, ArchDaily's AD Classics article and Wikipedia. Published: a
windowless cube clad in dark granite over a glazed storey recessed in a dry moat; eight bronze-clad piers, two on each
face, carrying girders that cross the roof; a two-storey skylit sculpture court in the middle; three storeys, the lowest
opening onto the falling ground at the back; the education wing of 1995 linking Fountain Elms. The plan of every part is
OpenStreetMap's (the museum a 36 m square, which matches the aerial's base); the aerial shows the girders as a # over
the roof, two each way, splitting it into nine bays with the skylight in the middle one. Estimated from the photographs
(scaled by the 36 m face): the granite block's top at 12.4 m, the piers and girders 3 m above it, the piers about 9 m
either side of the middle of each face, the glazed storey showing about 1.2 m above the ground, the wing and link one
storey (4 to 4.5 m), Fountain Elms' eaves about 10 m and roofs about 2.5 m high. The art school buildings across the
lawn to the north-west are left out.
`along` runs north-east along Genesee Street; `out` runs square to it towards the street (south-east), from the pin,
which stands in the middle of the museum. The museum's front is at out = 18.
"""


def draw(h):
    s = h.site(56.5)
    part = h.part
    p = []
    # The museum: a 36 m square (OpenStreetMap's), middle at (0.5, -0.15).
    ac, oc, hw = 0.5, -0.15, 17.9
    # The glazed storey in the moat, set back under the block, and the granite block above it.
    p.append(part(s.box(ac - hw + 1, ac + hw - 1, oc - hw + 1, oc + hw - 1), 0, 1.2))
    p.append(part(s.box(ac - hw, ac + hw, oc - hw, oc + hw), 1.2, 12.4))
    # The skylight over the sculpture court, in the middle bay of the roof.
    p.append(part(s.box(ac - 8.2, ac + 8.2, oc - 8.2, oc + 8.2), 12.4, 13.0))
    # The eight piers, two on each face, standing proud of the granite, and the four girders they carry over the roof.
    pw, pj, gt = 0.7, 1.6, 15.4
    for d in (-8.9, 8.9):
        for side in (-1, 1):
            o0 = oc + side * hw
            p.append(part(s.box(ac + d - pw, ac + d + pw, min(o0, o0 + side * pj), max(o0, o0 + side * pj)), 0, 12.4))
            a0 = ac + side * hw
            p.append(part(s.box(min(a0, a0 + side * pj), max(a0, a0 + side * pj), oc + d - pw, oc + d + pw), 0, 12.4))
        p.append(part(s.box(ac - hw - pj, ac + hw + pj, oc + d - pw, oc + d + pw), 12.4, gt))
        p.append(part(s.box(ac + d - pw, ac + d + pw, oc - hw - pj, oc + hw + pj), 12.4, gt))
    # The 1995 education wing (roof with skylights) and the narrow link that runs along it from the museum to Fountain Elms.
    p.append(part(s.ring([(-24.7, 5.4), (-24.6, 17.9), (-56.7, 17.4), (-57.1, 6.1)]), 0, 4.5))
    p.append(part(s.ring([(-17.4, 2.5), (-72.8, 3.3), (-72.7, 5.7), (-57.1, 6.1), (-24.7, 5.4), (-17.4, 5.4)]), 0, 4.0))
    # Fountain Elms, facing Genesee Street: the main house with its two gabled end bays and the porch between them,
    # the wing to its north-east, and the lower rear parts towards the school.
    p.append(part(s.box(-93.5, -78.0, 4.0, 21.5), 0, 12.5, 2.5, 'hipped'))
    p.append(part(s.box(-93.5, -88.8, 15.0, 22.8), 0, 13.0, 2.5, 'gabled'))
    p.append(part(s.box(-82.6, -78.0, 15.0, 22.8), 0, 13.0, 2.5, 'gabled'))
    p.append(part(s.box(-88.3, -82.4, 22.0, 25.2), 0, 4.5))
    p.append(part(s.box(-78.0, -72.2, 4.0, 20.5), 0, 11.0, 2.0, 'hipped'))
    p.append(part(s.ring([(-73.7, -11.1), (-72.8, 4.5), (-95.0, 4.5), (-95.4, -9.0), (-86.6, -10.2)]), 0, 9.0, 2.0, 'hipped'))
    p.append(part(s.box(-92.8, -86.6, -15.2, -9.0), 0, 7.0, 1.5, 'hipped'))
    # The ground covered, as OpenStreetMap outlines the museum, the wing, the link and Fountain Elms.
    rings = [
        [(18.4, -18.5), (18.3, 17.7), (-17.4, 18.2), (-17.4, 5.4), (-17.4, 2.5), (-17.4, -17.7)],
        [(-24.7, 5.4), (-24.6, 17.9), (-56.7, 17.4), (-57.1, 6.1)],
        [(-17.4, 2.5), (-72.8, 3.3), (-72.7, 5.7), (-57.1, 6.1), (-24.7, 5.4), (-17.4, 5.4)],
        [(-73.7, -11.1), (-72.8, 3.3), (-72.7, 5.7), (-71.8, 20.5), (-77.6, 20.5), (-77.7, 23.1), (-82.2, 22.7),
         (-82.1, 25.4), (-88.5, 25.1), (-88.5, 22.4), (-93.5, 22.8), (-95.4, -9.0), (-92.2, -9.5), (-92.8, -14.9),
         (-86.8, -15.4), (-86.5, -10.2)],
    ]
    o = [s.ring(r) for r in rings]
    # Its mark: the granite face from Genesee Street, the two piers rising above it, the entrance under the middle.
    mark = ['..#.....#..',
            '..#.....#..',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '####...####',
            '####...####']
    # Seen from Genesee Street: the camera looks north-west at the front, Fountain Elms to its left.
    return {'o': o, 'p': p, 'v': 326, 'g': mark}
