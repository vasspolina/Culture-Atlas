"""April 25 Film Studio (Korean People's Army 4.25 Art Film Studio), Rangrang, Pyongyang (founded 1959 as the
February 8 film studio; the date of the present main building and its architect are not published).

The record is an organisation; what is drawn is its main studio building, the one the pin sits on, not the walled lot
(OpenStreetMap way 203352084, about 13 ha, which maps no building on this complex). The main building is one connected
complex: a square studio block of about 114 m with rounded corner turrets, a stepped raised roof and a square skylight
lantern in the middle; a front range on its north side with the entrance pavilion in the centre and a pavilion at each
end; wings to the west and east, each joined to its end pavilion by a narrow link; and a long range across the south
side with rounded ends. Footprint traced from an aerial photograph (Esri World Imagery, zoom 18, 0.46 m a pixel).
Elevation from five 2014 Koryo Tours photographs: one of the entrance front (a wide recessed porch over a flight of
steps, a large relief of three soldiers above it, a crenellated parapet and rounded corner piers), the others
interiors (the lobby, viewing rooms, a cinema).

Published: nothing in figures. From the aerial photograph: every plan dimension. Estimated: all heights (the
entrance front about 18 m, measured roughly against the people on its steps; the rest from storey counts guessed from
the image and shadows), the steps in the central block's roof.

`along` runs east, `out` runs south; both in metres from the pin.
"""
import math

PIN_PX = (386.62, 500.29)      # the pin in the aerial image's pixels
M = 0.4643                     # metres a pixel


def draw(h):
    s = h.site(90.0)
    part = h.part

    def P(x, y):
        return ((x - PIN_PX[0]) * M, (y - PIN_PX[1]) * M)

    def box(x0, x1, y0, y1):
        a0, o0 = P(x0, y0)
        a1, o1 = P(x1, y1)
        return s.box(a0, a1, o0, o1)

    def ring(pts):
        return s.ring([P(x, y) for x, y in pts])

    def stadium(x0, x1, y0, y1, n=10):
        """A bar with a half-round end at each side."""
        r = (y1 - y0) / 2
        cy = (y0 + y1) / 2
        pts = []
        for i in range(n + 1):        # east end, top to bottom
            t = -math.pi / 2 + math.pi * i / n
            pts.append((x1 - r + r * math.cos(t), cy + r * math.sin(t)))
        for i in range(n + 1):        # west end, bottom to top
            t = math.pi / 2 + math.pi * i / n
            pts.append((x0 + r + r * math.cos(t), cy + r * math.sin(t)))
        return ring(pts)

    p = []
    # The central studio block: outer rim, raised inner roof, a second step, the lantern.
    p.append(part(box(229, 472, 413, 661), 0, 16))
    for cx, cy in ((233, 417), (468, 417), (233, 657), (468, 657)):
        a, o = P(cx, cy)
        p.append(part(s.circle(a, o, 4.5, 16), 0, 17.5))
    p.append(part(box(247, 446, 431, 631), 16, 20))
    p.append(part(box(300, 395, 488, 575), 20, 22))
    p.append(part(box(312, 382, 500, 566), 22, 25.5))

    # The front range on the north side, and the entrance pavilion with the relief, facing the forecourt.
    p.append(part(box(205, 322, 341, 374), 0, 13))
    p.append(part(box(393, 510, 350, 378), 0, 13))
    p.append(part(ring([(327, 318), (388, 318), (392, 372), (323, 372)]), 0, 18))
    p.append(part(ring([(323, 372), (392, 372), (396, 414), (316, 414)]), 0, 15))
    # The end pavilions.
    p.append(part(box(133, 205, 272, 380), 0, 15))
    p.append(part(box(510, 584, 283, 388), 0, 15))

    # West: the link from the pavilion, the wing with its small court, the service range south of it.
    p.append(part(box(160, 198, 380, 490), 0, 10))
    p.append(part(box(90, 229, 490, 573), 0, 13))
    p.append(part(box(155, 189, 573, 700), 0, 8))
    # East: the link, the wing (taller at its east end), the bar running south to the south range.
    p.append(part(box(518, 553, 388, 492), 0, 10))
    p.append(part(box(472, 533, 497, 573), 0, 12))
    p.append(part(box(533, 600, 492, 573), 0, 15))
    p.append(part(box(514, 545, 584, 702), 0, 9))

    # The south range with its rounded ends: two taller halves and a lower middle.
    p.append(part(stadium(115, 600, 700, 770), 0, 9))
    p.append(part(stadium(115, 280, 701, 767), 9, 12))
    p.append(part(stadium(425, 584, 706, 769), 9, 12))
    p.append(part(box(445, 512, 718, 735), 12, 14))

    outline = ring([(133, 272), (205, 272), (205, 341), (322, 341), (327, 318), (388, 318), (392, 350),
                    (510, 350), (510, 283), (584, 283), (584, 388), (553, 388), (553, 492), (600, 492),
                    (600, 573), (545, 573), (545, 700), (600, 735), (585, 770), (130, 770), (115, 735),
                    (155, 700), (155, 573), (90, 573), (90, 490), (160, 490), (160, 380), (133, 380)])

    mark = [
        '...........',
        '#.#.#.#.#.#',
        '###########',
        '##.......##',
        '##.#.#.#.##',
        '##.#####.##',
        '##.#.#.#.##',
        '##.......##',
        '#.........#',
        '#.........#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
