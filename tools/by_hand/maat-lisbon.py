"""MAAT, Museu de Arte, Arquitetura e Tecnologia, Avenida de Brasília, Belém (AL_A / Amanda Levete, opened 2016), with the
Central Tejo power station beside it to the west (1908 to the 1940s; the museum's other building).

Sources: OpenStreetMap's outline of the new building (multipolygon 11381632, outer way 446717674, which gives the low
curving roof as it covers the ground: a body about 60 m deep, a narrow tail running east to the prow, and a thin curved
lip running west down to the promenade) and of Central Tejo (way 522306708 and its building:parts 245064561/62/65/68/69);
Wikimedia Commons photographs from the river ("Building of the Museum of Art, Architecture and Technology in Lisbon,
20250604 2006 9600.jpg", "Exterior of Museu da Electricidade 66.jpg"), along the promenade ("MAAT building
(29881354613).jpg", "MAAT Kunsthalle Av. Brasília Lisboa Portugal.JPG", "Vista do Maat Lisboa 01.jpg") and from the
landward square ("Exterior of Museu da Electricidade 16.jpg"). Published: the galleries are sunk about 6 m below grade
to keep the building low; the high-pressure boilers inside Central Tejo are about 30 m tall. Estimated from people and
storeys in the photographs: the MAAT roof rises from the promenade at its west end to about 14 m at the walkable deck
over the prow at its east end, where the roof overhangs the entrance; Central Tejo's high-pressure hall about 30 m with a
grey monitor to 33 m and four stacks to 42 to 45 m, the low-pressure naves about 22 m, the machine hall 17 m, the
east block 11 m.

`along` runs east along the river (bearing 95, the line of the building's landward edge); `out` runs to its right,
toward the Tagus (south). The frame's origin is the pin, which stands on the MAAT roof near the middle of the building.
"""
import math

# MAAT's roof as OpenStreetMap outlines it, in metres east and north of the pin.
MAAT = [(-78.9, -35.1), (-74.6, -33.6), (-70.5, -32.0), (-66.8, -30.3), (-63.8, -28.4), (-61.6, -26.8), (-59.3, -24.4),
        (-57.2, -21.8), (-55.7, -19.3), (-54.9, -17.4), (-54.2, -14.5), (-53.8, -11.4), (-53.8, -9.9), (-54.0, -7.9),
        (-54.4, -5.9), (-55.2, -3.2), (-56.2, -0.9), (-57.2, 0.9), (-58.9, 3.1), (-61.7, 6.0), (-64.7, 8.4), (-67.7, 10.6),
        (-70.7, 12.5), (-73.7, 14.2), (-77.1, 15.9), (-82.4, 17.9), (-87.4, 19.4), (-91.4, 20.2), (-97.1, 20.9),
        (-102.1, 21.1), (-102.6, 28.6), (-53.3, 33.5), (-22.6, 36.6), (-7.9, 38.2), (6.3, 38.9), (17.4, 38.8),
        (28.0, 37.9), (35.4, 37.0), (42.8, 35.7), (50.2, 34.1), (59.2, 31.3), (67.2, 28.6), (73.9, 26.3), (80.2, 24.5),
        (85.6, 23.3), (90.5, 22.5), (95.5, 21.9), (100.5, 21.5), (101.6, 17.8), (102.8, 14.0), (103.7, 11.0), (98.8, 10.3),
        (93.0, 9.6), (87.7, 8.8), (82.5, 7.8), (75.5, 6.3), (68.8, 4.7), (64.6, 3.4), (61.3, 2.2), (58.3, 0.9),
        (55.2, -0.9), (52.0, -3.0), (49.3, -5.2), (45.0, -9.3), (40.4, -13.8), (37.5, -16.2), (34.8, -18.1), (32.3, -19.4),
        (29.2, -20.5), (25.9, -21.3), (23.0, -21.8), (19.6, -22.0), (15.7, -22.2), (12.1, -22.2), (2.8, -21.6),
        (-6.7, -20.9), (-13.5, -20.7), (-20.0, -20.8), (-24.9, -21.3), (-29.7, -22.0), (-35.4, -23.0), (-41.5, -24.5),
        (-47.3, -26.3), (-54.9, -28.7), (-66.8, -32.9), (-76.3, -36.5), (-75.9, -37.9), (-78.0, -38.4)]
CUT = 12    # MAAT[CUT] is the point where the thin west lip meets the body
# Central Tejo, as OpenStreetMap outlines the whole and its parts.
TEJO = [(-206, 6), (-158, 9), (-125, 11), (-118, 11), (-118, 7), (-103, 8), (-103, 5), (-99, 6), (-99, 7), (-88, 8), (-87, -6),
        (-83, -6), (-83, -10), (-87, -10), (-85, -32), (-96, -32), (-96, -30), (-101, -30), (-101, -38), (-116, -39),
        (-116, -36), (-123, -36), (-122, -44), (-148, -45), (-155, -46), (-157, -14), (-205, -17)]
