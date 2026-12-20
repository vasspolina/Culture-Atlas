"""MARe / Muzeul de Artă Recentă, Bulevardul Primăverii 15, Bucharest (YTAA, Youssef Tohme, opened October 2018).

A new building, not a converted villa: a dark brick block over a glazed ground floor, on the corner of Bulevardul
Primăverii and Strada Heleșteului, its narrow end to the boulevard and its long side to Heleșteului. Sources: the
ArchDaily project page (photographs by Cosmin Dragomir from the boulevard, plans and the two sections) and
OpenStreetMap way 244848005 (name, tags and outline: 27.9 by 11.6 m). Published: the floor area (1,200 to 1,580 m²
over five levels, one of them below ground). Estimated from the sections and the street photograph: a glazed ground
floor of about 4.3 m, two gallery floors to about 12.5 m, an attic over the front two thirds to about 15 m with a low
ridge to 16.5 m, a public roof terrace over the back third; the first floor and the boulevard end of the second floor
stand a little forward of the glass. `along` runs from the boulevard front (along = 0) back along Heleșteului to the
rear wall (27.9); `out` runs from the neighbour's side (out = 0, southwest) to the Heleșteului side (11.6).
"""


def draw(h):
    # the south corner of the mapped outline, on the boulevard
    s = h.site(321.4, 44.4677702, 26.0891068)
    part = h.part
    L, W = 27.9, 11.6
    p = []
    # The glazed ground floor, set back under the brick, its boulevard end cut on a slant.
    p.append(part(s.ring([(1.0, 0.6), (L - 0.4, 0.6), (L - 0.4, W - 0.5), (2.6, W - 0.5)]), 0, 4.3))
    # First floor: the whole block, standing a little forward over the street.
    p.append(part(s.box(-0.6, L, 0, W), 4.3, 8.6))
    # Second floor: the body, and the boulevard end's left half pushed further out.
    p.append(part(s.box(0, L, 0, W), 8.6, 12.5))
    p.append(part(s.box(-1.2, 4.0, 0, 5.6), 8.6, 12.5))
    # The attic over the front: lower on the neighbour's side, higher with a low ridge on the Heleșteului side.
    p.append(part(s.box(0, 17.5, 0, 5.6), 12.5, 14.8))
    p.append(part(s.box(0, 19.0, 5.6, W), 12.5, 16.5, 1.2, 'gabled'))
    # The stair and lift core in the middle of the plan, rising behind the attic, and the stair head onto the terrace.
    p.append(part(s.box(17.5, 20.5, 3.6, 7.8), 12.5, 16.2, 0.8, 'skillion'))
    p.append(part(s.box(20.5, 23.0, 3.6, 6.0), 12.5, 15.0))
    # The parapet round the roof terrace at the back.
    p.append(part(s.box(17.5, L, 0, 0.3), 12.5, 13.6))
    p.append(part(s.box(19.0, L, W - 0.3, W), 12.5, 13.6))
    p.append(part(s.box(L - 0.3, L, 0, W), 12.5, 13.6))
    o = [s.box(-0.6, L, 0, W)]
    g = [
        '..########.',
        '.#########.',
        '.#########.',
        '##########.',
        '##########.',
        '.#########.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#.#.#.#.#.',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 321, 'g': g}
