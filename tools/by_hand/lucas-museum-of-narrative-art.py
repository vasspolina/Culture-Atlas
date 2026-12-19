"""Lucas Museum of Narrative Art, One Lucas Plaza, Exposition Park, Los Angeles (MAD Architects, Ma Yansong, with
Stantec; built 2018 to 2025, opened 22 September 2026).

OpenStreetMap outlines the building well (relation 21400392, "Lucas Museum of Narrative Art": a figure of eight about
221 m north to south and 80 m across, with a round opening at its waist) but gives it no height. The published size
is 720 ft by 270 ft with the roof form reaching 108 ft (33 m; 115 ft in another listing), five levels, and a span of
185 ft (56 m) over the public plaza under the waist. The rest is read from photographs: the long east side seen from
the Exposition Park lawn (Wikimedia Commons, "Lucas Museum of Narrative Art (2026).jpg"), the south end under
construction ("Lucas Museum of Narrative Art aug 2023.jpg"), and Esri World Imagery from above. They show a smooth
white body floating over a glazed, set-back ground floor; an arch under the waist where the plaza passes through, with
a round light well and its drum in the roof above; and on each lobe a green mound, the north one longer and higher,
inside a white rim that rises at the north end. Estimated from the photographs: the soffit at 8 m, the arch at 13 m,
the white body to 21 to 23 m (26 m at the north end), the mounds to 29 m (south) and 34 m (north). The landscaped
decks that OpenStreetMap maps around the building (one level, the park to the south and terraces to the north) are
left out: from above and from the lawn they read as ground, not building.
`along` runs north up Vermont Avenue from the pin; `out` runs east, toward the park. The south lobe ends at
along = -112, the waist with the light well is at along = -30, the north lobe ends at along = 109.
"""

# The ground the building covers, as OpenStreetMap outlines it, in metres (east, north) of the pin.
OUTLINE = [(-26.1, -32.5), (-28.0, -38.1), (-31.5, -42.3), (-36.3, -46.5), (-39.7, -51.3), (-41.3, -56.7), (-41.3, -58.8),
           (-41.1, -62.5), (-39.4, -70.0), (-30.6, -90.1), (-24.3, -100.3), (-20.7, -105.0), (-15.9, -108.5), (-10.6, -110.2),
           (-4.3, -111.6), (2.3, -111.6), (8.3, -110.5), (14.8, -108.2), (21.2, -105.1), (25.8, -101.9), (29.9, -98.0),
           (32.8, -94.9), (35.9, -88.6), (37.4, -82.9), (38.3, -78.7), (38.5, -70.2), (37.1, -62.0), (31.9, -47.3),
           (28.5, -37.0), (27.5, -28.7), (28.3, -18.8), (30.4, -8.4), (34.1, 5.7), (36.0, 18.3), (35.5, 26.3), (32.2, 42.2),
           (24.2, 63.3), (14.1, 89.5), (8.7, 100.2), (4.5, 104.9), (-0.5, 107.9), (-7.0, 109.2), (-13.4, 108.4),
           (-18.1, 106.1), (-24.1, 99.6), (-28.8, 92.5), (-33.0, 80.2), (-35.3, 67.0), (-38.1, 50.0), (-39.7, 38.8),
           (-39.3, 23.9), (-36.3, 10.1), (-30.5, -5.7), (-27.6, -15.0), (-26.7, -18.0), (-26.1, -25.4)]
# The light well through the waist, over the plaza.
WELL = [(3.5, -32.9), (4.8, -30.4), (4.0, -27.6), (1.8, -25.9), (-0.6, -25.3), (-3.1, -25.8), (-5.4, -27.1), (-6.4, -29.6),
        (-5.6, -32.3), (-3.6, -33.8), (-1.2, -34.3), (1.1, -34.2)]


def clip(poly, a0, a1):
    """The piece of a ring of (along, out) points between along = a0 and along = a1."""
    def cut(pts, keep, edge):
        res = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if keep(p):
                if not keep(q):
                    res.append(edge(q, p))
                res.append(p)
            elif keep(q):
                res.append(edge(q, p))
        return res

    def at(a):
        return lambda q, p: (a, q[1] + (p[1] - q[1]) * (a - q[0]) / (p[0] - q[0]))
    pts = cut(poly, lambda p: p[0] >= a0, at(a0))
    return cut(pts, lambda p: p[0] <= a1, at(a1))


def shrink(pts, f, df=0.0):
    """The ring drawn in toward its middle: f across, and the ends pulled in by df metres."""
    ca = sum(p[0] for p in pts) / len(pts)
    co = sum(p[1] for p in pts) / len(pts)
    lo, hi = min(p[0] for p in pts), max(p[0] for p in pts)
    g = 1 - 2 * df / (hi - lo) if df else f
    return [(ca + (a - ca) * g, co + (o - co) * f) for a, o in pts]


def draw(h):
    s = h.site(0)
    part = h.part
    plan = [(n, e) for e, n in OUTLINE]
    well = [(n, e) for e, n in WELL]
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # The glazed ground floor under each lobe, set back under the floating body.
    add(shrink(clip(plan, -112, -60), 0.86, 5), 0, 8.0)
    add(shrink(clip(plan, 0, 109), 0.86, 5), 0, 8.0)
    # The body's underside, tucked in, then the full white body. Under the waist the soffit rises in steps to the arch.
    for a0, a1, base in ((-112, -60, 8.0), (-60, -50, 9.0), (-50, -42, 11.0), (-18, -10, 11.0), (-10, 0, 9.0), (0, 109, 8.0)):
        add(shrink(clip(plan, a0, a1), 0.93), base, base + 2.5)
        add(clip(plan, a0, a1), base + 2.5, 21.0 if a1 <= -42 else 23.0)
    # The waist over the plaza, with the light well through it, and the arch's crown at 13 m.
    waist = s.ring(clip(plan, -42, -18))
    p.append([[waist, s.ring(well)], 13.0, 22.0, 0, '', None, 0])
    p.append([[s.ring(shrink(clip(plan, -42, -18), 0.93)), s.ring(well)], 12.0, 13.0, 0, '', None, 0])
    # The drum round the light well, standing on the roof between the two mounds.
    p.append([[s.circle(-30, -0.8, 11.0), s.ring(well)], 22.0, 25.0, 0, '', None, 0])
    # The white rim rising at the north end.
    add(clip(plan, 55, 109), 23.0, 26.0)
    add(shrink(clip(plan, 80, 109), 0.94), 26.0, 27.5)
    # The green mounds inside the rim: the south one lower, the north one longer and higher.
    add(shrink(clip(plan, -108, -42), 0.86, 6), 21.0, 29.0, 8.0, 'dome')
    add(shrink(clip(plan, -16, 104), 0.84, 8), 23.0, 34.0, 11.0, 'dome')
    o = [[[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in ring] for ring in (OUTLINE, WELL)]
    # Its mark: the long white body with the arch under the waist and the two green mounds on top, as from the lawn.
    mark = ['...........',
            '......####.',
            '.###.######',
            '###########',
            '###########',
            '###########',
            '###...#####',
            '.#.....###.',
            '.#.....###.']
    # Seen from the Exposition Park lawn, as in the photographs: the camera looks west at the long east side.
    return {'o': [r + [r[0]] for r in o], 'p': p, 'v': 270, 'g': mark}