HIGH = [(-205, -17), (-206, 6), (-158, 9), (-157, -14)]                                         # high-pressure hall
LOW = [(-155, -46), (-148, -45), (-122, -44), (-123, -36), (-125, 11), (-158, 9), (-157, -14)]  # low-pressure naves
PASSAGE = [(-118, 11), (-125, 11), (-123, -36), (-116, -36), (-118, 7)]
MACHINE = [(-103, 8), (-118, 7), (-116, -36), (-116, -39), (-101, -38), (-101, -30), (-103, 5)]
EAST = [(-96, -32), (-85, -32), (-87, -10), (-83, -10), (-83, -6), (-87, -6), (-88, 8), (-99, 7), (-99, 6), (-103, 5),
        (-101, -30), (-96, -30)]


def clip(poly, f):
    """Sutherland-Hodgman: the piece of a polygon of (x, y) where f(x, y) >= 0 (f linear)."""
    out = []
    for i in range(len(poly)):
        a, b = poly[i - 1], poly[i]
        fa, fb = f(*a), f(*b)
        if fb >= 0:
            if fa < 0:
                t = fa / (fa - fb)
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            out.append(b)
        elif fa >= 0:
            t = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def roof_height(a):
    """The MAAT roof's height over the promenade at `along` a: up from the west lip to the deck over the prow."""
    pts = [(-110, 1.5), (-55, 5.0), (-20, 8.0), (20, 10.5), (55, 13.0), (80, 14.0), (110, 14.0)]
    for (a0, h0), (a1, h1) in zip(pts, pts[1:]):
        if a <= a1:
            return round(h0 + (h1 - h0) * (a - a0) / (a1 - a0), 1)
    return pts[-1][1]


def draw(h):
    s = h.site(95)
    part = h.part

    def ll(en):
        return [round(s.lon + en[0] / s.k, 6), round(s.lat + en[1] / 111320, 6)]

    def ring_en(pts):
        r = [ll(p) for p in pts]
        return r + [r[0]]

    def ring_ao(pts):
        return s.ring(pts)

    def ao(en):
        return s.of(ll(en))

    p = []
    # MAAT. The thin lip at the west end, where the roof comes down to the promenade beside the river.
    lip = MAAT[:CUT + 1] + MAAT[-5:]
    p.append(part(ring_en(lip), 0, 2.0))
    # The body and the tail, in strips across the building, each a little higher than the one west of it.
    body = [ao(q) for q in MAAT[CUT:-4]]
    edges = [-104, -90, -78, -66, -55, -42, -29, -16, -3, 10, 23, 36, 48, 60, 72, 84, 96, 105]
    for a0, a1 in zip(edges, edges[1:]):
        piece = clip(clip(body, lambda a, o: a - a0), lambda a, o: a1 - a)
        if len(piece) < 3:
            continue
        top = roof_height((a0 + a1) / 2)
        if a0 >= 60:
            # Under the prow: the roof overhangs the glazed entrance, so the ground storey stands back from the river
            # side and from the tip, and the roof floats over it from 6 m.
            omax = max(o for a, o in piece)
            low = clip(clip(piece, lambda a, o: (omax - 9) - o), lambda a, o: 92 - a)
            if len(low) >= 3:
                p.append(part(ring_ao(low), 0, 6.0))
            p.append(part(ring_ao(piece), 6.0, top))
        else:
            p.append(part(ring_ao(piece), 0, top))

    # Central Tejo. The high-pressure hall: brick to 30 m, the grey monitor along its roof, four stacks and a stair tower.
    p.append(part(ring_en(HIGH), 0, 30.0))
    cx, cy = sum(x for x, y in HIGH) / 4, sum(y for x, y in HIGH) / 4
    p.append(part(ring_en([(cx + (x - cx) * 0.92, cy + (y - cy) * 0.7) for x, y in HIGH]), 30.0, 33.0))
    for e, top in ((-194, 45.0), (-178, 42.0), (-167, 42.0), (-160, 42.0)):
        a, o = ao((e, 1.0))
        p.append(part(s.circle(a, o, 1.8, 16), 33.0, top))
    p.append(part(ring_en([(-165, -17.5), (-157, -17.0), (-157, -9.0), (-165, -9.5)]), 0, 35.0, 2.0, 'gabled'))
    # The low-pressure building: four gabled naves side by side, their gables to the river.
    for e0, e1 in ((-158, -150), (-150, -141.5), (-141.5, -133), (-133, -122)):
        piece = clip(clip(LOW, lambda x, y: x - e0), lambda x, y: e1 - x)
        if len(piece) >= 3:
            p.append(part(ring_en(piece), 0, 22.0, 4.0, 'gabled'))
    # The machine hall with its pediment to the river, the passage beside it and the lower block to the east.
    p.append(part(ring_en(PASSAGE), 0, 14.0))
    p.append(part(ring_en(MACHINE), 0, 17.0, 4.0, 'gabled'))
    p.append(part(ring_en(EAST), 0, 11.0))

    o = [ring_en(MAAT), ring_en(TEJO)]
    # The mark: MAAT from the river, the long low wave rising east to the prow, which floats over the entrance.
    mark = ['...........',
            '.......####',
            '....#######',
            '.#########.',
            '#######....',
            '#######....',
            '###########']
    # Seen from the Tagus: the camera looks north at the river front.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
