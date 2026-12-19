"""Meadows Museum, 5900 Bishop Boulevard, Southern Methodist University, Dallas (Hammond Beeby Rupert Ainge, 2001).

A two-storey block of red brick and limestone, 66,000 sq ft (published), set on a parking structure that runs under the
museum and its plaza and lifts both above the street (the architects' page); a deep loggia faces west across the
plaza to Bishop Boulevard. Sources: the photographs on Wikimedia Commons ("Dallas Meadows Museum 1/2/3.jpg", A.
Praefcke 2008: the arcaded west loggia from the south-west corner, the brick plinth wall with its stair and garage
door, the central door under a round window; "Southern Methodist University July 2016 124 (Meadows Museum).jpg": the
loggia head-on), Esri World Imagery for the roof (a flat roof with glass skylights over the north half, the south half
plain) and OpenStreetMap's outline (way 288541017), which fits the aerial view: 40 m by 66 m with a small bump on the
east side. Estimated, from the photographs: the plinth and terrace 3 m above the street, the main cornice about 12 m
above the terrace (15 m above the street), the loggia 4.5 m deep with its arch crowns at about 12.7 m, nine arches,
skylights 1.5 m high; the terrace's extent from the footpaths mapped on it. `along` runs north up the west front,
`out` runs east, away from Bishop Boulevard; the building stands from along = -34.6 to 31.5, out = -22.2 to 17.6.
"""


def draw(h):
    s = h.site(1.0, 32.83843, -96.78437)
    part = h.part
    a0, a1, w, e = -34.6, 31.5, -22.2, 17.6     # the block, as OpenStreetMap outlines it
    t = 3.0                                     # the terrace on the parking structure
    p = []
    # The plinth: the parking structure under the museum and its terraces, walled in brick.
    p.append(part(s.box(-50, 46, -38, 24), 0, t))
    # The block behind the loggia, and the small east bump.
    lw = w + 4.5                                # the loggia's back wall
    p.append(part(s.box(a0, a1, lw, e), t, 14.2))
    p.append(part(s.box(-6.5, 6.0, e - 0.3, 21.9), t, 8.0))
    # The solid end bays of the west front, full height.
    p.append(part(s.box(a0, -28.0, w, lw), t, 14.2))
    p.append(part(s.box(25.0, a1, w, lw), t, 14.2))
    # The loggia: piers between nine arches, and the wall over them.
    bay = (25.0 - -28.0) / 9
    for i in range(10):
        c = -28.0 + i * bay
        p.append(part(s.box(c - 1.4 if i else c, c + 1.4 if i < 9 else c, w, w + 1.2), t, 12.7))
    p.append(part(s.box(-28.0, 25.0, w, lw), 12.7, 14.2))
    # The cornice, standing out a little, and the attic over it.
    p.append(part(s.box(a0 - 0.5, a1 + 0.5, w - 0.5, e + 0.5), 14.2, 15.0))
    p.append(part(s.box(a0 + 0.3, a1 - 0.3, w + 0.3, e - 0.3), 15.0, 15.8))
    # The skylights over the north galleries, as the aerial view shows them.
    r = 15.8
    for b0, b1 in ((22.7, 27.8),):
        for o0, o1 in ((-12.1, -3.4), (1.7, 10.4)):
            p.append(part(s.box(b0, b1, o0, o1), r, r + 1.5, 1.5, 'hipped'))
    for b0, b1 in ((13.9, 18.5), (4.7, 9.4)):
        for o0, o1 in ((-12.6, -7.9), (5.9, 10.7)):
            p.append(part(s.box(b0, b1, o0, o1), r, r + 1.5, 1.5, 'hipped'))
    p.append(part(s.box(3.4, 19.5, -4.1, 2.2), r, r + 1.8, 1.8, 'gabled'))
    p.append(part(s.box(-4.4, 0.1, -13.9, 3.7), r, r + 1.6, 1.6, 'gabled'))
    # The ground it covers: the block with its east bump, as mapped.
    o = s.ring([(a0, w), (a1, w), (a1, 18.2), (6.0, 18.0), (6.0, 21.9), (-6.5, 21.9), (-6.4, 17.3), (a0, e)])
    # Its mark: the west front, the arcade under its cornice, on the brick plinth.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '###########']
    # Seen from the plaza and Bishop Boulevard: the camera looks east at the loggia.
    return {'o': [o], 'p': p, 'v': 91, 'g': mark}
