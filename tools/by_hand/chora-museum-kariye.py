"""Chora Church (Kariye Camii / Kariye Museum), Edirnekapı, Istanbul (naos about 1077-81; narthexes, parekklesion and
north annex under Theodore Metochites, 1315-21; brick minaret added after the Ottoman conversion, about 1511).

Sources: OpenStreetMap's multipolygon "Kariye Camii" (relation 7614527, with the minaret, way 1408839170, at its
southwest corner and the four larger domes mapped as inner rings), the English Wikipedia article (naos dome 7.7 m
across, parekklesion dome 4.5 m, exonarthex about 4 m by 23 m, esonarthex about 4 m by 18 m, six domes), and two
Wikimedia Commons photographs: a drone view from the southeast ("Chora Church 2024.jpg") and the north side from the
street ("Chora Church.jpg"). Plan positions are taken from the mapped outline and the mapped dome circles. No heights
are published: the naos cornice (14 m), the drum (to 20.5 m), the dome top (23.5 m), the narthexes (9 and 10.5 m), the
parekklesion (11 m), the north annex (12.5 m) and the minaret (34 m) are estimated from the photographs, scaled from
the 7.7 m dome.

`along` runs west to east along the church's axis (bearing 104.5), from the west wall of the exonarthex; `out` runs
square to it, positive to the south, from the minaret's south face. The north wall is at out = -32.4, the parekklesion's
south wall at -2.3.
"""


def draw(h):
    s = h.site(104.5, 41.031095, 28.938799)
    part = h.part
    p = []
    # Exonarthex: the low west front across the whole width, with lean-to lead roofs.
    p.append(part(s.box(0, 6.5, -30.3, -2.3), 0, 9.0, 1.2, 'skillion'))
    # Esonarthex, between the exonarthex and the naos, a little higher.
    p.append(part(s.box(6.5, 16.0, -25.0, -10.5), 0, 10.5))
    # Its two pumpkin domes on low drums: the smaller over the north entrance, the larger midway along it.
    p.append(part(s.circle(12.3, -26.6, 2.1, 16), 10.5, 12.0))
    p.append(part(s.circle(12.3, -26.6, 1.9, 16), 12.0, 13.6, 1.6, 'dome'))
    p.append(part(s.circle(12.6, -13.9, 2.3, 16), 10.5, 12.3))
    p.append(part(s.circle(12.6, -13.9, 2.1, 16), 12.3, 14.2, 1.9, 'dome'))
    # North annex, two storeys, stepping back toward the east.
    p.append(part(s.box(6.5, 22.0, -32.4, -25.0), 0, 12.5))
    p.append(part(s.box(22.0, 25.5, -30.3, -25.0), 0, 12.5))
    p.append(part(s.box(25.5, 29.0, -27.6, -25.0), 0, 12.5))
    # Naos: the square body under the main dome.
    p.append(part(s.box(16.0, 29.0, -25.0, -10.5), 0, 14.0))
    # Its windowed drum and the 7.7 m dome.
    p.append(part(s.circle(22.3, -17.8, 4.4, 24), 14.0, 20.5))
    p.append(part(s.circle(22.3, -17.8, 4.2, 24), 20.5, 23.5, 3.0, 'dome'))
    # Naos apse (three-sided) and the tall buttress beside it.
    p.append(part(s.ring([(29.0, -23.2), (31.0, -21.9), (32.1, -20.0), (32.1, -17.5), (31.4, -15.2), (29.0, -13.9)]), 0, 11.0))
    p.append(part(s.box(32.1, 36.5, -20.0, -17.5), 0, 9.0))
    # Parekklesion: the long funerary chapel along the south side, its domed west bay and its round east apse.
    p.append(part(s.box(6.5, 29.0, -10.5, -2.3), 0, 11.0))
    p.append(part(s.circle(21.2, -7.0, 2.6, 16), 11.0, 13.8))
    p.append(part(s.circle(21.2, -7.0, 2.4, 16), 13.8, 16.0, 2.2, 'dome'))
    p.append(part(s.ring([(29.0, -10.5), (31.0, -10.0), (32.6, -8.4), (33.1, -6.4), (32.7, -4.5), (31.3, -3.0), (29.0, -2.2)]), 0, 9.5))
    # Minaret at the southwest corner: square base, round shaft, balcony, cap.
    p.append(part(s.box(0, 5.6, -4.8, 0), 0, 12.0))
    p.append(part(s.circle(2.8, -2.4, 1.5, 16), 12.0, 26.0))
    p.append(part(s.circle(2.8, -2.4, 2.1, 16), 26.0, 27.2))
    p.append(part(s.circle(2.8, -2.4, 1.3, 16), 27.2, 29.5))
    p.append(part(s.circle(2.8, -2.4, 1.4, 16), 29.5, 34.0, 4.5, 'cone'))
    # The ground it covers: OpenStreetMap's outer ring (its inner rings, the domes, are not holes in the ground).
    o = [s.ring([(0.0, -32.4), (22.0, -32.4), (22.0, -30.3), (25.5, -30.3), (25.5, -27.6), (29.0, -27.6), (29.1, -23.2),
                 (31.0, -21.9), (32.1, -20.0), (36.5, -20.0), (36.5, -17.5), (32.1, -17.5), (31.4, -15.2), (29.0, -13.9),
                 (29.6, -12.9), (29.6, -11.6), (29.0, -10.5), (31.0, -10.0), (32.6, -8.4), (33.1, -6.4), (32.7, -4.5),
                 (31.3, -3.0), (29.0, -2.2), (5.7, -2.3), (5.6, 0.0), (0.0, 0.0)])]
    # Its mark: the south side, minaret at the left, the narthex dome, the big dome on its drum.
    mark = ['.#.........',
            '.#.........',
            '.#....###..',
            '.#...#####.',
            '.#...#####.',
            '.#.#.#####.',
            '.#####...#.',
            '###########',
            '###########']
    # Seen from the south garden, as in the photographs: the camera looks north-northeast at the parekklesion side.
    return {'o': o, 'p': p, 'v': 15, 'g': mark}
