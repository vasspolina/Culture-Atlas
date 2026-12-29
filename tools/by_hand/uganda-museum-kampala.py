"""Uganda Museum, Kampala: plain high-windowed halls in an H round an entrance court, with an octagonal gallery at the south-west.

Ernst May, built 1952-54 (Wikipedia; the East African). Plan from OpenStreetMap (way 358486215) and the Esri satellite view at
0.2 m to the pixel, which now shows a wider block in place of the old west wing and a roof over the south court; those two follow
the satellite view, and no photograph of them from the ground was found. The entrance wing (7.6 m, scaled from its door), the
stone pillar, the canopies and the gallery wall beside the door are from two Wikimedia Commons photographs. The hall behind the
door is scaled roughly from one of them. The octagon, the west block and the south halls are estimates from the length of their
shadows. Corners are pixels of the satellite picture squared to the building's axis: `along` runs north, a little east; `out` east.
The huts in the garden are left out.
"""


def draw(h):
    east = h.site(90, 0.3358574, 32.5825786)
    s = h.site(8, 0.3358574, 32.5825786)
    of = lambda x, y: s.of(east.at((x - 500) * 0.2, (y - 500) * 0.2))
    p = []

    def px(*q):
        r = [of(x, y) for x, y in q]
        if len(r) != 4:
            return s.ring(r)
        a, o = sorted(c[0] for c in r), sorted(c[1] for c in r)
        return s.box((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, (o[0] + o[1]) / 2, (o[2] + o[3]) / 2)

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    # The entrance wing, its thin roof edge, and the long canopy on the side of the drive.
    add(px((510, 270), (568, 277), (549, 414), (490, 406)), 0, 7.2)
    add(px((507, 266), (571, 274), (552, 417), (487, 409)), 7.2, 7.6)
    add(px((496, 268), (510, 270), (490, 408), (477, 406)), 2.9, 3.2)
    a0, o0 = of(496, 268)
    a1, o1 = of(477, 406)
    for i in range(5):
        a = a0 - 0.4 + (a1 - a0 + 0.8) * i / 4
        o = (o0 + o1) / 2 + 0.3
        add(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), 0, 2.9)
    # The stone pillar by the door, the canopy before it, and the lobby with its small round rooflight.
    add(px((478, 408), (488, 409), (485, 424), (475, 423)), 0, 8.3)
    add(px((452, 418), (478, 421), (474, 452), (448, 449)), 3.0, 3.4)
    add(px((478, 412), (549, 420), (540, 474), (471, 465)), 0, 5.0)
    add(px((472, 462), (530, 470), (521, 540), (462, 532)), 0, 5.8)
    add(s.circle(*of(505, 500), 2.0, 14), 5.8, 7.0, 1.0, 'dome')
    # The long gallery west of the lobby.
    add(px((316, 455), (472, 468), (462, 532), (310, 510)), 0, 5.6, 0.5, 'gabled')
    # The high hall to the east, a shallow gable.
    add(px((532, 471), (650, 486), (642, 550), (522, 535)), 0, 9.3, 1.0, 'gabled')
    # The south halls: the two-sloped one, and the roof over the court between it and the passage to the octagon.
    add(px((462, 540), (534, 540), (518, 664), (448, 655)), 0, 7.0, 1.0, 'gabled')
    add(px((345, 515), (462, 531), (447, 655), (335, 640)), 0, 4.8, 0.6, 'gabled')
    add(px((322, 512), (347, 516), (337, 600), (311, 597)), 0, 4.6)
    # The octagon.
    oct_ = [(335, 594), (360, 625), (356, 665), (325, 690), (285, 686), (260, 655), (264, 615), (295, 590)]
    add(px(*oct_), 0, 9.0, 2.2, 'pyramidal')
    # The newer west block, with the plant on its roof.
    add(px((307, 222), (360, 229), (332, 445), (277, 443)), 0, 7.8)
    add(px((322, 290), (338, 292), (322, 412), (306, 410)), 7.8, 8.8)
    outline = [px((507, 266), (571, 274), (549, 420), (544, 472), (650, 486), (642, 550), (534, 536), (518, 664), (447, 655), (360, 643),
                  (356, 665), (325, 690), (285, 686), (260, 655), (264, 615), (295, 590), (311, 597), (320, 512), (308, 508), (316, 455),
                  (470, 467), (487, 409)),
               px((307, 222), (360, 229), (332, 445), (277, 443))]
    # Its mark: the entrance wing's row of high windows, the stone pillar standing over it, and the canopy.
    mark = ['.......##..',
            '#########..',
            '#.#.#.###..',
            '#########..',
            '#########..',
            '###########',
            '.#.#.#.##.#',
            '.#.#.#.##.#']
    # From the north, up the drive to the entrance court.
    return {'o': outline, 'p': p, 'v': 160, 'g': mark}
