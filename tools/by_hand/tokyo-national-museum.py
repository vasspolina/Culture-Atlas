"""Tokyo National Museum, Ueno Park: the Honkan (Watanabe Jin, 1938) and the buildings around its forecourt.

OpenStreetMap maps the Honkan as one outline with its two courts and no heights, and the other buildings as separate
flat outlines, so the mapped file held the Honkan's ring alone. Here the Honkan is drawn as its ranges around the two
courts, each under a tiled hipped roof, the long front roof highest, with the porch and its gable in the middle of the
front. Around it the group: to the left the Hyokeikan (Katayama Tokuma, 1909) with its central dome and two small end
domes; to the right the Toyokan (Taniguchi Yoshiro, 1968), a long bar under a broad flat roof; behind and left the
Heiseikan (1999); in the left front corner the Gallery of Horyuji Treasures (Taniguchi Yoshio, 1999).

Sources: the plan positions and sizes of all five are OpenStreetMap's outlines (read 18 Dec 2026), which agree with
each other and with the forecourt pond. Photographs on Wikimedia Commons: the Honkan square on across the pond and its
porch from the side, the Hyokeikan, Toyokan, Heiseikan and Horyuji gallery each from the front. No height is
published in what was read: every height here is an estimate measured off those photographs against the mapped widths
(Honkan eaves 17 m and ridge 23.5 m; Hyokeikan cornice 17 m, dome 29 m, finial 32 m; Toyokan 17.5 m; Heiseikan 23.5 m;
Horyuji gallery 14 m).

`along` runs with the Honkan's front, from its left end to its right as a visitor faces it (bearing 120.4, roughly
east-south-east); `out` runs forward from the front, to the forecourt and the park (roughly south-south-west). The
origin is the record's pin, which stands just inside the Honkan's left front corner. The Honkan covers along -9 to
106, out -50 to 30, its porch reaching out 46.
"""


