"""Holy Defense Garden Museum (Museum of the Islamic Revolution and Holy Defense), Taleghani Park, Abbas Abad, Tehran
(Jila Norouzi with Barsian Shaar Consulting Engineers; first prize in the 2005 competition, built 2006 to 2010).

The main building: one long, low hall laid along the foot of the three hills on the east side of the park and facing
the valley, lake and garden to the west. It is roofed by a chain of folded metal planes. Sources: the project page in
the Contemporary Architecture of Iran database (caoi.ir, Holy Defense Garden-Museum), whose photographs show the glazed
west front under the projecting folded roof edge, stepping in segments toward the mountains to the north, plus an
aerial view of the faceted roof. Its site plan shows the zigzag of folds and its section A-A shows the roof rising from
the low glazed front to a tall back wall set into the hill. Published there: site 21 ha, built area 40,000 m2 (part of it
underground). The heights are estimates scaled from the section and photographs: front eave about 10 m above the
valley-side ground, back wall about 18 m. The outline is OpenStreetMap's (way 199126547, "Holy defence museum"),
465 m long by 40 to 60 m deep, with its zigzag west edge. The folds are drawn as 13 segments, each stepping up in
three bands from front to back. The heights of alternate segments differ a little to show the folding. Left out: the
separate panorama dome 350 m to the southeast, the flag tower, the mosque and the garden.
`along` runs north along the hall from the pin; `out` runs east, into the hill.
"""

OUTLINE = [[51.4257116, 35.750913], [51.4261082, 35.7510419], [51.4261092, 35.7513291], [51.4260781, 35.7515194],
           [51.4260801, 35.7517548], [51.4260751, 35.7521772], [51.4260376, 35.7522872], [51.4260673, 35.7525343],
           [51.4260174, 35.7526255], [51.4260423, 35.7527736], [51.4259994, 35.7529719], [51.4260317, 35.7531758],
           [51.4259817, 35.7533597], [51.4260155, 35.7535251], [51.425977, 35.753716], [51.4259758, 35.754345],
           [51.4259301, 35.7546213], [51.4259389, 35.7547796], [51.4259057, 35.7549316], [51.4254128, 35.7551001],
           [51.4254679, 35.7548274], [51.4256068, 35.7545906], [51.425605, 35.7544636], [51.4254748, 35.7543106],
           [51.4255131, 35.754065], [51.4255262, 35.7538436], [51.4254594, 35.7537073], [51.4255476, 35.7535854],
           [51.4255923, 35.7533574], [51.4254778, 35.7531504], [51.4254076, 35.7529443], [51.4255392, 35.7527848],
           [51.4257098, 35.7526194], [51.4256859, 35.7524198], [51.4255948, 35.7522678], [51.4255315, 35.7519652],
           [51.4256263, 35.7516255], [51.4255982, 35.751519], [51.4256481, 35.7512319], [51.4255629, 35.7511077],
           [51.4257116, 35.750913]]


def clip(poly, axis, value, keep_above):
    """Sutherland-Hodgman: the part of a closed polygon (list of (along, out)) on one side of a line."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ina = (a[axis] >= value) == keep_above
        inb = (b[axis] >= value) == keep_above
        if ina:
            out.append(a)
        if ina != inb:
            t = (value - a[axis]) / (b[axis] - a[axis])
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def draw(h):
    s = h.site(0, 35.7529, 51.4257)
    part = h.part
    poly = [s.of(p) for p in OUTLINE[:-1]]
    a_min, a_max = min(p[0] for p in poly), max(p[0] for p in poly)
    n_seg = 13
    step = (a_max - a_min) / n_seg
    p = []
    for i in range(n_seg):
        a0, a1 = a_min + i * step, a_min + (i + 1) * step
        band = clip(clip(poly, 0, a0, True), 0, a1, False)
        if len(band) < 3:
            continue
        o0, o1 = min(q[1] for q in band), max(q[1] for q in band)
        lift = 1.5 if i % 2 else 0.0
        # Front to back: low glazed front under the roof edge, middle, tall back against the hill.
        for j, top in enumerate((10.0, 14.0, 18.0)):
            lo, hi = o0 + (o1 - o0) * j / 3, o0 + (o1 - o0) * (j + 1) / 3
            piece = clip(clip(band, 1, lo, True), 1, hi, False)
            if len(piece) >= 3:
                p.append(part(s.ring(piece), 0, top + lift))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 80,
        'g': [
            '...........',
            '...........',
            '...........',
            '........###',
            '.....######',
            '..#########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '...........',
        ],
    }
