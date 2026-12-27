"""National Museum of Myanmar, Yangon (1990-1996, Public Works Department, says the Yangon guide yangongui.de): square
five-storey blocks with blind panels hung between white ribs, joined by a set-back link, and a wide concrete canopy
between them towards Pyay Road; rows of low hipped roofs, a glass roof over the north block's court.

The outline and place are OpenStreetMap's (five floors; about 63 x 120 m with the canopy). The roofs' plan is read on Esri's
satellite pictures of 2015 to 2026, moved to that outline because they lean. No height is published: they are worked out
from a photograph of the front, using the mapped widths of the canopy and of the gap between the blocks (blocks and link
23.5 m, canopy 9.3; good to about 2 m). The foot of the panels (6.4 m) is scaled on a second photograph. The hall at the
south-east (13.5 m), the slot beside it and the panels of the sides not photographed are estimates.
`along` runs 73 degrees, from Pyay Road to the back; `out` runs 163 degrees, south with the front.
"""


def draw(h):
    s = h.site(73, 16.789175, 96.142214)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    E = .9      # how far the panels and the roof's edge stand out

    def block(a0, a1, o0, o1, sides, rows):
        """A block: walls, a band over the ground floor, panels on the sides named, the roof's edge, rows of roofs."""
        add(a0 + E, a1 - E, o0 + E, o1 - E, 0, 22)
        add(a0 + .4, a1 - .4, o0 + .4, o1 - .4, 3.8, 5.4)
        add(a0, a1, o0, o1, 22, 23.5)
        for side, n in sides:
            w = ((o1 - o0) if side in 'WE' else (a1 - a0)) / n
            for i in range(n):
                t0, t1 = i * w + .85, (i + 1) * w - .85
                if side == 'W':
                    add(a0 + .1, a0 + E, o0 + t0, o0 + t1, 6.4, 22)
                elif side == 'E':
                    add(a1 - E, a1 - .1, o0 + t0, o0 + t1, 6.4, 22)
                elif side == 'N':
                    add(a0 + t0, a0 + t1, o0 + .1, o0 + E, 6.4, 22)
                else:
                    add(a0 + t0, a0 + t1, o1 - E, o1 - .1, 6.4, 22)
        w = (o1 - o0 - 1) / rows
        for i in range(rows):
            add(a0 + .5, a1 - .5, o0 + .5 + i * w, o0 + .5 + (i + 1) * w, 23.5, 24.4, .9, 'hipped')

    block(-27.9, 22.6, -5, 45.8, (('W', 8), ('N', 8), ('E', 8), ('S', 8)), 8)
    add(-8.3, 5.1, 7.2, 27, 23.5, 26, 1.7, 'hipped')
    # The south block: its front part, a slot, the part behind.
    block(-33.3, -1.5, 69.3, 110.4, (('W', 6), ('N', 5), ('S', 5)), 6)
    add(-1.5, 3.7, 71, 95.5, 0, 14)
    block(3.7, 29.4, 68.8, 96, (('E', 4),), 4)
    # The lower hall in its south-east corner, and the small canopy of the side entrance.
    add(-4, 29.4, 96, 114.8, 0, 13.6, 1.6, 'gabled')
    add(-9.2, -4, 110.4, 114.8, 3.4, 4.2)
    # The link at the back, with rows of windows between its floors.
    add(-10, 12.8, 45.8, 69.3, 0, 23.5)
    add(-10, 12.8, 46, 69, 23.5, 24.6, 1.1, 'hipped')
    for z in (10.5, 14.6, 18.7, 22.4):
        add(-10.5, -10, 45.8, 69.3, z, z + 1)
    # The low hall before it, a raised roof on it, and the great canopy on its pillars.
    add(-28, -10, 45.8, 69.3, 0, 8.6)
    add(-27, -15, 49.5, 62, 8.6, 10.2, .8, 'hipped')
    add(-45.3, -28, 42, 69.3, 7.2, 9.3)
    add(-45, -28, 42.3, 69, 9.3, 10, .7, 'hipped')
    add(-43.5, -28, 44, 67.5, 6.2, 7.2)
    for o in (44.6, 52, 59.4, 66.8):
        add(-43.4, -42.1, o - .6, o + .6, 0, 6.2)
    outline = [(29.4, 114.9), (-9.2, 114.8), (-9.2, 110.5), (-33.5, 110.4), (-33.3, 69.3), (-45.4, 69.2), (-45.2, 41.9), (-28, 42), (-27.9, -5), (22.6, -5),
               (22.6, 45.9), (12.8, 45.9), (12.8, 68.8), (29.5, 68.8)]
    # Two blocks of upright panels, the link between them, the canopy in front.
    mark = ['####...####',
            '####...####',
            '#.#######.#',
            '#.##.#.##.#',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '####...####',
            '##.#...#.##',
            '##.#...#.##']
    return {'o': [s.ring(outline)], 'p': p, 'v': 73, 'g': mark}
