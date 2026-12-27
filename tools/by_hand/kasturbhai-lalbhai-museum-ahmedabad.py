"""Kasturbhai Lalbhai Museum, Ahmedabad: the Lalbhai family house of 1905, the Claude Batley block behind it with the
steel and glass gallery on its roof, and the half-sunken Lalbhai Gallery in the garden (restoration and new galleries
by RMA Architects, 2014 to 2017).

Measured from RMA's scaled drawings published by ArchitectureLive (site plan, floor plans, north elevation, site
section): the plan of all three, and the heights of the house, 9.9 m to the cornice, 10.7 m to the parapet and 13.2 m to
the stair turret. The heights of the Batley block are read from the faint background of the same section. Photographs seen:
the west front and south-west corner, the north portico, the glass gallery and the kitchen court (Rajesh Vora, Dinesh
Mehta). The place and the bearing come from the Esri aerial, about 15 degrees off the north arrow of the site plan.
Estimated: the height of the glass gallery and of the single-storey rooms round the court. Left out: the two walled yards
east of the Batley block and the range along the east boundary, which no photograph shows.
`along` runs across the house from the entrance (west) front to the back, `out` runs from its north side to its south;
the middle of the main block is at 0, 0.
"""


def draw(h):
    s = h.site(60.0, 23.0522366 - 0.2 / 111320, 72.5929377 + 23.3 / 102440)
    p = []

    def X(a):
        return (a - 818) / 18

    def Y(b):
        return (b - 547) / 18

    def ring(pts):
        return s.ring([(X(a), Y(b)) for a, b in pts])

    def poly(pts, base, top, roof=0, shape='', down=None):
        q = h.part(ring(pts), base, top, roof, shape)
        if down is not None:
            q[5] = down
        p.append(q)

    def rect(a0, a1, b0, b1):
        return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]

    # --- The house. Plinth, ground floor, first floor with its loggia over the entrance, parapet, stair turret.
    north = [(703, 373), (703, 312), (735, 303), (763, 297), (790, 303), (822, 312), (822, 373)]
    south = [(703, 721), (703, 760), (722, 782), (802, 782), (822, 760), (980, 760), (980, 721)]
    house = [(595, 373), (595, 303), (1003, 303), (1003, 721), (980, 721), (980, 765), (853, 765), (853, 824), (669, 824), (669, 727), (595, 727)]
    poly(house, 0, 1.2)
    poly(rect(633, 1003, 373, 721), 1.2, 5.5)
    poly([(633, 373), (1003, 373), (1003, 721), (633, 721), (633, 620), (700, 620), (700, 478), (633, 478)], 5.5, 9.9)
    poly([(637, 377), (999, 377), (999, 717), (637, 717), (637, 624), (704, 624), (704, 474), (637, 474)], 9.9, 10.7)
    poly(rect(612, 700, 474, 624), 8.9, 9.2)
    poly(rect(918, 972, 624, 666), 10.7, 12.4)
    poly(rect(910, 980, 616, 674), 12.4, 13.2, 0.8, 'pyramidal')
    for b in (524, 571):
        p.append(h.part(s.circle(X(636), Y(b), 0.22, 8), 5.5, 8.9))
    # The arcaded verandah of the west front and the carriage porch, carrying the balustraded terrace.
    poly(rect(598, 633, 373, 721), 4.3, 6.6)
    for b in (373, 401, 428, 455, 620, 648, 675, 703):
        poly(rect(598, 610, b, b + 12), 1.2, 4.3)
    poly(rect(515, 598, 468, 626), 4.6, 6.6)
    for b in (468, 503, 577, 612):
        poly(rect(515, 530, b, b + 14), 0, 4.6)
    # The north portico, bowed, between two verandahs under sloping roofs.
    poly(north, 4.9, 6.7)
    for a, b in ((703, 313), (741, 300), (773, 300), (809, 313)):
        poly(rect(a, a + 13, b, b + 13), 1.2, 4.9)
    poly(rect(822, 1003, 303, 373), 3.7, 5.4, 1.5, 'skillion', 330)
    poly(rect(595, 703, 303, 373), 3.7, 5.4, 1.5, 'skillion', 330)
    for a in (598, 648, 868, 912, 956, 996):
        poly(rect(a, a + 5, 305, 310), 1.2, 3.7)
    # The south side: the bow with its terrace, and the sloping roof round its foot.
    poly(south, 1.2, 6.6)
    poly([(669, 724), (703, 724), (703, 760), (722, 782), (722, 824), (669, 824)], 3.7, 5.2, 1.3, 'skillion', 195)
    poly(rect(722, 802, 782, 824), 3.7, 5.2, 1.3, 'skillion', 150)
    poly([(802, 782), (822, 760), (853, 760), (853, 824), (802, 824)], 3.7, 5.2, 1.3, 'skillion', 105)
    for a, b in ((670, 726), (670, 819), (734, 819), (786, 819), (848, 819)):
        poly(rect(a, a + 5, b, b + 5), 1.2, 3.7)

    # --- The Batley block, placed by the site plan: its south-east corner is 43.2 m along and 9.1 m north of the middle.
    def B(a0, a1, b0, b1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(43.2 + (a0 - 877) / 18, 43.2 + (a1 - 877) / 18, -9.1 + (b0 - 761) / 18, -9.1 + (b1 - 761) / 18), base, top, roof, shape))
    B(401, 877, 583, 761, 0, 4.2)
    B(401, 516, 360, 583, 0, 3.8)
    B(758, 843, 488, 583, 0, 3.8)
    B(543, 733, 356, 446, 0, 6.5)
    B(535, 741, 348, 454, 6.5, 9.2, 2.7, 'hipped')
    B(401, 519, 519, 584, 3.8, 8.0)
    B(393, 527, 511, 592, 8.0, 8.3)
    B(754, 877, 546, 584, 3.8, 7.2)
    B(432, 846, 622, 731, 4.2, 7.0)
    B(416, 862, 606, 747, 7.0, 7.4)

    # --- The Lalbhai Gallery: only its roof and the top of its walls stand above the lawn.
    def G(a, b):
        r, d = (a - 492) / 16, (b - 729) / 16
        return r * 0.972 - d * 0.235, r * 0.235 + d * 0.972
    slab = s.ring([G(*q) for q in [(22, 1328), (850, 1328), (888, 1308), (915, 1272), (925, 1232), (820, 1232), (95, 1237)]])
    p.append(h.part(slab, 0, 2.0))
    p.append(h.part(s.ring([G(*q) for q in [(95, 1237), (150, 1142), (190, 1122), (225, 1140), (236, 1180), (236, 1237)]]), 0, 1.2))

    batley = s.box(43.2 - 476 / 18, 43.2, -9.1 - 405 / 18, -9.1)
    return {
        'o': [ring(house), batley, slab],
        'p': p,
        'v': 40,
        'g': ['........##.',
              '.#########.',
              '.#.#.#.#.#.',
              '.#.#.#.#.#.',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
