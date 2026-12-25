"""15 July Democracy Museum (15 Temmuz Demokrasi Müzesi), Beştepe, Ankara (Ministry of Culture; opened 15 July 2021).

The museum is built almost wholly underground, below a paved garden; what stands above the garden is the low oval dome
over the "Democracy Watches" hall, published as 57 by 75 m (Küre Ansiklopedi; Yeni Ankara), and two small pavilions.
No architect is published in the sources found.

Drawn from photographs of the finished building: three drone views and one from the path to the north, on the ministry's
museum page (turkishmuseums.com, museum 2298), taken just before the opening; and Esri World Imagery of 21 February 2026
(0.34 m). They show an oval body with a metal-clad skirt and a glazed band above it on the south-south-east; over that a
pale shell cut off in a bowed rim that overhangs the glass; and over that a second shell, its own rim higher and further
back, that runs down north-north-west to a wide lip over a recessed entrance wall. The 2018 renderings, which an earlier
drawing followed, show a tall white egg over a low glass lobe; the dome as built is lower and has two lapped shells.

Measured: the three drone cameras were fitted together to the paving, the pavilions and the edges of the shells seen in
the imagery (typically within 5 pixels, about half a metre at the dome), which gives the pavilions 4.9 m; the top of the
skirt about 4 m at the sides and 7.6 m at the south end; the rim of the lower shell about 5 m at its ends and 17.2 m at its
crown; the rim of the upper shell 5.6 m at its east end and 19.9 m at its crown, the top of the building. Heights are above the garden paving, good to a metre or so.
The base oval seen in the imagery agrees with the published 57 m width; its length is the published 75 m.
Estimated: the north lip (top about 7.5 m, from a door seen under it), the run of the upper shell from its crown down to
that lip, the glass where the lower shell hides it, and the north end of the base, under the lip.
Not drawn: the main entrance, a stone front about 200 m south-south-east where the ground falls away, because it stands
below the garden level that the map's flat ground stands for; paving, garden walls and vents. The pale rectangle at the
dome's north-east shoulder, drawn before as a 5 m block, is a paved yard: it casts no shadow, and the path wall beside it
throws its shadow down on it.

The curved shells are built from level slices. `along` runs down the long axis from north-north-west to south-south-east
(bearing 160); `out` runs square to it, to the west-south-west. The two pavilions are placed by metres east and north.
"""
import math


def between(x, table):
    """The value at x in a table of (x, value) rows, on straight lines between the rows."""
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * max(0, x - x0) / (x1 - x0)
    return table[-1][1]


# The base oval: its middle on the long axis, and its two half-lengths.
MID, RA, RO = 4.7, 37.5, 28.4
# Height, and how much of the base oval is left at that height: the skirt and glass, then the lower shell.
BODY = [(0, 1.0), (4, .98), (5.7, .92), (7.5, .82), (10, .73), (13, .56), (15.5, .36)]
LOWER = [(5, 1.0), (8, .90), (11.4, .80), (14.4, .68), (16.6, .55), (17.2, .48), (18.4, .30)]
# The lower shell's rim in plan: `out`, and how far down the long axis it reaches.
RIM = [(-29, -4), (-27.5, -1.1), (-25.3, 3.8), (-21.9, 9.8), (-17.4, 15.7), (-10.7, 20.2), (-3.6, 22.6), (5.1, 22.1),
       (12.6, 18.4), (19.3, 12.8), (26, 2.1), (29, -4)]
# The upper shell at each height: half its width at the rim, where the rim stands there, and how far north it reaches.
UPPER = [(5, 26.0, -17.5, -44.0), (7.5, 24.0, -14.8, -43.5), (10.4, 21.5, -11.2, -38.4), (13, 19.0, -8.0, -33.0),
         (15.5, 16.3, -4.8, -26.0), (17.2, 12.6, -2.0, -19.5), (18.4, 10.0, -.4, -14.0), (19.4, 6.0, 1.6, -7.0)]
UPPER_RIM = [(-26, -17.5), (-24.6, -17.6), (-21.5, -11.2), (-16.3, -4.8), (-10.2, -.5), (-1.8, 2.8), (5.9, 2.1),
             (12, -1.6), (18, -6.6), (23, -13.2), (26, -17.5)]


def draw(h):
    s = h.site(160, 39.929690, 32.803395)
    part = h.part

    def oval(f, n=40):
        return [(MID + RA * f * math.cos(2 * math.pi * i / n), RO * f * math.sin(2 * math.pi * i / n)) for i in range(n)]

    p = []
    # The skirt and the glazed band.
    for z0, z1 in [(0, 4), (4, 5.7), (5.7, 7.5), (7.5, 9.2), (9.2, 11), (11, 12.8), (12.8, 14.4), (14.4, 15.5)]:
        p.append(part(s.ring(oval(between((z0 + z1) / 2, BODY))), z0, z1))
    # The lower shell, cut off at its rim over the glass.
    for z0, z1 in [(5, 7), (7, 9), (9, 11), (11, 13), (13, 14.8), (14.8, 16.3), (16.3, 17.2), (17.2, 18.4)]:
        cut = [(min(a, between(o, RIM)), o) for a, o in oval(between((z0 + z1) / 2, LOWER), 60)]
        p.append(part(s.ring(cut), z0, z1))
    # The upper shell: its rim to the south, and a half oval running back to the north lip.
    levels = [5, 7.5, 9.2, 10.9, 12.6, 14.2, 15.7, 16.9, 18, 19, 19.9]
    for z0, z1 in zip(levels, levels[1:]):
        z = (z0 + z1) / 2
        w, a0, north = (between(z, [(r[0], r[i]) for r in UPPER]) for i in (1, 2, 3))
        rim = [(between(w * t / 8, UPPER_RIM), w * t / 8) for t in range(-8, 9)]
        back = [(a0 - (a0 - north) * math.sin(math.pi * t / 20), w * math.cos(math.pi * t / 20)) for t in range(1, 20)]
        p.append(part(s.ring(rim + back), z0, z1))
    # The two flat-roofed pavilions beside the garden.
    o = [s.ring(oval(1))]
    for corners in ([(7.4, -79.2), (16.2, -75.2), (22.2, -92.6), (13.3, -95.8)],
                    [(33.6, -137.4), (42.8, -134.5), (48.6, -151.6), (39.4, -154.8)]):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in corners]
        r.append(r[0])
        p.append(part(r, 0, 4.9))
        o.append(r)
    # Its mark: the low dome, its rim bowed over the glass, the plain skirt below.
    mark = ['...#####...',
            '.##.....##.',
            '#..#####..#',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.........#',
            '###########']
    # The glass faces south-south-east: the camera looks north-north-west at it.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
