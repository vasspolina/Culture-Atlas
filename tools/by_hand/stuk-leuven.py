"""STUK, Leuven: the university's old chemistry institute on the Naamsestraat under a row of nine glazed saw-teeth, with a court behind it,
an outdoor stand of seats climbing across that court and the blind red-brick hall that closes it.

Arenberg Institute by Vincent Lenertz, inaugurated 1909; turned into the arts centre by Willem Jan Neutelings, 1999-2002, who kept the east
and north wings and the auditorium and added the saw-tooth roof, the hall and the stand (Flemish heritage inventory, 206155). Plan:
OpenStreetMap's outline and court. Heights are measured: Flanders' open lidar of 2013-2015, above the court (23 to 24.6 m the east wing,
14.2 m the north wing, 14.8 m the hall, 10.6 m the auditorium, 6.8 m the volumes behind it). The number of teeth is counted in the
aerial; that they face north, and the lift tower's jutting top, are read from Neutelings Riedijk's photographs. The site falls from
the street, 3.3 m above the court, to about 9 m below it at the west end; it is drawn level at the court, so all five storeys show.
Left out: the small gables at the ends of the street front, the ramp, beam and letters before it.
`along` runs east to the Naamsestraat (bearing 93), `out` runs south.
"""


def draw(h):
    s = h.site(93, 50.8737, 4.69935)

    def b(a0, a1, o0, o1, base, top, rise=0, shape='', falls=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, rise, shape)
        q[5] = falls
        return q
    p = [h.part(s.ring([(12.3, -37), (20.7, -35.7), (26.1, -34.9), (25.8, -30), (12.3, -30)]), 0, 20.5),
         b(16.6, 23.4, -35.8, -30, 20.5, 23.1, 2.6, 'gabled', 93),
         h.part(s.ring([(12.3, -30), (25.9, -30), (25.5, 0), (12.3, 0)]), 0, 23), b(12.3, 25.5, 0, 2.8, 0, 21.2)]
    n = 9
    for i in range(n):
        p.append(b(13, 24.9, -30 + 30 * i / n, -30 + 30 * (i + 1) / n, 23, 24.6, 1.6, 'skillion', 183))
    p += [h.part(s.ring([(-10.4, -40.4), (12.3, -37), (12.3, -30.1), (-10.4, -31.5)]), 0, 14.2),            # north wing
          b(-16, -8.2, -32, -26, 0, 12),
          h.part(s.ring([(-30.8, -46.4), (-10, -44), (-10.4, -29.5), (-30.8, -29.5)]), 0, 10.6),            # old auditorium
          h.part(s.ring([(-55, -48.5), (-30.8, -46.4), (-30.8, -25.8), (-55, -25.9)]), 0, 6.8),
          b(-27.6, -8.3, -29.5, 4, 0, 14.8), b(-29.2, -27.6, -12, 4.1, 0, 8.9), b(-29, -27.6, -29.5, -12, 0, 14.8),  # hall
          b(-8.3, -5.6, -26, -11.7, 0, 8),
          b(-8.3, 12.3, -.7, 3.4, 0, 14.9),                                                                 # south wall of the stand
          b(10, 12.3, -9.2, 3, 0, 21.3), b(7, 10, -8.9, -4.8, 13, 18.5)]                                    # lift tower
    p += [b(a0, a1, -11.7, -.7, 0, z) for a0, a1, z in ((-8.3, -3.4, 8.9), (-3.4, -1.2, 7.9), (-1.2, 1, 6.9), (1, 3.2, 5.7), (3.2, 12.3, 4.2))]
    o = [s.ring([(-55, -48.5), (-10, -44), (-10.4, -40.4), (20.7, -35.7), (26.1, -34.9), (25.4, 2.8), (-29.2, 4.2), (-29, -25.8), (-55, -25.9)]),
         s.ring([(12.3, -30.1), (-8.2, -31.4), (-8.2, -26), (-5.6, -26), (-5.6, -11.7), (12.3, -11.7)])]
    return {'o': o, 'p': p, 'v': 235, 'g': [
        '#..#..#..#.',
        '##.##.##.##',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
