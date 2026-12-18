"""The Broad, 221 South Grand Avenue, Los Angeles (Diller Scofidio + Renfro with Gensler, 2015).

A near-square box wrapped in the "veil", a honeycomb skin of glass-fibre concrete panels, over a concrete "vault"
that hovers mid-height. Sources: the Wikipedia article; Architectural Record (the veil lifted at two corners for the
entrances from Grand Avenue, and a dimple midway up the front facade, the window of the only public second-floor
room); and photographs on Wikimedia Commons: "The Broad LA 2017.jpg" (the south corner from Grand Avenue: the lifted
corner over the glass lobby and the round window to its right), "The Broad & Walt Disney Concert Hall (July 2026).jpg"
(the Grand Avenue front looking north-east, the dimple on the left and the lifted corner at 2nd Street), and
"Exterior of the Broad Museum in Downtown LA.jpg" (the flat, serrated top edge).

The footprint is OpenStreetMap's, about 60 by 58 m, which matches the published 35,000 sq ft column-free top gallery.
Published: the veil spans 70 ft from roof to lobby level; the building is 110 ft tall counting its three levels of
parking below ground. Estimated from those and the photographs: the top at 23 m above Grand Avenue; the lifted corners
7 m high at the corner, the lift running 18 m along the front and 12 m along the side; the dimple about 20 m from the
south corner, between 8 and 14 m up, 10 m across. The skylight monitors sit under the veil's roof and are not drawn.

`along` runs down Grand Avenue from the corner at 2nd Street (along = 0) south-west to the corner on the plaza
(along = 58); `out` runs away from the avenue, north-west towards Hope Street (the back is at out = 60).
"""


def draw(h):
    s = h.site(216.7, 34.054503, -118.250147)       # at the corner of Grand Avenue and 2nd Street
    part = h.part
    o = h.mapped['o']
    ring = o[0]
    # The four corners as OpenStreetMap maps them: A at 2nd Street, B on the plaza (both on Grand Avenue),
    # C on the plaza and D at 2nd Street (both on Hope Street).
    B, C, D, A = (s.of(p) for p in ring[:4])

    def toward(p, q, d):
        """The point d metres from p towards q."""
        L = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        return (p[0] + (q[0] - p[0]) * d / L, p[1] + (q[1] - p[1]) * d / L)

    p = []
    # The two lifted corners on Grand Avenue: the veil's lower edge rises from the pavement to 7 m at each corner,
    # so the opening is cut back from the corner by less at each step up.
    lift, front, side, n = 7.0, 18.0, 12.0, 8
    for i in range(n):
        f = 1 - i / n
        pts = [toward(A, B, front * f), toward(B, A, front * f), toward(B, C, side * f), C, D, toward(A, D, side * f)]
        p.append(part(s.ring(pts), lift * i / n, lift * (i + 1) / n))
    # Above the lifts, the whole box, with the dimple pressed into the front: a shallow ring round a deeper middle.
    p.append(part(s.ring([A, B, C, D]), lift, 8.0))

    def dimpled(a0, a1, depth):
        # The front edge AB runs at out ~ 0; the notch goes `depth` metres into the building from it.
        def edge(a):
            return A[1] + (B[1] - A[1]) * (a - A[0]) / (B[0] - A[0])
        return s.ring([A, (a0, edge(a0)), (a0, edge(a0) + depth), (a1, edge(a1) + depth), (a1, edge(a1)), B, C, D])
    mid = B[0] - 20.0
    p.append(part(dimpled(mid - 5, mid + 5, 1.2), 8.0, 9.5))
    p.append(part(dimpled(mid - 3, mid + 3, 2.6), 9.5, 12.5))
    p.append(part(dimpled(mid - 5, mid + 5, 1.2), 12.5, 14.0))
    p.append(part(s.ring([A, B, C, D]), 14.0, 23.0))
    # Its mark: the front on Grand Avenue, the corners lifted and the round window to the left.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '###.#######',
            '##...######',
            '###.#######',
            '###########',
            '.#########.',
            '..#######..',
            '...#####...']
    # Seen from Grand Avenue: the front faces south-east, so the camera looks north-west.
    return {'o': o, 'p': p, 'v': 307, 'g': mark}
