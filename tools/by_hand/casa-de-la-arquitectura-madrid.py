"""Casa de la Arquitectura, Madrid: La Arqueria de Nuevos Ministerios, Paseo de la Castellana 67.

The museum (opened December 2023) occupies the Arqueria, the northern stretch of the long granite arcade that Secundino
Zuazo (with Eduardo Torroja) built from about 1933 to close the Nuevos Ministerios garden toward the Castellana. This
stretch was glazed as an exhibition hall in 1983 and refurbished by Frade Arquitectos, 2019 to 2023. Only this wing is
drawn: the open arcade that runs on south from it, and the ministry blocks behind the garden, are not part of it.

Sources: OpenStreetMap's outline of the wing (way 1039155034, "La Arqueria de Nuevos Ministerios", still tagged as a
building site), kept exactly; photographs by Jose Manuel Ballester (Metalocus, Arquitectura Viva) and Madrid's tourist
office: the Castellana front from the south, a single tall storey of round granite arches glazed in dark frames, a plain
band and cornice above, a flat roof; inside, one long hall with arches on both long sides, and vaulted rooms below
ground, which are not drawn. Published: about 2,800 m2 on three floors (Metalocus). Estimated from the photographs: the
arch zone to 6.8 m, the cornice at 9 m, piers about 2 m wide, 20 bays of about 6.3 m over the wing's 127 m.

`t` runs along the wing from its south end (0, where the open arcade begins) to its north end (1, by the station
entrance); `s` runs across it from the garden side (0) to the Castellana side (1). The wing is about 11 m deep.
"""

# The mapped outline, south-west corner first: the west (garden) edge, then the east (Castellana) edge.
WEST = [(-3.6921717, 40.4437187), (-3.6920987, 40.4443618), (-3.6920858, 40.4444962), (-3.6920531, 40.4448554)]
EAST = [(-3.6920329, 40.4437128), (-3.6919286, 40.4447976), (-3.6919234, 40.4448513)]
NORTH_MID = (-3.6920036, 40.4448539)


def draw(h):
    import math
    k = math.cos(math.radians(40.4443)) * 111320

    def walk(line):
        """The polyline in metres, with the running length at each corner."""
        pts = [((x - line[0][0]) * k, (y - line[0][1]) * 111320) for x, y in line]
        run = [0.0]
        for a, b in zip(pts, pts[1:]):
            run.append(run[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        return pts, run

    west, east = walk(WEST), walk(EAST)
    e0 = ((EAST[0][0] - WEST[0][0]) * k, (EAST[0][1] - WEST[0][1]) * 111320)

    def along(line, t):
        pts, run = line
        d = t * run[-1]
        for i in range(1, len(pts)):
            if d <= run[i] or i == len(pts) - 1:
                f = (d - run[i - 1]) / max(run[i] - run[i - 1], 1e-9)
                return (pts[i - 1][0] + f * (pts[i][0] - pts[i - 1][0]), pts[i - 1][1] + f * (pts[i][1] - pts[i - 1][1]))

    def at(t, s):
        w = along(west, t)
        e = along(east, t)
        e = (e[0] + e0[0], e[1] + e0[1])
        x, y = w[0] + s * (e[0] - w[0]), w[1] + s * (e[1] - w[1])
        return [round(WEST[0][0] + x / k, 7), round(WEST[0][1] + y / 111320, 7)]

    def block(t0, t1, s0=0.0, s1=1.0, steps=1):
        """A piece of the wing between two places along it, following the slight bend of its garden side."""
        ts = [t0 + (t1 - t0) * i / steps for i in range(steps + 1)]
        r = [at(t, s0) for t in ts] + [at(t, s1) for t in reversed(ts)]
        return r + [r[0]]

    part = h.part
    p = []
    wing_len = west[1][-1]
    inset = 0.6 / 11.0                 # the glazing stands 0.6 m back from the face of the piers
    dt = 2.0 / wing_len                # a pier is about 2 m wide
    # The piers: twenty bays, a pier at each end and between each pair of arches; between them the glazed arches,
    # set back from the piers' faces.
    bays = 20
    piers = []
    for i in range(bays + 1):
        c = i / bays
        t0, t1 = max(0.0, c - dt / 2), min(1.0, c + dt / 2)
        if i == 0:
            t0, t1 = 0.0, dt
        if i == bays:
            t0, t1 = 1 - dt, 1.0
        piers.append((t0, t1))
        p.append(part(block(t0, t1), 0.8, 6.8))
    for (_, a), (b, _) in zip(piers, piers[1:]):
        p.append(part(block(a, b, inset, 1 - inset), 0.8, 6.8))
    # The granite plinth along both faces, the band over the arches and the cornice that caps it, under a flat roof;
    # each in four lengths, as the wing bends slightly on its garden side.
    for j in range(4):
        t0, t1 = j / 4, (j + 1) / 4
        p.append(part(block(t0, t1), 0, 0.8))
        p.append(part(block(t0, t1), 6.8, 8.6))
        p.append(part(block(t0, t1, -0.03, 1.03), 8.6, 9.0))

    outline = [list(c) for c in WEST] + [list(NORTH_MID)] + [list(c) for c in reversed(EAST)]
    outline.append(outline[0])
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Castellana, a little from the south, as in the photographs of the arcade.
    return {'o': [outline], 'p': p, 'v': 290, 'g': mark}
