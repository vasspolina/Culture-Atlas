"""Towner Eastbourne, Devonshire Park, College Road (Rick Mather Architects, 2009).

From photographs of the north front on Carlisle Road and of the corner with College Road (e-architect, 2009 and 2011)
and Rick Mather's project texts: a concrete box of three gallery floors with the café and roof terrace on top, built
against the east end of the Congress Theatre. Its north front is a dark zinc panel over a glazed ground floor, set in
line with the theatre's glass front, with a full-height glass stair slot at the corner; the white rendered west flank
follows College Road, and its top edge sweeps down in a curve from the north corner towards the south (read here as the
roof falling the same way behind it), where the flank breaks into lower projecting blocks; a café box on the roof.
The footprint is OpenStreetMap's (way 822219093, "Towner Art Gallery"), about 36 m along Carlisle Road and 28 m deep,
its east side shared with the Congress Theatre and its south-west corner rounded. No height is published: the parapet
(17 m), the zinc panel's top (15.5 m), the fall of the curve to about 11 m, the café box (16 m) and the lower flank blocks (8.5 m) are
estimated from the photographs, scaled by people and the ground-floor glazing.
`along` runs east along Carlisle Road from the north-west corner; `out` runs south, into the park.
The record's pin is about 110 m north-west of the building, on Devonshire Park.
"""

RING = [[0.2826431, 50.7628903], [0.2827478, 50.7628937], [0.2827486, 50.7628801], [0.2831563, 50.762891],
        [0.2831759, 50.7626379], [0.282926, 50.7626281], [0.2829258, 50.76265], [0.2828724, 50.7626508],
        [0.2828397, 50.7626918], [0.2827945, 50.7627288], [0.282725, 50.7627705], [0.2826468, 50.7628134],
        [0.2826431, 50.7628903]]


def clip(poly, a0, a1, o0, o1):
    """The part of a polygon (along, out) inside a box."""
    def cut(pts, inside, inter):
        out = []
        for i, c in enumerate(pts):
            p = pts[i - 1]
            if inside(c):
                if not inside(p):
                    out.append(inter(p, c))
                out.append(c)
            elif inside(p):
                out.append(inter(p, c))
        return out
    def at_a(v):
        return lambda p, c: (v, p[1] + (c[1] - p[1]) * (v - p[0]) / (c[0] - p[0]))
    def at_o(v):
        return lambda p, c: (p[0] + (c[0] - p[0]) * (v - p[1]) / (c[1] - p[1]), v)
    pts = poly
    pts = cut(pts, lambda p: p[0] >= a0, at_a(a0)) if pts else pts
    pts = cut(pts, lambda p: p[0] <= a1, at_a(a1)) if pts else pts
    pts = cut(pts, lambda p: p[1] >= o0, at_o(o0)) if pts else pts
    pts = cut(pts, lambda p: p[1] <= o1, at_o(o1)) if pts else pts
    return pts


def draw(h):
    s = h.site(90, RING[0][1], RING[0][0])
    part = h.part
    plan = [s.of(p) for p in RING[:-1]]
    p = []

    def piece(a0, a1, o0, o1, base, top):
        q = clip(plan, a0, a1, o0, o1)
        if len(q) >= 3:
            p.append(part(s.ring(q), base, top))

    # The north range behind the zinc front, to the parapet, east of the white flank.
    piece(9, 40, -1, 9, 0, 17.0)
    # The zinc panel on the north front, standing a little proud of the glazed ground floor.
    p.append(part(s.box(13, 34, -0.6, 0.4), 5.0, 15.5))
    # The white west flank and the galleries behind it: the top falls in a curve from the north corner southwards,
    # the flank's line carried across the building.
    for o0, o1, top in ((0, 3, 17.0), (3, 6, 16.6), (6, 9, 15.9)):
        piece(-1, 9, o0, o1, 0, top)
    for o0, o1, top in ((9, 12, 14.9), (12, 15, 13.7), (15, 18, 12.4), (18, 30, 11.2)):
        piece(-1, 40, o0, o1, 0, top)
    # The lower blocks the flank breaks into at its south end, along College Road.
    piece(-1, 5, 13, 30, 0, 8.5)
    # The café on the lower roof, set back from the flank, opening to the terrace and the Downs.
    p.append(part(s.box(13, 24, 12, 21), 11.2, 16.0))
    # Its mark: the north front, the flank's falling curve at left, the stair slot, the dark zinc panel.
    mark = ['....#######',
            '..##.######',
            '.###.######',
            '####.######',
            '####.######',
            '####.######',
            '####.######',
            '####.......',
            '####.##..##',
            '####.##..##',
            '###########']
    # Seen from the corner of Carlisle Road and College Road: the camera looks south-east at the flank and front.
    return {'o': [RING], 'p': p, 'v': 140, 'g': mark}
