"""Kalakuta Republic Museum, 7 Gbemisola Street, Ikeja, Lagos: Fela Kuti's last house, a museum since 15 October 2012.

From the street view on okayafrica.com, the close view of the front on felakuti.com and views of the forecourt, the tomb and the front
on ktravula.com and myguidenigeria.com, with Esri's imagery. A narrow white house of three storeys on the north side of
the street: orange-soffited balconies and roof slabs thrown out at both front corners, a small balcony at the middle
door, a roof terrace with a curved canopy at the back, and in the forecourt the granite pyramid of Fela's tomb before
its mosaic wall. The plan is OpenStreetMap's outline, whose memorial stone beside it (the pin) is the tomb.
Every height is an estimate from storeys and doors; the rear is known from above only. `along` runs east with the
street front (bearing 98), `out` runs south to the street, from the house's front left corner.
"""


def draw(h):
    s = h.site(98, 6.602878, 3.348470)
    part = h.part
    p = []
    # The house: ground floor and two more, then the parapet of the roof terrace.
    p.append(part(s.box(0.9, 9.0, -18.4, 0), 0, 10.4))
    p.append(part(s.box(0, 0.9, -18.4, -5), 0, 10.4))
    p.append(part(s.box(9.0, 10.0, -19.4, -2.2), 0, 10.4))
    # Front corners: a balcony at the top floor and a roof slab over it, on each side.
    for a0, a1, o0, o1 in ((-0.9, 1.6, -5.0, 0.2), (6.2, 11.0, -2.2, 1.6)):
        p.append(part(s.box(a0, a1, o0, o1), 6.4, 7.0))
        p.append(part(s.box(a0, a1, o0, o1), 9.4, 10.5))
        p.append(part(s.box(a0, a1, o1 - 0.12, o1), 7.0, 8.0))
    p.append(part(s.box(-0.9, -0.78, -5.0, 0.2), 7.0, 8.0))
    p.append(part(s.box(10.88, 11.0, -2.2, 1.6), 7.0, 8.0))
    # The small balcony at the middle door.
    p.append(part(s.box(3.6, 6.6, 0, 1.3), 3.2, 3.5))
    p.append(part(s.box(3.6, 6.6, 1.18, 1.3), 3.5, 4.5))
    # On the roof: the stair head and the curved canopy over the back of the terrace, and the railing's corner.
    p.append(part(s.box(4.6, 9.2, -10.0, -5.0), 10.4, 12.4))
    p.append(part(s.box(4.4, 9.8, -19.0, -10.0), 12.0, 13.4, 1.2, 'round'))
    for a in (4.7, 9.4):
        for o in (-18.7, -14.5):
            p.append(part(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), 10.4, 12.2))
    p.append(part(s.box(0.9, 1.0, -4.0, 0), 10.4, 11.6))
    p.append(part(s.box(0.9, 3.8, -0.1, 0), 10.4, 11.6))
    # The tomb in the forecourt, and the mosaic wall behind it.
    ta, to = 0.6, 4.4
    p.append(part(s.circle(ta, to, 2.6, 20), 0, 0.25))
    p.append(part(s.box(ta - 1.4, ta + 1.4, to - 1.4, to + 1.4), 0.25, 1.0))
    p.append(part(s.box(ta - 1.3, ta + 1.3, to - 1.3, to + 1.3), 1.0, 2.1, 1.0, 'pyramidal'))
    p.append(part(s.box(-2.5, -2.2, 0.8, 7.0), 0, 2.8))
    mark = ['##.........',
            '#.#########',
            '.##########',
            '#.#.##.#..#',
            '##########.',
            '.########..',
            '.########..',
            '.##.##.##..',
            '..#.##.##..',
            '.##.##.##..',
            '#########..']
    o = [s.ring([(0, -18.4), (10.0, -19.4), (10.0, 1.3), (5.5, 1.3), (5.5, 0), (0, 0)])]
    # From the street, looking north at the front, a little from the left where the tomb is.
    return {'o': o, 'p': p, 'v': 22, 'g': mark}
