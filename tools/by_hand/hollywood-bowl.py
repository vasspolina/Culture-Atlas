"""Hollywood Bowl, 2301 North Highland Avenue, Los Angeles (amphitheatre opened 1922; the present shell by Hodgetts + Fung
with Arup and Gruen Associates, 2004, the fifth shell on the site).

From the view of the shell from the box seats (Wikimedia Commons, "Bowl Face 2006.JPG"), the view down on the seats and
shell from the hill to the west ("Hollywood Bowl 2016.jpg"), the SkySat and USGS 2010 aerials, and OpenStreetMap: the
venue's outline (way 133701914, the fan of seats with the stage at its narrow end) and the stage building (way
427527131, 24.2 m, a 60 m front with steps at about +-21 m). The shell is a white quarter-dome of concentric rings over
the stage, flanked by low white wing walls, with three white lighting towers standing up behind its crown, and the stage
house behind it. Published: the 124 ft (37.8 m) span (Hodgetts + Fung), the 78 by 66 ft acoustic canopy hung inside,
the 50 ft turntable, the 17,500 seats. Estimated: the shell's width as 42 m (the steps in the mapped front; the
photograph's canopy-to-arch ratio gives 40 to 44 m) and its height as 20 m (the arch in the photograph is 0.48 times as
tall as it is wide), its depth as 23 m and the vault of its opening as 34 by 16.5 m (the front arch's thickness in
the photograph); the towers at 24 m (the mapped 24.2 m); wing walls 8.5 m and stage house 9 m from the photographs.
The seats rise about 35 m up the hillside from the stage to the rim (USGS 10 m elevations: 169 m at the stage, 204 m at
the back); the map has no ground relief, so the five terraced bands are drawn with a flattened rake, rising to 7 m.
`along` runs across the stage front from west-northwest to east-southeast (bearing 114.5); `out` runs from the shell's
front towards the seats (south-southwest); the origin is the middle of the shell's front.
"""
import math


def draw(h):
    s = h.site(114.5, 34.112652, -118.338924)
    part = h.part
    p = []

    def half_ellipse(w, d, n=18):
        """The plan of the shell at one height: across the front from -w to w, curving back to out = -d."""
        return s.ring([(w * math.cos(math.pi * i / n), -d * math.sin(math.pi * i / n)) for i in range(n + 1)])

    # The seats: five terraced bands round the stage, each in two steps, with an aisle between the bands.
    bands = [(13, 42, 22, 158), (43.5, 68, 30, 150), (69.5, 95, 42, 138), (96.5, 120, 50, 130), (121.5, 147, 62, 118)]
    z = 0.0
    for r0, r1, d0, d1 in bands:
        mid = (r0 + r1) / 2
        p.append(part(s.arc(0, 0, r0, mid, d0, d1), 0, round(z + 0.7, 2)))
        p.append(part(s.arc(0, 0, mid, r1, d0, d1), 0, round(z + 1.4, 2)))
        z += 1.4
    # The stage, its apron curving out towards the boxes.
    p.append(part(s.ring([(19.5 * math.cos(math.pi * i / 18), 9 * math.sin(math.pi * i / 18)) for i in range(19)]
                         + [(-19.5, -2), (19.5, -2)]), 0, 1.2))
    # The shell: a quarter-dome 42 m across, 20 m high and 23 m deep, in stacked slabs, hollowed by the vault of the
    # stage opening (34 m across, 16.5 m high, 20 m deep), which leaves the thick front arch the photographs show.
    W, H, D, n = 21.0, 20.0, 23.0, 10
    Wi, Hi, Di = 17.0, 16.5, 20.0
    for i in range(n):
        z0, z1 = H * i / n, H * (i + 1) / n
        zm = (z0 + z1) / 2
        f = math.sqrt(max(0, 1 - (zm / H) ** 2))
        if zm < Hi:
            g = math.sqrt(1 - (zm / Hi) ** 2)
            m = 18
            outer = [(W * f * math.cos(math.pi * k / m), -D * f * math.sin(math.pi * k / m)) for k in range(m + 1)]
            inner = [(Wi * g * math.cos(math.pi * k / m), -Di * g * math.sin(math.pi * k / m)) for k in range(m, -1, -1)]
            ring = s.ring(outer + inner)
        else:
            ring = half_ellipse(W * f, D * f)
        p.append(part(ring, round(z0, 2), round(z1, 2)))
    # The acoustic canopy hung in the vault, 78 by 66 ft (23.8 by 20.1 m).
    p.append(part(s.ring([(11.9 * math.cos(math.pi * k / 12), -10 + 10 * math.sin(math.pi * k / 12)) for k in range(24)]),
                  11.5, 12.7))
    # The wing walls either side of the arch, and the stage house behind it.
    p.append(part(s.box(-30, -20, -6, 0), 0, 8.5))
    p.append(part(s.box(20, 30, -6, 0), 0, 8.5))
    p.append(part(s.box(-29, 17, -27.5, -14), 0, 9.0))
    p.append(part(s.box(17, 25, -27, -5.6), 0, 9.0))
    p.append(part(s.box(-34.5, -21, -25, -6), 0, 6.0))
    # Three lighting towers standing up behind the crown.
    for a, o, base in ((-12.5, -12, 10.0), (12.5, -12, 10.0), (0, -22, 0)):
        p.append(part(s.box(a - 1.4, a + 1.4, o - 1.4, o + 1.4), base, 24.0))
    # The ground the venue covers: OpenStreetMap's outline of the amphitheatre, in metres along/out.
    outline = [(-35.7, -25.5), (26.3, -26.6), (27.2, -6.1), (31.5, -5.8), (32.0, 11.2), (37.3, 19.5), (50.9, 41.0),
               (60.0, 57.8), (66.2, 74.8), (69.0, 86.3), (67.9, 93.8), (64.1, 102.6), (57.3, 115.3), (49.1, 126.2),
               (37.6, 136.5), (25.2, 144.3), (11.4, 148.1), (-0.4, 149.0), (-13.3, 147.4), (-29.4, 141.4),
               (-40.5, 134.5), (-53.1, 119.8), (-61.3, 100.4), (-64.6, 79.8), (-61.3, 57.2), (-54.1, 37.0),
               (-45.9, 22.0), (-35.0, 2.3)]
    # Its mark: the shell's nested arches over the stage.
    mark = ['....###....',
            '..##...##..',
            '.#..###..#.',
            '#..#...#..#',
            '#.#..#..#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the seats: the camera looks north-northeast at the shell.
    return {'o': [s.ring(outline)], 'p': p, 'v': 24, 'g': mark}
