"""Galleria Nazionale d'Arte Moderna e Contemporanea, Viale delle Belle Arti 131, Valle Giulia, Villa Borghese, Rome.

Cesare Bazzani's Palazzo delle Belle Arti (1911-1915), doubled behind by Bazzani himself in 1933; the Cosenza wing
(Luigi Cosenza, funded 1973, opened 1988) joined to its back on the Via Antonio Gramsci side. Sources: OpenStreetMap's
multipolygon for the palace (relation 2980622: the outer wall and three inner courts, which fit the aerial view to a
couple of metres), the Esri World Imagery aerial view (the skylit halls under red hipped roofs, the courts, the dark
roof of the Cosenza wing with its row of skylights and its own square court at the west end; the wing is not mapped in
OpenStreetMap and its footprint here is read from the aerial view), the front from Viale delle Belle Arti (Wikimedia
Commons, "Galleria nazionale d'arte moderna - Rome, Italy - DSC05142.jpg": long two-tier wings, a taller central block
with a recessed columned loggia between two piers that carry sculpture groups, the broad stair), and the side on Via
Gramsci (Commons "GNAM12.jpg"). No heights are published that I found: the wings at 15 m, the central block's attic
at 23 m and its piers at 26 m, the hall roofs and the Cosenza wing (12 m, its court block 15 m) are estimates from the
photographs (people on the stair as scale). `along` runs with the front, east-south-east (bearing 120) down the avenue;
`out` runs from the back towards the avenue, the front wall at out = 47, the central block to 60, the stair to 74.
"""

# OpenStreetMap's outer wall of the palace in the frame below (along, out), metres, rounded.
PALACE = [(-95, -24), (-36, -23), (-36, -30), (-29, -29), (-29, -23), (-2, -23), (-2, -29), (5, -29), (5, -23), (61, -22),
          (61, 7), (48, 7), (48, 16), (52, 16), (52, 47), (50, 47), (50, 50), (41, 50), (41, 48), (10, 47), (10, 49),
          (2, 49), (2, 60), (-37, 60), (-37, 58), (-38, 50), (-46, 50), (-46, 47), (-76, 47), (-76, 49), (-85, 49),
          (-85, 47), (-87, 47), (-87, 14), (-83, 14), (-83, 5), (-95, 5)]


def draw(h):
    s = h.site(120, 41.917236, 12.482531)
    part = h.part
    box = s.box
    p = []
    W = 15.0                      # the wings' cornice above the avenue
    # The 1933 half behind: flat roofs round the apse-ended court (along -35..-2, out -18..1).
    p.append(part(box(-95, -35, -24, 5), 0, W - 1))
    p.append(part(box(-2, 61, -23, 7), 0, W - 1))
    p.append(part(box(-35, -2, -23, -18), 0, W - 1))
    p.append(part(box(-36, -29, -30, -23), 0, W - 1))
    p.append(part(box(-2, 5, -29, -23), 0, W - 1))
    # The 1911 half: the wings round the two front courts (along -40..-26 and -9..6, out 22..39).
    p.append(part(box(-87, -40, 5, 47), 0, W))
    p.append(part(box(-83, -87, 5, 14), 0, W))
    p.append(part(box(6, 48, 5, 47), 0, W))
    p.append(part(box(48, 52, 16, 47), 0, W))
    p.append(part(box(-26, -9, 22, 47), 0, W))
    p.append(part(box(-40, -26, 39, 47), 0, W))
    p.append(part(box(-9, 6, 39, 47), 0, W))
    p.append(part(box(-40, 6, 5, 22), 0, W))
    # The end pavilions of the front, a little higher.
    p.append(part(box(-87, -76, 30, 49), 0, W + 1.5))
    p.append(part(box(41, 52, 30, 50), 0, W + 1.5))
    # The skylit halls under red hipped roofs: the two side halls and the great central hall.
    p.append(part(box(-79, -50, 21, 37), W, W + 3, 3, 'hipped'))
    p.append(part(box(10, 38, 22, 37), W, W + 3, 3, 'hipped'))
    p.append(part(box(-39, 0, 6, 19), W, W + 4.5, 4.5, 'hipped'))
    p.append(part(box(-25, -14, 22, 42), W, W + 1.5, 1.5, 'hipped'))
    # The central block on the avenue: the loggia between the piers, its attic, and the piers that carry the sculpture.
    p.append(part(box(-46, -37, 47, 50), 0, W + 1.5))
    p.append(part(box(-30, -5, 47, 57), 0, 19))
    p.append(part(box(-37, 2, 48, 58), 19, 23))
    p.append(part(box(-37, -30, 48, 60), 0, 26))
    p.append(part(box(-5, 2, 48, 60), 0, 26))
    # The stair up to the loggia, in four flights.
    for i, (o0, o1) in enumerate(((57, 63), (63, 67), (67, 71), (71, 74))):
        p.append(part(box(-31, -4, o0, o1), 0, 4.0 - i))
    # The Cosenza wing behind, on the slope to Via Gramsci: a long slab with a row of skylights, and at its west end
    # a block round a square court.
    p.append(part(box(-104, 35, -47, -24), 0, 12))
    p.append(part(box(-110, -104, -52, -32), 0, 12))
    p.append(part(box(-104, -66, -78, -59), 0, 15))
    p.append(part(box(-104, -66, -42, -35), 0, 15))
    p.append(part(box(-104, -94, -59, -42), 0, 15))
    p.append(part(box(-77, -66, -59, -42), 0, 15))
    # The ground covered: the palace as mapped with its stair, and the Cosenza wing.
    palace = s.ring(PALACE[:22] + [(2, 60), (-4, 60), (-4, 74), (-31, 74), (-31, 60)] + PALACE[23:])
    cosenza = s.ring([(-104, -24), (35, -24), (35, -47), (-66, -47), (-66, -78), (-104, -78), (-104, -52), (-110, -52),
                      (-110, -32), (-104, -32)])
    mark = ['..#.....#..',
            '..#######..',
            '..#######..',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '..#######..',
            '.#########.']
    # The front faces south-south-west onto Viale delle Belle Arti: the camera looks north-north-east at it.
    return {'o': [palace, cosenza], 'p': p, 'v': 30, 'g': mark}
