"""Museion, Piazza Piero Siena 1, Bolzano (Krüger Schuberth Vandreike, opened 2008).

A long aluminium-clad box on the east bank of the Talvera, its two ends glazed and bowed inwards: the west end looks
over the river meadows to the two KSV footbridges, the east end (the entrance) faces the old town. Published: 54 m long,
23 m wide, 25 m high (Wikipedia, Structurae; one page gives 27 m). Sources: those figures, descriptions of the concave
glass ends (inexhibit, Dezeen), the OpenStreetMap footprint (way 112588888, named Museion, 42 x 24 m) and Esri aerial
imagery, which shows the white roof about 54 m east-west and 24 m north-south, centred on the mapped outline. So the
mapped outline is right in width and place but some 12 m short; the box here is the mapped one lengthened 6 m at each
end. Estimated: the depth of the aluminium frame that runs past the glass (1 m walls, 1 m roof slab), the 2 m bow of
the glass ends, the parapet. The atelier house to the north-west and the bridges are not drawn.
`along` runs east, from the river end to the city end, from the middle of the mapped outline; `out` runs south.
"""


def draw(h):
    s = h.site(90, 46.497333, 11.348356)
    part = h.part
    L, W, H = 27.0, 12.0, 25.0      # half length, half width, height
    gl = 2.0                         # depth of the bowed glass ends
    p = []
    # The solid middle of the box, between the glass ends.
    p.append(part(s.box(-L + gl, L - gl, -W, W), 0, H))
    for e in (-1, 1):
        a0, a1 = sorted((e * (L - gl), e * L))
        # The aluminium frame running past the glass: the two long walls, the roof slab and a low plinth.
        p.append(part(s.box(a0, a1, -W, -W + 1.0), 0, H))
        p.append(part(s.box(a0, a1, W - 1.0, W), 0, H))
        p.append(part(s.box(a0, a1, -W, W), H - 1.2, H))
        p.append(part(s.box(a0, a1, -W, W), 0, 0.4))
        # The glass end, bowed inwards: flush with the frame at its edges, 2 m back at the middle.
        n = 12
        edge = [(e * (L - gl), -W + 1.0)]
        for i in range(n + 1):
            o = -W + 1.0 + (2 * W - 2.0) * i / n
            t = (o / (W - 1.0)) ** 2                  # 0 in the middle, 1 at the edges
            edge.append((e * (L - gl * (1 - t) - 0.3 * t), o))
        edge.append((e * (L - gl), W - 1.0))
        p.append(part(s.ring(edge), 0.4, H - 1.2))
    # The parapet and roof plant, set in from the edges.
    p.append(part(s.box(-L + 4, L - 4, -W + 3, W - 3), H, H + 1.0))
    o = s.box(-L, L, -W, W)
    mark = [
        "###########",
        "#.........#",
        "#.#######.#",
        "#.........#",
        "#.#######.#",
        "#.........#",
        "#.#######.#",
        "#.........#",
        "###########",
    ]
    return {'o': [o], 'p': p, 'v': 75, 'g': mark}
