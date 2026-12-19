"""Fenix, Paul Nijghkade 5, Katendrecht, Rotterdam: the Fenix II warehouse (Fenixloods II) with MAD's Tornado.

The warehouse is the western remnant of the San Francisco warehouse of the Holland America Line (C. N. van Goor,
1922-23, once 360 m long), damaged in 1944 and by fire in the early 1950s and rebuilt in 1954 as two sheds, Fenix I
(east, now under the loft apartments) and Fenix II. Bureau Polderman restored Fenix II as the museum; MAD (Ma Yansong,
commissioned 2018, with Powered by EGM) opened the middle of the roof for an atrium and set the Tornado in it, two
interlocking helical stairs of steel clad in polished stainless steel that climb out of the roof to a lookout. Opened
15 May 2025.

Sources: OpenStreetMap way 274362142 (name Fenix, the BAG outline: 173 m by 48.7 m) and the node of the Tornado
(tourism=artwork, Ma Yansong); an aerial photograph (Esri World Imagery) taken after the opening, which matches the
outline within about 2 m and shows the flat green roof with two rows of small skylights, the glazed slope along the
quay side only, a square stair or lift tower at each quay-side corner, and the Tornado's plan: an oval about 33 m by
44 m centred at along = -6, out = -8, with the oval lookout (about 18 m by 11 m) on its north-west side; Wikimedia
Commons photographs: "FENIX museum building, Katendrecht, Rotterdam.jpg" (the north front on the Rijnhaven quay, the
Tornado's loops over the roof), "Fenix loodsen Katendrecht Rotterdam 5.jpg" (the south front on Veerlaan, during the
works) and "Rails op Paul Nijghkade en Fenix II loods" (the quay front, the canopy and the glazed roof slope).
Published: the Tornado 30 m high (EGM, Wikipedia), a cantilever of 12 m (Dezeen) or up to 17 m (World Architects),
two storeys (Architectural Record), a green roof of 6,750 m2. Estimated from the photographs: ground floor to 5.5 m,
the quay-side canopy and gallery at 5-6 m, eaves on the quay side at 11 m, the glazed slope in two steps to the flat
roof at 13.5 m, the corner towers 15 m; the Tornado's loops are drawn as two stepped helices that widen from the
atrium to the oval seen from the air, with the lift core under the lookout at 30 m.

`along` runs east-south-east (bearing 97.3) along the quay front from the west end (along = -86.3) to the east end
(86.6); `out` runs south-south-west across the shed from the canopy edge on the Rijnhaven quay (out = -24.1) to the
Veerlaan front (24.6). The pin is on the building, 5 m from the Tornado's mapped point.
"""
import math


def draw(h):
    s = h.site(97.3, 51.9020903, 4.4843147)
    part = h.part
    a0, a1 = -86.3, 86.6          # west and east ends
    n0, n1 = -20.6, 24.6          # quay-side wall and Veerlaan front
    p = []
    # The shed: the ground floor; the canopy and gallery along the quay; the upper floor, with the glazed roof slope
    # facing the water in two steps up to the flat green roof.
    p.append(part(s.box(a0, a1, n0, n1), 0, 5.5))
    p.append(part(s.box(-78.0, a1, -24.1, n0), 5.0, 6.0))
    p.append(part(s.box(a0, a1, n0, n1), 5.5, 11.0))
    p.append(part(s.box(a0, a1, n0 + 2.0, n1), 11.0, 12.3))
    p.append(part(s.box(a0, a1, n0 + 4.0, n1), 12.3, 13.5))
    # The stair and lift towers at the two corners on the quay, a little above the roof.
    p.append(part(s.box(-79.5, -68.0, -24.6, -15.0), 0, 15.0))
    p.append(part(s.box(76.0, a1, -25.0, -16.0), 0, 15.0))
    # The Tornado: the atrium's skylight, the lift core and the oval lookout on it, and two stair helices that widen
    # as they climb, each in steps of 67.5 degrees, the second half a turn behind the first, leaning out to the quay.
    def band(ca, co, ra, ro, w, d0, d1, n=8):
        t = [math.radians(d0 + (d1 - d0) * i / n) for i in range(n + 1)]
        outer = [(ca + ra * math.cos(x), co + ro * math.sin(x)) for x in t]
        inner = [(ca + (ra - w) * math.cos(x), co + (ro - w) * math.sin(x)) for x in reversed(t)]
        return s.ring(outer + inner)
    p.append(part(band(-4.0, -3.0, 10.0, 12.0, 10.0, 0, 360, 24), 13.5, 15.0))
    p.append(part(s.circle(-14.0, -14.0, 2.6, 16), 13.5, 28.5))
    p.append(part(band(-14.0, -14.5, 9.0, 5.5, 5.5, 0, 360, 24), 28.5, 30.0))
    steps = 9
    for k in (0, 180):
        for i in range(steps):
            f = i / (steps - 1)
            z = 15.0 + 12.0 * f
            d0 = k + 67.5 * i
            p.append(part(band(-4.0 - 3.0 * f, -3.0 - 6.0 * f, 8.0 + 8.5 * f, 9.0 + 12.5 * f, 3.4, d0, d0 + 72), z, z + 2.0))
    # The ground the building covers: OpenStreetMap's outline.
    o = s.ring([(86.3, -14.1), (86.2, 4.7), (86.2, 24.5), (-77.6, 24.6), (-86.3, 24.6), (-86.3, 14.1), (-86.2, -20.6),
                (-78.0, -20.6), (-78.2, -24.1), (-1.1, -24.1), (86.7, -23.9), (86.9, -14.1)])
    # Its mark: the Tornado's loops over the long low shed, as seen from the quay.
    mark = ['...#####...',
            '.##.....##.',
            '#...###...#',
            '.###...###.',
            '...#...#...',
            '....#.#....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Rijnhaven quay, as in the photographs: the camera looks south-south-west at the north front.
    return {'o': [o], 'p': p, 'v': 187, 'g': mark}
