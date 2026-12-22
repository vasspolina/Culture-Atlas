"""Van Schijndel House (Van Schijndelhuis), Pieterskerkhof 8, Utrecht (Mart van Schijndel, built 1992, finished 1993;
Rietveld Prize 1995, municipal monument 1999).

The house stands in a courtyard behind the Pieterskerkhof, inside the old walls of the Stichtse Glashandel's business
hall, behind J.F. Berghoef's 1939 gatehouse on the street (which Van Schijndel turned into four apartments). The
record stands for the house, so only the house is drawn; the gatehouse (OpenStreetMap way 262779269, also named
"Van Schijndelhuis" there) is not. The house is a narrow two-storey front house, a slightly lower rear house, and
between them a triangular double-height living hall with glass walls onto two open triangular patios, one east, one
west. The hall's roof steps down from the front house to the rear house in three large steps.

Sources: OpenStreetMap way 262779557 ("house", BAG 0344100000021922, start 1995, Wikidata Q55065653), the footprint
of the house: a front bar, a wedge and a rear bar, with the two patios as the open triangles between them; DUIC
("Van Schijndelhuis: verscholen droomhuis vol vernuft", 2016) for the parts and the three roof steps; The Spaces (5
March 2026) for the double-height living space, about 6 m high; photographs seen: patio views of the hall's glass
walls with their stepped top (Imre Csany/DAPh, Theo Baart, via Wallpaper and DUIC) and interior views (DSTRCT, via The
Spaces). No aerial photograph or elevation drawing was seen.
Published: the plan and the hall's height of about 6 m. Estimated: every roof height (front house 7.5 m, the hall's
steps 7.0, 6.6 and 6.2 m, rear house 5.8 m). The footprint is taken whole from OpenStreetMap; the cuts between front
house, hall and rear house follow its straight edges.

Frame: h.site(68) at the house's north-west corner (52.0909268, 5.125123): `along` runs ENE with the front house,
`out` runs SSE towards the rear house, in metres.
"""

# OpenStreetMap way 262779557, [lon, lat], in its own order (not closed).
W = [(5.1252062, 52.0909477), (5.1252697, 52.0909636), (5.1253025, 52.0909718), (5.1253383, 52.0909425),
     (5.1253028, 52.0909338), (5.1253058, 52.0908782), (5.125376, 52.0909118), (5.1254104, 52.0908836),
     (5.1252533, 52.0908091), (5.1252126, 52.0907898), (5.1251896, 52.0908249), (5.1252678, 52.0908613),
     (5.1251803, 52.0909056), (5.125142, 52.0908978), (5.125123, 52.0909268)]

FRONT = [14, 0, 1, 2, 3, 4, 12, 13]     # narrow two-storey front house
HALL = [12, 4, 5, 11]                   # triangular-ish double-height living hall between the patios
REAR = [11, 5, 6, 7, 8, 9, 10]          # rear house

def draw(h):
    s = h.site(68, 52.0909268, 5.125123)
    loc = [s.of(list(p)) for p in W]
    lonlat = [[round(p[0], 7), round(p[1], 7)] for p in W]

    def ring(ix):
        r = [lonlat[i] for i in ix]
        return r + [r[0]]

    parts = [h.part(ring(FRONT), 0, 7.5), h.part(ring(REAR), 0, 5.8)]

    # The hall in three strips stepping down from the front house to the rear house.
    a0, a1 = loc[12], loc[4]
    da, do = a1[0] - a0[0], a1[1] - a0[1]
    n = (da * da + do * do) ** 0.5
    ux, uy = -do / n, da / n                 # square to the front edge, pointing to the rear house
    if ux * (loc[5][0] - a0[0]) + uy * (loc[5][1] - a0[1]) < 0:
        ux, uy = -ux, -uy
    def dist(p):
        return ux * (p[0] - a0[0]) + uy * (p[1] - a0[1])
    hall = [loc[i] for i in HALL]
    depth = max(dist(p) for p in hall)
    for k, top in enumerate((7.0, 6.6, 6.2)):
        lo, hi = depth * k / 3, depth * (k + 1) / 3
        poly = [(p[0], p[1], dist(p)) for p in hall]
        def half(p, f):
            out = []
            for i in range(len(p)):
                a, b = p[i], p[(i + 1) % len(p)]
                fa, fb = f(a), f(b)
                if fa >= 0:
                    out.append(a)
                if (fa >= 0) != (fb >= 0):
                    t = fa / (fa - fb)
                    out.append(tuple(a[j] + (b[j] - a[j]) * t for j in range(3)))
            return out
        piece = half(half(poly, lambda q: q[2] - lo + 1e-9), lambda q: hi - q[2] + 1e-9)
        if len(piece) >= 3:
            parts.append(h.part(s.ring([(p[0], p[1]) for p in piece]), 0, top))

    return {
        'o': [ring(list(range(15)))],
        'p': parts,
        'v': 40,
        'g': [
            '......#####',
            '....###...#',
            '..###.....#',
            '###.......#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
