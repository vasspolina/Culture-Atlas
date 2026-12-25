"""Zentrum Paul Klee, Monument im Fruchtland 3, Bern (Renzo Piano Building Workshop with arb Architekten; 2002-2005).

Three steel-ribbed hills in a row along the A6 motorway, joined by a low glazed street along their west side. The roof of
each hill is an arch across the row, tallest over the glazed west front, and it runs down eastwards into the rising field.
At the west front the ribs stand free of the roof cladding and swing down to the ground, so that the three arches read as
one wave.

Sources, all measured: the outline is OpenStreetMap way 248205594 (named Zentrum Paul Klee), which follows the clad roofs
in swisstopo's SWISSIMAGE aerial to about a metre and is kept. The roof heights are swisstopo's laser surface model
swissSURFACE3D (2023, 0.5 m), read every 6 m along and 6 to 12 m out. The laser puts the three crests 16.8, 14.3 and 12.1 m
over the ground at the west front, rib tops included; the Fondazione Renzo Piano publishes 16.32 m for the north hill,
which is used here. The street's roof is 4.6 m. The free ribs' places are read from the aerial. Commons photographs
confirm the shape: from the north-west ("Paul-klee-zentrum-ansicht-totale", "Zentrum Paul Klee Gesamtansicht Bern"), from
the motorway side ("Bern Zentrum Paul Klee DSC06135") and from the field to the east ("Paul Klee Zentrum 2018-08-11",
where only the low backs of the hills show over the crop).

The site is not level: the field behind stands about 5 m higher than the ground at the west front. The map's ground is
flat, so each height here is over a plane that rises evenly from 575.3 m at out = -30 to 580.3 m at out = 30, which is
the ground between the hills to within about 2 m. Estimated: the curve of the free ribs between the roof edge and their
feet (the laser catches them only in places). Left out: the free ribs along the sides and the east end, and the sunken
yard in front of the north hill.

`along` runs up the row from the south hill to the north (bearing 352); `out` runs east, away from the motorway and
the main facade (at out = -36 to -41) into the field.
"""
import math

# The roofs' height over the ground, in metres: a row for each `out` in OUT, a column every 6 m along from the first.
OUT = [-35, -23, -11, 1, 13, 25, 31]
NORTH = (28, [[4.8, 10.1, 13.8, 15.6, 15.8, 14.2, 11.0, 7.2, 3.9, 0.6],
              [4.0, 8.2, 11.3, 13.0, 13.4, 12.4, 10.3, 7.1, 4.1, 1.1],
              [2.6, 5.9, 8.5, 10.1, 10.6, 10.1, 8.6, 6.2, 3.7, 1.1],
              [1.1, 4.0, 6.1, 7.5, 8.1, 7.9, 6.8, 5.1, 3.3, 1.5],
              [0.4, 2.3, 4.1, 5.1, 5.6, 5.6, 5.0, 3.9, 2.5, 1.2],
              [0.0, 0.9, 2.1, 3.1, 3.4, 3.4, 3.1, 2.5, 1.6, 0.7],
              [0.0, 0.5, 1.5, 2.0, 2.7, 2.8, 2.6, 1.7, 1.1, 0.6]])
MIDDLE = (-30, [[3.7, 7.8, 11.9, 13.8, 13.4, 10.8, 6.9, 2.5],
                [3.5, 7.0, 10.3, 11.7, 11.3, 9.1, 5.5, 1.7],
                [3.4, 6.0, 8.4, 9.5, 9.1, 7.3, 4.1, 0.9],
                [2.9, 4.8, 6.6, 7.3, 7.0, 5.6, 3.1, 0.7],
                [1.8, 3.4, 4.8, 5.4, 5.1, 4.0, 2.2, 0.4],
                [1.3, 2.3, 3.2, 3.6, 3.4, 2.4, 1.0, 0.0],
                [1.0, 1.8, 2.6, 2.9, 2.6, 1.9, 0.4, 0.0]])
SOUTH = (-75, [[0.8, 5.7, 9.9, 11.1, 9.5, 5.6],
               [2.8, 6.1, 8.8, 9.2, 7.3, 3.6],
               [3.4, 5.5, 7.1, 7.0, 5.1, 1.9],
               [3.2, 4.5, 5.5, 5.0, 3.2, 0.8],
               [2.9, 3.4, 3.8, 3.3, 1.6, 0.1],
               [2.1, 2.4, 2.5, 2.0, 1.0, 0.3],
               [1.0, 1.5, 1.7, 1.3, 0.6, 0.0]])
