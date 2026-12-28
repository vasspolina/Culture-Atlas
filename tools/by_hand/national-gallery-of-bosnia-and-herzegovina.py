"""National Gallery of Bosnia and Herzegovina, Sarajevo: the Salom family's department store of about 1912, believed to be by Josip Vancas (the
gallery's own site); two tall storeys on a rounded street corner, with a balcony over the corner door and a square dome over the west front.

The whole building is the gallery's (raport.ba, 2024). OpenStreetMap draws its north wing 8 m too short: dated aerials and the photographs show it
running on to 22 m, with one roof. The west front's length (23 m) is from two aerials.
Solved from two photographs taken together (two cameras, 3 pixels of error; no open height survey exists here), scaled on that length: ledge over the
ground floor 5.4 m, main cornice 12.6 m, balustrade 13.5 m, dome from 16 to 20.5 m, corner gable 16.3 m; about 0.5 m either way.
Estimated: the raised metal roof behind the balustrade (its step from its shadow), the depth of the wings (from the aerials), the roof light.
Left out: urns, pilasters, mouldings, the small gable over the west front, dormers.

`along` runs east (bearing 86) and `out` south, along the west front; (0, 0) is where the two street fronts would meet if the corner were square.
"""
import math


def draw(h):
    q = h.site(86, 43.857778, 18.424444)
    lon, lat = q.at(-5.3, -12.6)
    s = h.site(86, lat, lon)
    p = []
    g = math.radians(-6)          # the north front is not square to the west one

    def n(t, e):
        """A point t metres along the north front, e metres out from it."""
        return (t * math.cos(g) + e * math.sin(g), t * math.sin(g) - e * math.cos(g))

    def corner(r, e):
        """The rounded corner, from the west front round to the north one, e metres out from the walls."""
        a, b, c = (-e, r), (-e, -e), n(r, e)
        k = [i / 8 for i in range(9)]
        return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]) for t in k]

    def ell(e, back=0):
        """The L of the two wings, its street walls moved out by e."""
        return [(11.5 - back, 23), (-e, 23)] + corner(7, e) + [n(22, e), (22, 9.5 - back - 2.3), (11.5 - back, 10.6 - back)]

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    wall(ell(0), 12)
    wall(ell(.6), 12.6, 12)
    # the balustrade along the two streets, and the roof raised behind it
    e = [(0, 23)] + corner(7, 0) + [n(22, 0)]
    i = [(.5, 23)] + corner(7, -.5) + [n(22, -.5)]
    wall(e + i[::-1], 13.5, 12.6)
    wall([(11.5, 23), (2.6, 23), (2.6, 2.9), n(22, -3), (22, 7.2), (11.5, 10.6)], 13.4, 12.6)
    wall([(8.2, 10.8), (11.4, 10.8), (11.4, 17), (8.2, 17)], 14.6, 13.4)
    # the corner's gable and balcony
    c, d = corner(7, 0), corner(7, -.7)
    wall(c[3:6] + d[3:6][::-1], 15.4, 12.6)
    w = [(c[4][0] + (x[0] - c[4][0]) * .55, c[4][1] + (x[1] - c[4][1]) * .55) for x in (c[3], c[5], d[5], d[3])]
    wall(w, 16.3, 15.4)
    wall(c[2:7] + corner(7, 1.5)[2:7][::-1], 6.6, 5.4)
    # the dome over the west front
    wall([(1.4, 9.6), (7.6, 9.6), (7.6, 15.8), (1.4, 15.8)], 15.8, 12.6)
    wall([(1, 9.2), (8, 9.2), (8, 16.2), (1, 16.2)], 16.2, 15.8)
    p.append(h.part(s.box(1.3, 7.7, 9.5, 15.9), 16.2, 20.5, 4.3, 'dome'))
    return {'o': [s.ring(ell(0))], 'p': p, 'v': 125,
            'g': ['.......##..',
                  '...#..####.',
                  '..###.####.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.##.#.#.##',
                  '#.##.#.#.##']}
