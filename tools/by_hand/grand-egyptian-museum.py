"""Grand Egyptian Museum, Giza (Heneghan Peng Architects, competition 2003, opened 2025).

OpenStreetMap maps the museum as one outline with no height. The outline is right and is kept as the ground; the
volumes are drawn from the satellite picture (Esri World Imagery), the visitor guide map and photographs of the
entrance front and the hanging obelisk (Wikimedia Commons, "Grand Egyptian Museum 2025", "Grand Egyptian Museum
Facade 3", "Hanging Obelisk outside the Grand Egyptian Museum"), and a view of the gallery ends from the south.
The plan is a wedge between two straight lines that meet far to the north-west: the west edge against the desert
plateau and the stone entrance front on the plaza. The roof is folded in six bands that fan out between them towards
the pyramids and end in a saw-tooth of gallery windows. From north to south: the conference centre, the entrance
court under its smooth canopy, the museum.

Published (ASCE Civil Engineering, Nov 2025): conference centre about 140 by 110 m with its roof garden 18 m above
the entrance floor, museum about 190 by 210 m, roof bays up to 40 m wide, gallery windows up to 24 m high at the top
of a stair that climbs 24 m; the roof slopes up towards the pyramids. Estimated from photographs: every height here
(the front 26 m at the north end rising to 44 m at the gallery ends, the canopy 31 m, the entrance pyramid 24 m,
the obelisk 20 m with its plinth, the service row 8 m, the conservation centre 10 m). The real ground climbs about
24 m from the plaza to the plateau; the map is flat, so heights are taken from the plaza.

`along` runs north and `out` runs east, both from the pin, which stands on the conference centre's roof. The front
runs from (77 north, 28 east) to (-216 north, 250 east) and faces north-east.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):                       # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    def west(n):                         # the west edge, against the plateau
        return -77 - 0.391 * n

    def front(n):                        # the entrance front, on the plaza
        return 86.5 - 0.759 * n

    def ray(t, n):                       # a fold line: t = 0 on the west edge, 1 on the front
        return west(n) + t * (front(n) - west(n))

    def clip(poly, p, q):
        """The piece of a polygon to the left of the line from p to q."""
        def side(a):
            return (q[0] - p[0]) * (a[1] - p[1]) - (q[1] - p[1]) * (a[0] - p[0])
        out = []
        for i, a in enumerate(poly):
            b = poly[(i + 1) % len(poly)]
            sa, sb = side(a), side(b)
            if sa >= 0:
                out.append(a)
            if (sa > 0 > sb) or (sa < 0 < sb):
                f = sa / (sa - sb)
                out.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])))
        return out

    def band(k, n0, n1):                 # band k of six, between two northings
        return [(ray(k / 6, n0), n0), (ray((k + 1) / 6, n0), n0), (ray((k + 1) / 6, n1), n1), (ray(k / 6, n1), n1)]

    # The entrance court's corners: A on the west edge, B and C on the front.
    A, B, C = (west(-103), -103), (front(17), 17), (front(-114), -114)
    p = []
    # The conference centre: the six folds, alternately high and low, north of the court.
    for k in range(6):
        for n0, n1, top in ((77, 0, 26.0), (0, -103, 28.5)):
            poly = clip(band(k, n0, n1), A, B)
            if len(poly) >= 3:
                p.append(part(ring(poly), 0, top + (2.0 if k % 2 else 0)))
    # The entrance court: one smooth canopy between the two buildings.
    p.append(part(ring([A, B, C]), 0, 31.0))
    # The museum: the same six folds, climbing towards the pyramids; each band ends in a gallery window, further
    # south the further west it lies.
    ends = (-281, -256, -245, -233, -210, -217)
    for k in range(6):
        cuts = (17, -150, -195, ends[k])
        for (n0, n1), top in zip(zip(cuts, cuts[1:]), (34.0, 38.5, 42.0)):
            poly = clip(band(k, n0, n1), C, A)
            if len(poly) >= 3:
                p.append(part(ring(poly), 0, top + (2.0 if k % 2 else 0)))
    # The entrance: a pyramid that stands half out of the front.
    ea, na = front(-29), -29
    d = 24.0
    p.append(part(ring([(ea, na + d), (ea + d * 0.8, na + d * 0.6 - d), (ea, na - d), (ea - d * 0.8, na - d * 0.6 + d)]), 0, 24.0, 24.0, 'pyramidal'))
    # The hanging obelisk on the plaza: a plinth on four legs, the obelisk above it.
    oe, on = 217, -1
    for de, dn in ((-4, -4), (4, -4), (4, 4), (-4, 4)):
        p.append(part(ring([(oe + de - 1, on + dn - 1), (oe + de + 1, on + dn - 1), (oe + de + 1, on + dn + 1), (oe + de - 1, on + dn + 1)]), 0, 4.0))
    p.append(part(ring([(oe - 5, on - 5), (oe + 5, on - 5), (oe + 5, on + 5), (oe - 5, on + 5)]), 4.0, 5.5))
    p.append(part(ring([(oe - 1.2, on - 1.2), (oe + 1.2, on - 1.2), (oe + 1.2, on + 1.2), (oe - 1.2, on + 1.2)]), 5.5, 20.0, 2.0, 'pyramidal'))
    # The low service row that carries the west edge on to the north, as OpenStreetMap outlines it.
    p.append(part(ring([(-107, 77), (-93, 26), (-120, 25), (-160, 135), (-207, 269), (-190, 279), (-161, 204), (-134, 133)]), 0, 8.0))
    # The conservation and energy centre: a long low slab on the south-west boundary, across the Dunal park.
    p.append(part(ring([(-350, -290), (-306, -290), (-110, -487), (-153, -486)]), 0, 10.0))
    # Its mark: the stone front climbing towards the pyramids, the entrance pyramid cut into it.
    mark = ['.........##',
            '......#####',
            '...########',
            '###########',
            '#####.#####',
            '####...####',
            '###.....###',
            '##.......##',
            '###########']
    # Seen from the plaza, past the obelisk: the camera looks south-west at the entrance front.
    return {'o': h.mapped['o'], 'p': p, 'v': 233, 'g': mark}
