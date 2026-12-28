"""Museum van Bommel van Dam, Keulsepoort 1, Venlo: the former post office of 1938 (year in the Dutch building register), turned into the museum by
BiermanHenket: a long brick front range under a hipped tile roof, with a great window box pushed through it, a second range going off at an angle
along the street behind, and a perforated metal box over the glass entrance where the two meet.

Plan and heights: the national lidar surface (AHN) and 3DBAG's roof faces in the frame of the drawing, with the building register's outline (pand
0983100000005739, one unit) and the state aerial; checked against photographs of the front and of the entrance. Heights are above the pavement of the
front: eaves 10.1 m, ridges 15.5 m (front), 14.4 m (its lower south end) and 15.1 m (back range), window box 16.2 m, entrance box 13.3 m.
Estimated: the underside of the entrance box, 5 m, scaled from a photograph against its measured top.
Left out: the three-storey building that carries the front range on to the north (another register entry), dormers and the roof stair of the back
range, the lean-to in the court, the window box's rounded corners.

`along` runs north (bearing 341.1) with the front from its south corner, `out` east into the building.
"""


def draw(h):
    s, w = h.site(341.1, 51.367172, 6.171335), h.site(39.4, 51.367172, 6.171335)
    r, part = s.ring, h.part
    E, R = 10.1, 15.5

    def lean(ring, falls):
        q = part(r(ring), E, R, round(R - E, 2), 'skillion')
        q[5] = falls
        return q
    walls = [(0, -.3), (43.3, -.3), (43.3, 5.1), (36.9, 5.1), (36.9, 17.4), (0, 17.4)]
    A, B = (8.7, 8.6), (36.9, 8.6)
    end = part(r([(43.3, -.3), (43.3, 5.1), (38.2, 5.1)]), E, 13.2, 3.1, 'skillion')
    end[5] = 341
    front = part(r([(0, -.3), (43.3, -.3), (38.2, 5.1), (36.9, 5.1), B, A]), E, R, 5.4, 'skillion')
    front[5] = 251
    gold = [(-5.9, 17.7), (.9, 28.6), (14.1, 20.4), (14.6, 17.7)]          # the entrance box, a wall round a roof terrace
    inner = [(-4.6, 18.3), (1.1, 27.7), (13.6, 20.0), (13.9, 18.3)]
    p = [part(r(walls), 0, E), front, end, lean([A, B, (36.9, 17.4), (0, 17.4)], 71), lean([(0, -.3), A, (0, 17.4)], 161),
         # the lower south end
         part(s.box(-5, 11, 1.9, 17.1), 0, 14.4, 4.3, 'hipped'),
         # the back range
         part(w.box(24.7, 73.4, .5, 13.1), 0, 15.1, 5.0, 'hipped'),
         # window box through the front roof, and the lantern behind it
         part(s.box(21.3, 34.6, -2.2, 9.3), 10.6, 16.2), part(s.box(5.4, 8.7, 11, 19.8), 10, 13.3),
         # entrance: glass, then the box
         part(r([(-4.7, 17.1), (1.8, 27.9), (13.2, 20.9), (13.2, 17.1)]), 0, 5), part(r(gold), 5, 10.1)]
    for i in range(4):
        j = (i + 1) % 4
        p.append(part(r([gold[i], gold[j], inner[j], inner[i]]), 10.1, 13.3))
    o = [(0, -.3), (43.3, -.3), (43.3, 5.1), (36.9, 5.1), (36.9, 17.4), (14.6, 17.4), (14.1, 20.4)]
    back = [w.at(a, b) for a, b in [(24.7, .5), (73.4, .5), (73.4, 13.1), (24.7, 13.1)]]
    ring = [s.at(*q) for q in o] + back + [s.at(*q) for q in [(.9, 28.6), (-5.9, 17.7), (-5, 17.1), (-5, 1.9), (0, 1.9)]]
    return {'o': [ring + [ring[0]]], 'p': p, 'v': 48,
            'g': ['.....#####.',
                  '.....#...#.',
                  '.#####...##',
                  '######...##',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#..#..#..##',
                  '#..#..#..##',
                  '###########']}
