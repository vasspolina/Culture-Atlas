"""National Museum of Saudi Arabia, King Abdulaziz Historical Center, Riyadh (Moriyama & Teshima, Raymond Moriyama, 1999).

Sources: OpenStreetMap's multipolygon for the museum (relation 6196003: one outer ring, two inner courts), which matches
Esri World Imagery closely; that imagery for the inner divisions (the drum, the courts, the bridge, the raised roofs,
the arcade); the architects' archive photographs (an aerial from the northwest, the curved west wall from the square
and its south tip beside the canyon portal); AramcoWorld (May 1999) for the form: a long limestone crescent wall on
Murabba Square, a canyon-like passage behind it, flat-roofed gallery blocks round two courts, the cylindrical
Unification Drum rising from the flat roof, and a bridge of about 40 m between the two gallery wings.
No heights are published. Estimated from the photographs and the stone courses: the crescent wall rises from about
7 m at its north end to a sharp tip of about 17-18 m at the south; the entrance strip behind it 11 m; the arcade 8 m;
the gallery blocks 15 m with raised parts at 18 m; the drum (36 m across, measured on the imagery) to 22 m; the
northeast stair tower 22 m; the southern administration wing 12 m with a raised block at 16 m.
Two frames: `w` runs with the gallery blocks (along = 345.5 degrees, a little west of north; out = to its right,
east-northeast), and `n` is plain north/east, used for the crescent, the entrance strip and the arcade, which do not
follow the blocks' grid. Both are centred on the pin.
"""
import math


def draw(h):
    part = h.part
    w = h.site(345.5)
    n = h.site(0)

    def en(pts):
        return n.ring([(y, x) for x, y in pts])

    p = []
    # The crescent: the west face as OpenStreetMap maps it (east, north of the pin), from the south tip to the north end.
    face = [(-47.1, -11.0), (-46.6, 16.1), (-47.6, 29.3), (-48.6, 40.8), (-50.4, 55.0), (-53.0, 68.7), (-56.8, 82.4),
            (-61.4, 96.3), (-67.9, 111.1), (-75.8, 125.8), (-91.6, 151.2)]
    # Resample it: short pieces near the tip, where the top line climbs fast, longer ones to the north.
    cum = [0.0]
    for a, b in zip(face, face[1:]):
        cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))

    def at(d):
        for i in range(len(face) - 1):
            if d <= cum[i + 1] or i == len(face) - 2:
                t = (d - cum[i]) / (cum[i + 1] - cum[i])
                a, b = face[i], face[i + 1]
                return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    stops = [0, 3, 7, 12, 18, 26, 36] + list(range(48, int(cum[-1]), 14)) + [cum[-1]]
    pts = [at(d) for d in stops]
    inner = []
    for i, q in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        inner.append((q[0] + 3.2 * dy / L, q[1] - 3.2 * dx / L))   # 3.2 m into the building (to the east)
    for i in range(len(pts) - 1):
        d = (stops[i] + stops[i + 1]) / 2
        top = round(7.0 + 11.0 * math.exp(-d / 18.0), 1)
        p.append(part(en([pts[i], pts[i + 1], inner[i + 1], inner[i]]), 0, top))
    # Behind the canyon: the long entrance hall with its skylight, from the south portal to the north wing.
    p.append(part(en([(-45.5, 6.0), (-22.0, 7.0), (-22.0, 77.0), (-46.5, 77.0)]), 0, 11.0))
    # The arcade: a long colonnade from the southern wing up the west side of the galleries to the north wing.
    p.append(part(en([(-5.8, -159.2), (0.6, -159.0), (-15.0, 7.0), (-21.6, 7.1)]), 0, 8.0))
    p.append(part(en([(-22.0, 7.0), (-15.0, 7.0), (-15.0, 77.0), (-22.0, 77.0)]), 0, 8.0))
    # The south gallery wing round its court (court: along -27..7, out 21..37), its west side skewed to the arcade.
    p.append(part(w.ring([(45.4, -3.7), (39.3, 21.0), (-55.5, 21.0), (-53.1, -24.5)]), 0, 15.0))
    p.append(part(w.box(7.0, 38.5, 21.0, 37.0), 0, 15.0))
    p.append(part(w.box(-57.0, -27.0, 21.0, 37.0), 0, 15.0))
    p.append(part(w.box(-58.8, 7.0, 37.0, 66.8), 0, 15.0))
    p.append(part(w.box(7.0, 37.0, 36.0, 66.8), 0, 18.0))
    # The Unification Drum, 36 m across, standing out of the roof at the gallery wing's west side.
    p.append(part(w.circle(-25.3, -2.0, 18.2, 40), 0, 22.0))
    # Between the wings: a low link on the west and the glazed bridge of about 40 m across the open court to the east.
    p.append(part(w.box(39.0, 74.5, -5.0, 9.0), 0, 10.0))
    p.append(part(w.box(37.0, 74.5, 9.0, 19.5), 6.0, 11.0))
    # The north gallery wing round its court (along 109..124, out 4..26): a low west part, the raised band with the
    # skylights to the south, the east block and the stair tower at the northeast corner.
    p.append(part(w.box(74.0, 136.0, -31.0, 4.0), 0, 12.0))
    p.append(part(w.box(110.0, 136.0, 4.0, 80.0), 0, 15.0))
    p.append(part(w.box(74.0, 110.0, 4.0, 76.0), 0, 18.0))
    p.append(part(w.box(110.0, 124.0, 26.0, 78.0), 0, 15.0))
    p.append(part(w.box(117.0, 136.0, 58.0, 77.0), 0, 22.0))
    p.append(part(w.box(68.0, 81.6, 72.0, 83.0), 0, 15.0))
    # The southern wing on the street, with its raised block.
    p.append(part(w.box(-150.1, -121.5, -35.5, 66.0), 0, 12.0))
    p.append(part(w.box(-138.0, -122.0, 0.0, 40.0), 0, 16.0))
    # The ground the museum covers: OpenStreetMap's outer ring (east, north of the pin).
    outline = face + [(-86.3, 155.9), (-65.8, 123.3), (43.2, 151.9), (53.1, 98.0), (59.9, 99.8), (63.0, 86.3),
                      (52.5, 84.0), (51.5, 89.4), (0.1, 76.9), (9.5, 43.0), (55.8, 51.6), (63.0, 23.4), (61.6, 23.1),
                      (70.4, -12.6), (72.4, -12.2), (79.5, -40.2), (-10.4, -57.5), (-3.9, -125.7), (94.6, -101.8),
                      (100.5, -129.0), (53.7, -141.1), (3.2, -154.2), (2.8, -158.6), (-5.8, -159.2), (-21.6, 7.1),
                      (-42.5, 3.9), (-43.0, -3.4), (-43.3, -10.8)]
    # Its mark: the crescent wall seen from the square, low to the north, climbing to its tip at the south.
    mark = ['..........#',
            '.........##',
            '........###',
            '.......####',
            '......#####',
            '....#######',
            '..#########',
            '###########',
            '###########']
    # The crescent faces Murabba Square to the west; the camera looks east-northeast at it, the tip to the right.
    return {'o': [en(outline)], 'p': p, 'v': 75, 'g': mark}
