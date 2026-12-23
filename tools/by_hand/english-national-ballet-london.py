"""English National Ballet, London City Island (Glenn Howells Architects, 2014 to 2019; opened September 2019). The
company's headquarters and the home of the English National Ballet School, who use the top floors; by the
organisation rule it is drawn as the building it occupies, which the company and its school hold whole.

OpenStreetMap maps it as one block (way 660934090, named English National Ballet, 41 Hopewell Square, 4 levels); its
outline matches the architects' location plan (a wide north end on the square, a tail running south along the
party wall of the apartment block to the east) and is kept. Sources: the architects' drawings published by Metalocus
and ArchDaily (location plan, ground floor plan, a long section, north and west elevations), ArchDaily's photographs
by Hufton+Crow of the north and west fronts (a box of translucent white channel glass in three bands over a glazed
ground floor, big studio windows, the plant screen set back on the roof), and the published floor area, 8,635 m2.
No height is published. Heights are taken from the elevations, scaled by the apartment floors drawn beside the
north elevation and by the 93 m length of the west front: the main parapet about 24.6 m (ground floor 4.7 m, three
studio floors about 6.6 m each), the south end of the west front about 17.5 m for its last 19 m, the plant screen
about 29 m, over along 15 to 52 m.

`along` runs north-north-west up the building's long axis from its south tip (along 0) to the square (about 93);
`out` runs square to it, east-north-east, towards the apartment block. The frame is centred on the pin, which lies
inside the outline.
"""

OSM = [[0.0062681, 51.5130984], [0.006582, 51.5130117], [0.0066083, 51.5129356], [0.006694, 51.5127195],
       [0.0064338, 51.5122599], [0.0063044, 51.5122829], [0.0061054, 51.512853]]


def clip(pts, lo, hi):
    """The polygon pts (along, out) between along = lo and along = hi."""
    def cut(poly, keep, edge):
        res = []
        for i, p in enumerate(poly):
            q = poly[i - 1]
            if keep(p):
                if not keep(q):
                    res.append(edge(q, p))
                res.append(p)
            elif keep(q):
                res.append(edge(q, p))
        return res

    def at(a):
        return lambda q, p: (a, q[1] + (p[1] - q[1]) * (a - q[0]) / (p[0] - q[0]))
    return cut(cut(pts, lambda p: p[0] >= lo, at(lo)), lambda p: p[0] <= hi, at(hi))


def draw(h):
    s = h.site(348.0)
    part = h.part
    raw = [s.of(p) for p in OSM]
    a0 = min(a for a, o in raw)
    pts = [(a - a0, o) for a, o in raw]          # along 0 at the south tip
    top = max(a for a, o in pts)
    outline = [s.ring(pts)]

    def ring(lo, hi):
        return s.ring(clip(pts, lo, hi))

    north = top - 74.0                            # the 24.6 m block runs 74 m south from the square
    p = []
    # The tail at the south end, lower: 17.5 m.
    p.append(part(ring(0, north), 0, 17.5))
    # The glazed ground floor, set in a little under the glass bands, and the three bands above it.
    p.append(part(ring(north, top), 0, 4.7))
    for b, t in ((4.7, 11.3), (11.3, 17.9), (17.9, 24.6)):
        p.append(part(ring(north, top), b, t))
    # The plant screen, set back on the roof, along 15 to 52 m from the north front.
    lo, hi = top - 52.0, top - 15.0
    mid = [o for a, o in clip(pts, lo, hi)]
    o0, o1 = min(mid) + 6.0, max(mid) - 6.0
    p.append(part(s.box(lo, hi, o0, o1), 24.6, 28.9))
    # Its mark: the glass box on the square, three bands over the glazed ground floor, the studio window top right.
    mark = ['...........',
            '.#########.',
            '.#####...#.',
            '.#####...#.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    # Seen from Hopewell Square, looking south-south-west at the north front.
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
