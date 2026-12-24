"""32 deg East Arts Centre, Plot 212, Block 245, Kiwuliriza, off Sonko Road, Kabalagala, Kampala (New Makers Bureau,
London, with Localworks, Kampala; built from July 2021, phase one opened 23 March 2023).

Phase one is one storey in sandstone, rammed earth and earth brick. It has two parts under folded roofs of eucalyptus
shingles. A long range holds four studios, the library and the toilets, with a veranda on brick piers facing the
courtyard to the north-west. At its south-west end the cafe and interim gallery stands a little higher up the slope,
in a slightly skewed square under a taller folded roof. That roof's two high corners turn up, one at the back by the
studios and one at the front on the south-west, and they give the building its outline. Phase two (gallery, rooms,
offices and kiosks round the courtyard) is in the drawings but had not been seen built, so it is not drawn.

The record's pin (0.249153, 32.63628, at Ggaba, about 6.5 km south-east) is not the building. The centre stands in
Kabalagala on the north-west edge of the green plot south of Ssenyonga Road, about 120 m south of Equity Bank: the
cafe is at about 0.29642, 32.60148 and the middle of the studio range at about 0.29646, 32.60163. Located from the
Google satellite view (the two grey shingle roofs are plain to see), the STIRworld site plan (Sonko Road to the west)
and the drone photographs, which show the green plot behind it and Kampala International University's red pitch
beyond.

Sources: the architects' drawings published by STIRworld (site plan of both phases, phase one ground-floor plan,
north-west elevation); photographs by Timothy Latim and New Makers Bureau on designboom and STIRworld (two drone views
over the courtyard, the veranda, the lane at the back, the view from the green plot); the Google and Esri satellite
views. Published: the site area (470 m2), the gross internal area (160 m2), one storey, the plan and the elevation
(drawn without a scale bar). Estimated: every dimension, from the drawings scaled by the ten-pier veranda bay (about
2.3 m) and checked against the roof on the satellite view (the north-west eave of the range is about 23.5 m long).
The studio range is about 22.7 by 8.2 m, a 2 m veranda included. Its roof drops from 7.0 m at the cafe end to 3.8 m
at the north-east end of the veranda eave, and its back eave is about 7.3 m (the back wall stands tall over the
lane). The cafe is about 8.5 by 11 m; its upturned corners are about 9.7 m and its low corners about 6.4 m above the
studio floor, with the cafe floor about 1.2 m higher. The roof overhangs are about 1.1 m.

Frame: `along` runs north-east along the studio range (bearing 56); `out` runs south-east (bearing 146), from the
veranda's pier line (out = 0) to the back wall of the studios (out = 8.2); the origin is the pier line where it meets
the cafe's north-east wall.
"""

ORIGIN = (0.296394, 32.601516)
BEARING = 56

# The cafe's walls, from the phase one plan: west, north (the low front corner by the studios), east (the high back
# corner) and south.
CAFE = [(-9.0, -1.7), (-0.6, -3.2), (0.24, 7.8), (-7.2, 9.0)]
RANGE = (0.0, 22.7, 0.0, 8.2)        # along 0..22.7, out 0..8.2 (veranda 0..2.0, studios 2.0..8.2)
RANGE_ROOF = (-0.4, 23.6, -1.1, 9.3)
FRONT_HIGH, FRONT_LOW, BACK = 7.0, 3.8, 7.3


def grow(pts, by):
    """The ring pushed out by about `by` metres from its centre (for the roof overhang)."""
    ca = sum(a for a, o in pts) / len(pts)
    co = sum(o for a, o in pts) / len(pts)
    out = []
    for a, o in pts:
        d = ((a - ca) ** 2 + (o - co) ** 2) ** 0.5
        f = (d + by) / d
        out.append((ca + (a - ca) * f, co + (o - co) * f))
    return out


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    p = []

    # The studio range: the studios behind the veranda, and the veranda's brick piers.
    a0, a1, o0, o1 = RANGE
    p.append(part(s.box(a0, a1, 2.0, o1), 0, 4.6))
    for i in range(10):
        a = 0.6 + i * (a1 - 1.2) / 9
        p.append(part(s.box(a - 0.2, a + 0.2, 0.0, 0.45), 0, 3.9))
    # Its folded roof, drawn as strips along the range, each falling to the veranda (bearing 326): the front eave drops
    # from 7.0 m at the cafe to 3.8 m at the north-east end, the back eave stays at 7.3 m.
    ra0, ra1, ro0, ro1 = RANGE_ROOF
    n = 6
    for i in range(n):
        b0 = ra0 + (ra1 - ra0) * i / n
        b1 = ra0 + (ra1 - ra0) * (i + 1) / n
        mid = (b0 + b1) / 2
        eave = FRONT_HIGH - (FRONT_HIGH - FRONT_LOW) * (mid - ra0) / (ra1 - ra0)
        top = BACK
        if top - eave < 0.3:
            p.append(part(s.box(b0, b1, ro0, ro1), round(eave - 0.4, 2), top))
        else:
            p.append([[s.box(b0, b1, ro0, ro1)], round(eave - 0.4, 2), top, round(top - eave, 2), 'skillion',
                      (BEARING + 270) % 360, 0])

    # The cafe and interim gallery: walls to the low corners, then the folded roof, split along the diagonal between
    # its two upturned corners (west and east), each half falling to its low corner (north toward bearing 12, south
    # toward bearing 192).
    p.append(part(s.ring(CAFE), 0, 6.2))
    w, nn, e, so = grow(CAFE, 1.1)
    p.append([[s.ring([w, e, nn])], 5.9, 9.7, 3.3, 'skillion', 12, 0])
    p.append([[s.ring([w, so, e])], 5.9, 9.7, 3.3, 'skillion', 192, 0])

    outline = [CAFE[0], CAFE[1], (-0.35, 0.0), (a1, 0.0), (a1, o1), (0.25, o1), CAFE[2], CAFE[3]]

    # Its mark: the courtyard side, the long roof rising over the veranda piers to the cafe and its two upturned
    # corners.
    mark = ['.......#..#',
            '########.##',
            '#####..####',
            '##.....####',
            '#.#.#.#####',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '###########']
    # Looking south-east across the courtyard at the veranda and the cafe.
    return {'o': [s.ring(outline)], 'p': p, 'v': 146, 'g': mark}
