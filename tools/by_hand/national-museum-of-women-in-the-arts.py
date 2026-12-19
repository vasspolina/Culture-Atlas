"""National Museum of Women in the Arts: the former Masonic Temple, 1250 New York Avenue NW (Waddy B. Wood, 1903-08).

A six-storey Renaissance Revival block on the trapezoidal lot between New York Avenue (north, on the diagonal),
13th Street (west) and H Street (south). Sources: the view from across New York Avenue and 13th Street (Wikimedia
Commons, "NMWA DC Jul 2025 17.jpg"), Esri World Imagery of the roof, the Wikipedia articles on the museum and the
Masonic Temple, SAH Archipedia (six storeys, trapezoidal site) and Streets of Washington (a rusticated limestone first
storey "some 30 feet tall", a limestone cornice at the fifth floor, storeys above it). The footprint is OpenStreetMap's
DC GIS outline (way 48041485, 6 levels), which the roof in the imagery matches in size and shape. Published: six
storeys, the first about 9 m. Estimated from the photograph's proportions and the imagery: the rusticated base to
10.2 m, the brick shaft with its pilasters to 21 m, the cornice to 22.5 m, the attic set back about 2.5 m behind it to
26 m, its roof (a red-faced rim round a flat centre) to 27 m, the plant penthouse on the east end to 29.5 m.
The Elisabeth A. Kasser Wing (1997) is not drawn: it sits in the neighbouring property to the east, a narrow
separate building on New York Avenue that OpenStreetMap folds into the twelve-storey office block next door, not one
block with the temple.
`along` runs up New York Avenue (bearing 65.7) from the temple's corner at 13th Street; `out` runs away from the
avenue, into the block.
"""


# OpenStreetMap's outline (way 48041485), [lon, lat], clockwise from the east end on New York Avenue.
OUTLINE = [[-77.0289284, 38.9000918], [-77.0289224, 38.899937], [-77.0294079, 38.8999388], [-77.0294189, 38.8999439],
           [-77.029425, 38.8999538], [-77.0294266, 38.9000573], [-77.0294185, 38.9000715], [-77.0294082, 38.9000796],
           [-77.0289993, 38.9002233]]


def draw(h):
    s = h.site(65.7, 38.9000796, -77.0294082)     # the corner on New York Avenue at 13th Street
    part = h.part
    c = [s.of(q) for q in OUTLINE]                  # (along, out)

    def meet(p0, p1, q0, q1):
        """Where the line p0-p1 meets the line q0-q1."""
        r, t = (p1[0] - p0[0], p1[1] - p0[1]), (q1[0] - q0[0], q1[1] - q0[1])
        k = ((q0[0] - p0[0]) * t[1] - (q0[1] - p0[1]) * t[0]) / (r[0] * t[1] - r[1] * t[0])
        return (p0[0] + r[0] * k, p0[1] + r[1] * k)

    # The same block with its two rounded corners on 13th Street made square: east tip, H Street end, the two
    # 13th Street corners, the far end of the avenue front. The set-back storeys are drawn from this.
    sharp = [c[8], c[0], c[1], meet(c[1], c[2], c[4], c[5]), meet(c[4], c[5], c[7], c[8])]
    if sum(sharp[i][0] * sharp[i - 1][1] - sharp[i - 1][0] * sharp[i][1] for i in range(5)) < 0:
        sharp.reverse()                             # make the corners run so that the left of each side is inward

    def inset(d):
        """The square-cornered block moved d metres inward on every side (it is convex)."""
        lines = []
        for i in range(len(sharp)):
            (a0, o0), (a1, o1) = sharp[i], sharp[(i + 1) % len(sharp)]
            ln = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** 0.5
            na, no = (o0 - o1) / ln, (a1 - a0) / ln
            lines.append(((a0 - na * d, o0 - no * d), (a1 - na * d, o1 - no * d)))
        return s.ring([meet(*lines[i - 1], *lines[i]) for i in range(len(lines))])

    full = OUTLINE + [OUTLINE[0]]
    p = []
    # The rusticated limestone base: the tall first storey (the auditorium) and the band over it, to the balustrade.
    p.append(part(full, 0, 10.2))
    # The brick shaft with its pilasters and columns, a little behind the base's face.
    p.append(part(inset(0.5), 10.2, 21.0))
    # The frieze and the projecting cornice at the fifth floor.
    p.append(part(full, 21.0, 22.5))
    # The attic storey set back behind the cornice, and its roof: a red rim round a flat centre.
    p.append(part(inset(2.5), 22.5, 26.0))
    p.append(part(inset(4.0), 26.0, 27.0))
    # The plant penthouse on the east tip of the roof, seen over the attic in the photographs.
    p.append(part(s.ring([(30.0, 4.0), (35.0, 4.0), (35.0, 14.0), (32.0, 19.0), (30.0, 19.0)]), 27.0, 29.5))

    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across New York Avenue at 13th Street, as in the photographs: the camera looks southeast at the corner,
    # the long avenue front on the left and the columned 13th Street end on the right.
    return {'o': [[list(c) for c in OUTLINE] + [list(OUTLINE[0])]], 'p': p, 'v': 135, 'g': mark}