def draw(h):
    s = h.site(120.4)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    # ---- The Honkan. The ranges behind the front stand a little lower; their ends run into one another so that no
    # hip shows where two ranges meet.
    EAVE, RIDGE = 15.5, 20.0
    block(-9.3, 16.0, -50.0, 27.8, 0, RIDGE, RIDGE - EAVE, 'hipped')       # left range
    block(80.5, 106.0, -50.0, 26.0, 0, RIDGE, RIDGE - EAVE, 'hipped')      # right range
    block(3.0, 93.0, -50.0, -28.6, 0, RIDGE, RIDGE - EAVE, 'hipped')       # back range
    block(36.6, 59.8, -39.0, 15.0, 0, RIDGE, RIDGE - EAVE, 'gabled')       # the middle range, between the two courts
    # The front range under the long roof, its ends standing clear of the two side ranges.
    block(1.5, 96.5, 1.0, 30.0, 0, 23.5, 6.5, 'hipped')
    # The porch: a low hipped roof across, and the gable over the doors.
    block(34.3, 61.6, 30.0, 44.0, 0, 9.5, 3.0, 'hipped')
    block(41.5, 54.5, 32.0, 46.2, 0, 10.5, 3.5, 'gabled')

    # ---- The Hyokeikan, facing the forecourt from the left: its mapped outline to the cornice, the middle block
    # higher, the dome and lantern on it, and a small dome at each rounded end.
    hyokeikan = s.ring([(-18.9, 68.3), (-18.7, 80.9), (-25.0, 80.8), (-26.5, 82.2), (-26.4, 96.7), (-23.9, 96.7),
                        (-23.8, 106.9), (-28.8, 107.1), (-27.6, 109.7), (-28.6, 113.2), (-31.7, 115.3), (-36.0, 113.5),
                        (-38.0, 110.9), (-37.0, 107.1), (-41.3, 107.2), (-41.4, 96.1), (-38.7, 96.0), (-38.5, 82.2),
                        (-40.5, 80.8), (-45.8, 80.9), (-45.8, 79.2), (-56.1, 79.3), (-57.7, 77.3), (-57.4, 71.3),
                        (-55.6, 69.6), (-46.0, 69.8), (-46.0, 68.0), (-40.6, 68.0), (-38.8, 66.4), (-38.8, 53.7),
                        (-40.4, 53.7), (-40.6, 42.3), (-35.2, 42.3), (-37.1, 39.6), (-36.7, 35.1), (-32.5, 33.5),
                        (-29.0, 34.5), (-27.2, 39.4), (-29.7, 42.2), (-24.0, 42.1), (-23.9, 53.2), (-25.8, 53.2),
                        (-25.8, 66.7), (-24.2, 68.5)])
    p.append(part(hyokeikan, 0, 17.0))
    block(-45.8, -18.9, 66.5, 82.2, 17.0, 21.0)
    p.append(part(s.circle(-32.3, 74.5, 6.5), 21.0, 29.0, 8.0, 'dome'))
    p.append(part(s.circle(-32.3, 74.5, 1.4, 12), 28.0, 32.0, 2.0, 'cone'))
    for o in (38.2, 110.8):
        p.append(part(s.circle(-32.3, o, 3.6, 20), 17.0, 21.0, 4.0, 'dome'))

    # ---- The Toyokan, facing the forecourt from the right: the body, the terrace that runs round it, the broad
    # flat roof standing out over both, the raised middle of the roof, and the lower block behind it.
    toyokan = s.ring([(111.2, 131.3), (111.6, 39.5), (120.6, 39.0), (120.5, 14.1), (138.2, 14.1), (138.6, 7.7),
                      (159.0, 7.9), (159.0, 14.0), (155.9, 14.0), (155.6, 40.9), (154.7, 131.8)])
    block(114.0, 152.5, 42.0, 129.0, 0, 15.5)
    block(110.5, 155.0, 39.5, 131.5, 5.0, 6.0)
    block(110.0, 156.0, 38.0, 133.0, 15.5, 17.5)
    block(122.0, 144.0, 62.0, 109.0, 17.5, 18.5)
    block(120.6, 155.8, 14.1, 42.0, 0, 12.0)
    block(138.4, 159.0, 7.8, 14.1, 0, 12.0)

    # ---- The Heiseikan, behind and left: the wall, the band of glass set back above it, and the low roof over it.
    heiseikan = s.ring([(-18.8, -96.0), (-20.4, -49.0), (-134.2, -47.8), (-133.4, -95.6)])
    p.append(part(heiseikan, 0, 18.0))
    block(-132.0, -21.5, -94.0, -50.0, 18.0, 21.0)
    block(-135.5, -18.0, -97.5, -46.5, 21.0, 23.5, 2.0, 'hipped')

    # ---- The Gallery of Horyuji Treasures, in the left front corner, facing its pool: the stone box, and before it
    # the tall open frame (two side walls and a thin roof) with the glass hall standing inside.
    horyuji = s.ring([(-99.7, 139.6), (-151.7, 139.4), (-151.6, 101.2), (-119.3, 101.3), (-119.3, 99.8),
                      (-120.4, 99.8), (-120.4, 93.9), (-114.3, 93.9), (-114.3, 102.2), (-99.6, 102.2)])
    block(-151.7, -114.0, 101.2, 139.5, 0, 14.0)
    block(-120.4, -114.3, 93.9, 101.3, 0, 10.0)
    block(-114.0, -99.7, 102.2, 103.6, 0, 14.0)
    block(-114.0, -99.7, 138.2, 139.6, 0, 14.0)
    block(-114.0, -99.7, 102.2, 139.6, 13.3, 14.0)
    block(-114.0, -105.5, 108.5, 133.5, 0, 11.0)

    # The ground covered: the Honkan's mapped outline, and the four around it.
    outline = [h.mapped['o'][0], hyokeikan, toyokan, heiseikan, horyuji]
    # Its mark: the Honkan's long tiled roof over the wall, and the porch with its gable in the middle.
    mark = ['.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#...#...#.',
            '.#.#####.#.',
            '.#########.',
            '.###.#.###.',
            '.###.#.###.']
    # The Honkan faces south-south-west across the pond: the camera looks north-north-east at its front.
    return {'o': outline, 'p': p, 'v': 30, 'g': mark}
