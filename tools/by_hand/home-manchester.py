"""HOME, 2 Tony Wilson Place, First Street, Manchester: Mecanoo (Delft), built 2013 to 2015, opened April 2015.

A right-angled triangle in plan. The right angle is the south corner, rounded into a curved glass prow that faces
Tony Wilson Place, the square in front. The two short faces run from it: the south-east face (about 64 m) and the
south-west face (about 40 m). The long north face (about 69 m) runs beside the railway. The walls are dark glass with
irregularly spaced vertical blue fins, and the ground floor is glazed and set back under the overhang at the prow
(Mecanoo: a "large overhang" above the café terrace). Inside are a 500-seat theatre, a studio theatre, five cinemas
and a gallery (7,600 m2, published).

Sources: OpenStreetMap way 431832634 ("Home", arts_centre, 4 levels, wikidata Q16994217), whose outline is used here as
mapped. Its south corner faces the square (OSM way 1281855669, Tony Wilson Place). Mecanoo's project page and
ArchDaily give the triangular plan, the overhang, the area and the 4 m gallery on the ground floor. Photographs
seen: Wikimedia Commons "HOME LVE PR-2015" (the prow and south-east face from the square), "HOME LVE PR-2027"
(the prow close up), "HOME LVE PR-2035" (the square at night), "HOME on First Street" (geograph 5809971, the prow
from the south-east) and "The Home complex" (geograph 5538223).
No height is published. The heights here are estimates scaled from people in the photographs: a ground floor of about
5.5 m and the parapet at about 21 m, level all round. A dark plant or stage volume shows above the parapet behind the
glass in PR-2015; its 3.5 m height and its place near the middle of the plan are guesses.

Frame: origin at the rounded south corner; `along` runs north-north-west up the south-west face (bearing 332), `out`
runs east-north-east up the south-east face, into the building.
"""

ORIGIN = (53.4734090, -2.2468600)   # lat, lon, the rounded south corner

OUTLINE = [[-2.2471011, 53.4738199], [-2.2460635, 53.4737802], [-2.245996, 53.4737762], [-2.2459593, 53.4737671],
           [-2.2459367, 53.4737543], [-2.2459223, 53.4737391], [-2.2459178, 53.4737214], [-2.2459247, 53.4737018],
           [-2.2459442, 53.473681], [-2.2466344, 53.4734618], [-2.2467939, 53.4734117], [-2.246827, 53.4734078],
           [-2.2468613, 53.4734094], [-2.2468887, 53.4734155], [-2.2469131, 53.4734252], [-2.2470459, 53.4735712],
           [-2.247189, 53.4737314], [-2.2472008, 53.4737556], [-2.2471953, 53.4737755], [-2.2471829, 53.4737963],
           [-2.2471457, 53.4738135], [-2.2471011, 53.4738199]]


def clip(pts, f):
    """Keep the part of a polygon (list of (a, o)) where f(a, o) >= 0; f is linear."""
    out = []
    n = len(pts)
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        fp, fq = f(*p), f(*q)
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def draw(h):
    part = h.part
    s = h.site(332, *ORIGIN)
    plan = [s.of(p) for p in OUTLINE[:-1]]

    def cut(*fs):
        pts = plan
        for f in fs:
            pts = clip(pts, f)
        return s.ring(pts)

    p = []
    # Ground floor: full outline at the back, set back 2 m from both street faces near the prow (glazed, under the overhang).
    p.append(part(cut(lambda a, o: a + o - 35), 0, 5.5))
    p.append(part(cut(lambda a, o: 35 - (a + o), lambda a, o: a - 2, lambda a, o: o - 2), 0, 5.5))
    # The upper floors, the whole triangle, dark glass with fins, level parapet.
    p.append(part(cut(lambda a, o: a + o - 16), 5.5, 21.0))
    # The curved glass prow over the square, drawn as its own volume, the same height.
    p.append(part(cut(lambda a, o: 16 - (a + o)), 5.5, 21.0))
    # The dark volume showing above the parapet behind the glass (estimated).
    p.append(part(s.box(8, 20, 14, 30), 21.0, 24.5))
    # The mark: the rounded glass prow with its fins, the overhang and the glazed ground floor below.
    mark = ['...######..',
            '..#.#.#.##.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '..#.#.#.#..',
            '..#.#.#.#..']
    # Seen from Tony Wilson Place, south-west of the prow, looking north-east at it (as in PR-2015).
    return {'o': [OUTLINE], 'p': p, 'v': 35, 'g': mark}