# The four free ribs at each foot of each arch, the front one first: (along, out) at the roof's edge and at the ground, and
# the height at the roof's edge.
RIBS = [
    [((67.5, -39.5), (83.5, -42.2), 9.4), ((69.6, -37.7), (84.6, -39.8), 8.4),
     ((72.1, -36.2), (84.7, -37.4), 6.7), ((75.3, -33.9), (84.7, -34.8), 5.1)],
    [((34.1, -37.3), (18.1, -38.2), 11.4), ((33.5, -35.6), (17.1, -36.1), 11.0),
     ((32.5, -33.0), (20.0, -33.0), 9.6), ((30.5, -30.7), (20.7, -30.5), 8.0)],
    [((3.1, -35.0), (14.2, -38.0), 9.3), ((4.9, -32.9), (13.7, -35.7), 7.9),
     ((6.2, -31.6), (13.5, -33.3), 6.6), ((7.5, -29.9), (13.2, -31.4), 5.2)],
    [((-21.4, -37.0), (-36.2, -39.5), 11.0), ((-22.2, -34.7), (-36.5, -36.9), 10.2),
     ((-23.5, -32.5), (-37.0, -33.9), 9.1), ((-25.9, -30.0), (-37.4, -30.9), 7.3)],
    [((-48.9, -38.8), (-36.2, -39.5), 9.4), ((-47.9, -36.7), (-36.5, -36.9), 8.9),
     ((-46.5, -34.7), (-37.0, -33.9), 7.1), ((-45.2, -32.6), (-37.4, -30.9), 5.8)],
    [((-65.3, -41.2), (-73.8, -44.0), 9.5), ((-66.5, -39.3), (-74.3, -41.7), 8.8),
     ((-68.1, -37.0), (-74.8, -39.2), 7.5), ((-69.4, -34.7), (-75.2, -36.7), 6.4)],
]


