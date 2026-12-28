"""Ken Domon Museum of Photography, Sakata, by Taniguchi and Associates (1983): long low granite walls at the edge of a pond.

It is known from across the pond, from the north: one long blank wall, and in front of it a small open pavilion standing in the
water on square piers, with a taller plain box rising through its roof. The wall is open below for a few metres beside the
pavilion, which shows the stepped water court behind it. The galleries lie behind the wall, partly sunk into the hill.
Outline: the aerial of Japan's mapping agency; OpenStreetMap's outline lies about 3 m to the south of it and leaves out the
wall. Heights are estimated from photographs (museum's site, Japan Guide, Japan Travel, driveplaza.com) taking the pavilion's
openings as 2.7 m: pavilion 3.6 m, wall 5.5 m, box 6.8 m above the pond. The west (entrance) side and the south wing were seen
only from above, so their heights are guesses.
`along` runs with the long wall (bearing 80, about east), `out` away from the pond (about south).
"""


def draw(h):
    s = h.site(80, 38.891299, 139.823716)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The long wall, open below beside the pavilion.
    box(-28, 10, -35, -33.6, 5.5)
    box(10, 22.5, -35, -33.6, 5.5, 3.4)
    box(31.5, 45, -35, -33.6, 5.5)
    box(43.6, 45, -33.6, -30, 5.5)
    # The pavilion: a step in the water, piers, a flat roof; the box through it.
    box(18.5, 35, -45, -33.6, .3)
    for a in (19, 22.7, 26.4, 30.1, 33.6):
        box(a, a + .9, -44.5, -43.6, 2.8, .3)
    for a in (19, 33.6):
        for o in (-40.6, -37.4):
            box(a, a + .9, o, o + .9, 2.8, .3)
    box(19, 34.5, -44.5, -33.6, 3.6, 2.8)
    box(22.5, 31.5, -41.5, -33.6, 2.8, .3)
    box(22.5, 31.5, -42, -21, 6.8, 3.6)
    box(22.5, 31.5, -33.6, -21, 3.6)
    # The low passage along the water court, and the court's stepped floor.
    box(19, 22.5, -33.6, -10, 3.6)
    box(22.5, 31, -21, -10, 3.6)
    box(8, 19, -24, -12, .6)
    box(2, 8, -33.6, -10, .9)
    # The galleries.
    box(-21, 2, -28, -20, 5)
    box(-13, 25.5, -10, 12.5, 5.5)
    box(-13, 0, -20, -10, 5.5)
    box(-25, -13, -20, -6.5, 5)
    box(-25, -13, -1, 13, 5)
    box(-13, -10, -6.5, -1, 5.5)
    box(-24, -13, 13, 31, 4)
    # The west wall, with the way in at its middle.
    box(-28, -26.6, -33.6, -6.5, 5.5)
    box(-28, -26.6, -6.5, -1, 5.5, 3.2)
    box(-27, -25.6, -1, 13, 5.5)
    o = s.ring([(-28, -35), (18.5, -35), (18.5, -45), (35, -45), (35, -35), (45, -35), (45, -30), (31.5, -30), (31.5, -10), (25.5, -10),
                (25.5, 12.5), (-13, 12.5), (-13, 31), (-24, 31), (-24, 13), (-28, 13)])
    # From the pond: the wall, the box above it, the pavilion on its piers.
    mark = ['...###.....',
            '...###.....',
            '###########',
            '###########',
            '.#######...',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##']
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
