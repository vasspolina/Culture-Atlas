"""Hamhung Grand Theatre, Hamhung (opened 1984; architect not published).

The largest theatre in North Korea: a fan-shaped front block whose face bows out towards the square, fourteen piers
under two tiers of deep flat eaves (traditional timber eaves redrawn in concrete), a tower with a relief panel and a
stepped, eaved cap at each end of the front, and a plain block for the stage and workrooms behind. From three
photographs of the front: Wikimedia Commons "HamhungOpera.jpg" (square on, from across the square) and "Hamhung Grand
Theatre (14653498397).jpg" (from the left, the east tower close), and a 2018 picture on Koryo Tours' page (from the
right). No view of the sides beyond the towers or of the back was found. Published (Korean Wikipedia): opened 1984,
the building covers over 15,000 square metres, seven floors at the front and nine at the back, fourteen columns of
26 m on the front, halls of about 2,500 and 700 seats. The plan is OpenStreetMap's outline (relation 5143297, named
for the theatre, 16,300 square metres, so it agrees with the published area): a front about 149 m wide lying on a
curve of some 180 m radius, sides that run in along the radii for 70 m, and a block about 95 m by 75 m behind. Every
height except the columns is an estimate, scaled from the square-on photograph by the columns and the front's width:
stairs 6 m, eaves 45 m, upper roof 55 m, towers 45 m. The back block (40 m for nine floors) and the stage house on it
(50 m, kept below the upper roof, since nothing shows over the front in the photographs) are estimates not seen in
any picture. The record's pin lies inside the building. The frame is set at the middle of the front: `along` runs
with the front, from north-west to south-east; `out` runs back from the square, towards the stage. `rad` and `deg`
below are measured from the centre of the front's curve, 180 m behind it.
"""


def draw(h):
    s = h.site(131, 39.915628, 127.537359)
    part = h.part
    R = 180.0                   # the radius of the front
    CA, CO = -1.0, 4.5 + R      # the centre of the curve

    def fan(r0, r1, d0, d1, n=12):
        """A piece of the fan: between two radii, from d0 to d1 degrees off the middle line (negative = north-west)."""
        return s.arc(CA, CO, r0, r1, 270 + d0, 270 + d1, n)

    HALF, COL = 23.7, 14.3      # half the front, and half the colonnade, in degrees
    STAIR, PIER, BALC, EAVE, ROOF1, TIER, ROOF2 = 6.0, 32.0, 35.0, 41.0, 45.0, 51.0, 55.0
    p = []
    # The stairs up from the square, as wide as the colonnade.
    for i, r in enumerate((196, 191, 186)):
        p.append(part(fan(R - 2, r, -COL, COL), 0, 2.0 * (i + 1)))
    # The foyer and hall behind the piers, the band of balconies the piers carry, and the storey over it.
    p.append(part(fan(110, R - 4, -COL - 0.4, COL + 0.4), 0, EAVE))
    p.append(part(fan(R - 4, R + 1, -COL, COL), PIER, BALC))
    # The fourteen piers, 26 m (published).
    for i in range(14):
        d = -COL + 1.0 + (2 * COL - 2.0) * i / 13
        p.append(part(fan(R - 1.8, R, d - 0.3, d + 0.3, 1), STAIR, PIER))
    # The first eaves: a flat slab that sails out over the piers.
    p.append(part(fan(106, R + 7, -COL - 1.2, COL + 1.2), EAVE, ROOF1))
    # The upper tier, set back, under its own eaves.
    p.append(part(fan(120, R - 9, -11.0, 11.0), ROOF1, TIER))
    p.append(part(fan(114, R - 2, -12.5, 12.5), TIER, ROOF2))
    # The two towers at the ends of the front, and the wings behind them along the sides.
    for k in (-1, 1):
        def side(r0, r1, d0, d1):
            a, b = sorted((k * d0, k * d1))
            return fan(r0, r1, a, b, 4)
        p.append(part(side(150, R + 2, 15.0, 21.0), 0, 34.0))            # the body, with the relief panel
        p.append(part(side(147, R + 5, 14.2, 21.8), 34.0, 36.0))         # its eaves
        p.append(part(side(155, R, 15.6, 20.4), 36.0, 42.0))             # the attic
        p.append(part(side(152, R + 3, 14.9, 21.1), 42.0, 45.0))         # the cap
        p.append(part(side(150, R, 21.0, HALF), 0, 29.0))                # the low outer wing
        p.append(part(side(148, R + 2, 20.8, HALF + 0.4), 29.0, 31.0))
        p.append(part(side(110, 150, COL + 0.4, HALF), 0, 31.0))         # the side wing behind the tower
    # The block behind: stage, workrooms and rehearsal rooms, nine floors; the stage house on it.
    p.append(part(s.box(-46, 48, 72, 157), 0, 40.0))
    p.append(part(s.box(-21, 19, 92, 130), 40.0, 50.0))
    # The small round stair on the south-east side.
    p.append(part(s.circle(57, 90, 7, 16), 0, 20.0))
    # The mapped outline.
    o = [[127.535697, 39.914844], [127.536232, 39.915193], [127.536249, 39.91523], [127.536196, 39.91524],
         [127.53619, 39.915287], [127.53621, 39.915324], [127.53625, 39.915344], [127.536298, 39.915338],
         [127.536513, 39.91582], [127.536559, 39.915944], [127.536699, 39.915905], [127.536891, 39.91584],
         [127.536892, 39.915814], [127.536994, 39.91578], [127.537086, 39.915733], [127.537275, 39.91563],
         [127.537424, 39.91553], [127.537533, 39.915435], [127.537598, 39.915365], [127.537582, 39.915352],
         [127.537628, 39.91532], [127.537709, 39.915343], [127.537905, 39.915098], [127.53719, 39.914792],
         [127.537223, 39.914749], [127.537263, 39.914698], [127.537249, 39.91469], [127.537258, 39.914677],
         [127.537234, 39.914659], [127.537199, 39.914638], [127.53716, 39.914625], [127.537128, 39.914616],
         [127.537115, 39.91463], [127.537102, 39.914624], [127.537059, 39.914678], [127.537032, 39.914712],
         [127.536982, 39.914692], [127.536606, 39.914257], [127.536465, 39.914348], [127.536493, 39.91438],
         [127.536196, 39.914569], [127.53591, 39.914763], [127.535846, 39.914722], [127.535697, 39.914844]]
    # Its mark: the piers between the two towers, the eaves and the upper tier over them, the stairs below.
    mark = ['...#####...',
            '....###....',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # The front faces north-east across the square, so the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 221, 'g': mark}