def draw(h):
    s = h.site(352)
    part = h.part
    # OpenStreetMap's outline (way 248205594), as (along, out) in this frame.
    ring = [(-47.9, -39.2), (-46.7, -37.0), (-46.0, -34.6), (-45.4, -32.3), (-44.9, -30.4), (-27.7, -28.8),
            (-26.6, -30.8), (-25.4, -32.9), (-24.1, -35.0), (-23.0, -37.1), (-9.2, -35.4), (3.6, -36.3), (4.4, -34.2),
            (5.5, -31.9), (6.4, -29.6), (7.6, -26.9), (18.5, -27.6), (28.6, -28.3), (29.5, -30.4), (30.6, -32.8),
            (31.6, -35.1), (32.5, -37.1), (52.1, -37.2), (68.7, -40.8), (70.3, -38.6), (71.5, -36.8), (73.0, -34.7),
            (74.3, -32.7), (74.6, -30.5), (75.3, -25.5), (75.9, -20.8), (76.6, -15.7), (77.3, -10.9), (77.9, -5.8),
            (78.3, -3.4), (77.9, -0.9), (77.1, 4.3), (76.3, 9.6), (75.5, 14.7), (74.6, 20.0), (73.8, 25.0),
            (73.3, 27.6), (41.6, 31.1), (39.9, 26.1), (38.3, 21.3), (36.7, 16.4), (35.0, 11.6), (33.3, 6.5),
            (31.6, 1.5), (30.8, -0.8), (30.4, -5.9), (30.0, -10.9), (29.6, -15.8), (29.1, -21.6), (7.7, -20.4),
            (8.0, -7.8), (8.2, -0.4), (8.2, 1.7), (7.1, 7.2), (6.1, 12.2), (5.0, 17.3), (4.0, 22.3), (2.9, 27.4),
            (1.8, 32.9), (-21.0, 32.4), (-22.4, 26.8), (-23.6, 21.8), (-24.8, 16.8), (-26.1, 11.5), (-27.4, 6.4),
            (-28.6, 1.4), (-28.9, -1.2), (-28.7, -6.2), (-28.5, -11.2), (-28.3, -16.1), (-28.0, -21.2), (-27.9, -24.0),
            (-45.3, -25.4), (-45.8, -20.5), (-46.3, -15.2), (-46.8, -10.3), (-47.0, -8.0), (-49.0, -3.2), (-51.0, 1.8),
            (-52.9, 6.6), (-54.9, 11.6), (-55.8, 16.3), (-56.4, 19.1), (-71.2, 17.3), (-72.1, 12.0), (-73.0, 6.7),
            (-73.8, 1.6), (-74.7, -3.8), (-74.2, -8.5), (-73.6, -13.6), (-73.0, -18.6), (-72.4, -23.6),
            (-71.8, -28.5), (-71.2, -33.5), (-69.5, -35.6), (-66.4, -39.5), (-64.7, -41.6), (-56.2, -40.0)]
    i = {pt: n for n, pt in enumerate(ring)}
    def cut(a, b):
        return ring[i[a]:i[b] + 1]
    north = cut((28.6, -28.3), (29.1, -21.6))
    middle = cut((7.7, -20.4), (-27.9, -24.0)) + cut((-27.7, -28.8), (7.6, -26.9))
    south = cut((-45.3, -25.4), (-56.2, -40.0)) + cut((-47.9, -39.2), (-44.9, -30.4))
    p = []
    # The glazed street along the west side, where it runs between the hills.
    street = 4.6
    p.append(part(s.ring([(7.6, -26.9), (18.5, -27.6), (28.6, -28.3), (29.1, -21.6), (7.7, -20.4)]), 0, street))
    p.append(part(s.ring([(-44.9, -30.4), (-27.7, -28.8), (-27.9, -24.0), (-45.3, -25.4)]), 0, street))

    def span(poly, o):
        """Where the line out = o crosses a hill's clad outline: (lowest along, highest along), or None."""
        xs = []
        for (a1, o1), (a2, o2) in zip(poly, poly[1:] + poly[:1]):
            if (o1 <= o < o2) or (o2 <= o < o1):
                xs.append(a1 + (a2 - a1) * (o - o1) / (o2 - o1))
        return (min(xs), max(xs)) if len(xs) >= 2 else None

    def hill(poly, table, top):
        """One hill: level slices of the measured roof, each cut to the clad outline."""
        first, rows = table

        def height(a, o):
            j = max(0, min(len(OUT) - 2, sum(o >= x for x in OUT) - 1))
            i = max(0, min(len(rows[0]) - 2, int((a - first) // 6)))
            f, g = max(0, min(1, (o - OUT[j]) / (OUT[j + 1] - OUT[j]))), max(0, min(1, (a - first) / 6 - i))
            return ((rows[j][i] * (1 - g) + rows[j][i + 1] * g) * (1 - f)
                    + (rows[j + 1][i] * (1 - g) + rows[j + 1][i + 1] * g) * f)
        west, east = min(q[1] for q in poly), max(q[1] for q in poly)
        n = round(top / 1.2)
        for k in range(n):
            z0, z1 = top * k / n, top * (k + 1) / n
            left, right = [], []
            for m in range(37):
                o = west + 0.2 + (east - west - 0.4) * m / 36
                sp = span(poly, o)
                if not sp:
                    continue
                inside = [a for a in (sp[0] + (sp[1] - sp[0]) * t / 60 for t in range(61))
                          if height(a, o) >= min(z0 + 0.6, top - 0.8)]
                if inside and inside[-1] - inside[0] >= 1:
                    left.append((inside[0], o))
                    right.append((inside[-1], o))
            if len(left) >= 2:
                p.append(part(s.ring(left + right[::-1]), round(z0, 2), round(z1, 2)))

    hill(north, NORTH, 16.32)       # auditorium, Creaviva, conference rooms
    hill(middle, MIDDLE, 14.3)      # the collection's galleries
    hill(south, SOUTH, 12.1)        # research and offices

    # The free ribs: thin sloping pieces, the front rib in four, those behind it in two.
    for foot in RIBS:
        for n, ((a0, o0), (a1, o1), top) in enumerate(foot):
            length = math.hypot(a1 - a0, o1 - o0)
            ua, uo = (a1 - a0) / length, (o1 - o0) / length
            falls = (352 + math.degrees(math.atan2(uo, ua))) % 360
            cuts = [(0, 1), (0.25, 0.72), (0.5, 0.42), (0.75, 0.16), (1, 0)] if n == 0 else [(0, 1), (0.5, 0.42), (1, 0)]
            for (t0, h0), (t1, h1) in zip(cuts, cuts[1:]):
                b, t = max(0, top * h1 - 0.8), top * h0
                e = [(a0 + ua * length * x - uo * w, o0 + uo * length * x + ua * w)
                     for x, w in ((t0, -0.25), (t1, -0.25), (t1, 0.25), (t0, 0.25))]
                p.append([[s.ring(e)], round(b, 2), round(t, 2), round(top * (h0 - h1), 2), 'skillion', round(falls, 1), 0])

    o = s.ring(ring)
    # Its mark: the three waves seen from the motorway, falling from north to south.
    mark = ['.###.......',
            '#####.##...',
            '#####.##.#.',
            '#####.####.',
            '###########']
    # The camera looks east at the glazed main facade, the view from the motorway and the Monument im Fruchtland.
    return {'o': [o], 'p': p, 'v': 82, 'g': mark}
