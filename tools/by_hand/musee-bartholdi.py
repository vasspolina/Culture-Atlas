"""Musee Bartholdi, Colmar: the sculptor's birthplace, a town house round a court at 30 rue des Marchands: the street wing with a
high roof, the main wing on the west of the court with the entrance in a small projection, a narrower wing on the east, and a low
range with a slate pavilion roof closing the court at the back.

Measured: the plan, OpenStreetMap's outline (the cadastre's); every height, from IGN's LiDAR HD surface. Street wing: eaves 12 m, ridge
19.3. West wing: lower roof slope to 12, then 15.8 on the party wall. East wing: 11.5 rising to 15.5. Back range 4.6 and 7.3,
pavilion 9.3. Seen: the court, in a photograph on the museum's own site, and IGN's aerial.
Estimated: the eaves of the west and east wings on the court (8.8 m; the surface model blurs the foot of the steep slope) and the exact
corners of the pavilion. The street front was not seen in a photograph. The monument in the court and the dormers are left out.

`along` runs along the street eastward (bearing 123), `out` runs from the street to the back of the court.
"""


def draw(h):
    B = 123
    s = h.site(B, 48.076617, 7.357573)
    b, r, part = s.box, s.ring, h.part

    def slope(pts, eave, ridge, down):
        q = part(r(pts), eave, ridge, ridge - eave, 'skillion')
        q[5] = down % 360
        return q

    R = -14.0
    p = [  # street wing
         part(r([(-7.7, -19.9), (4.3, -19.9), (5.4, -8.8), (-7.7, -8.9)]), 0, 12),
         slope([(-7.7, -19.9), (4.3, -19.9), (4.9, R), (-7.7, R)], 12, 19.3, B - 90),
         slope([(-7.7, R), (4.9, R), (5.4, -8.8), (-7.7, -8.9)], 12, 19.3, B + 90),
         # main wing: walls, steep lower slope, upper slope to the party wall
         part(r([(-7.7, -8.9), (-2.7, -8.9), (-2.4, 16.9), (-8.7, 16.9), (-7.6, 10.7)]), 0, 8.8),
         slope([(-3.6, -8.9), (-2.7, -8.9), (-2.4, 16.9), (-3.3, 16.9)], 8.8, 12, B),
         part(r([(-7.7, -8.9), (-3.6, -8.9), (-3.3, 16.9), (-8.7, 16.9), (-7.6, 10.7)]), 8.8, 12),
         slope([(-7.7, -8.9), (-3.6, -8.9), (-3.3, 16.9), (-8.7, 16.9), (-7.6, 10.7)], 12, 15.8, B),
         part(b(-3, -1.2, -3.8, -0.5), 0, 9.2),
         slope([(-3.4, -3.8), (-1.2, -3.8), (-1.2, -0.5), (-3.4, -0.5)], 9.2, 12, B),
         # east wing
         part(r([(9.4, -2.8), (12.7, -2.7), (15, -2.1), (15.8, 6.6), (14.7, 17), (8.9, 17), (9, 12)]), 0, 8.8),
         slope([(9.4, -2.8), (10.2, -2.8), (9.8, 12), (9.7, 17), (8.9, 17), (9, 12)], 8.8, 11.5, B + 180),
         part(r([(10.2, -2.8), (12.7, -2.7), (15, -2.1), (15.8, 6.6), (14.7, 17), (9.7, 17), (9.8, 12)]), 8.8, 11.5),
         slope([(10.2, -2.8), (12.7, -2.7), (15, -2.1), (15.8, 6.6), (14.7, 17), (9.7, 17), (9.8, 12)], 11.5, 15.5, B + 180),
         # back range and its pavilion
         part(b(-2.5, 9, 11.7, 17), 0, 4.6),
         part(b(-2.5, 9, 13.8, 17), 4.6, 7.3),
         part(b(0.4, 6.8, 11.7, 17), 4.6, 6.7),
         part(b(0.4, 6.8, 11.7, 17), 6.7, 9.3, 2.6, 'hipped')]
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#...#.#',
            '#####...###']
    o = r([(-7.7, -19.9), (4.3, -19.9), (5.4, -8.8), (-2.7, -8.9), (-2.6, -3.8), (-1.2, -3.8), (-1.2, -0.5), (-2.5, -0.5), (-2.4, 11.7), (9, 11.7),
           (9.4, -2.8), (12.7, -2.7), (15, -2.1), (15.8, 6.6), (14.7, 17), (-8.7, 16.9), (-7.6, 10.7)])
    # From the street over the front roof into the court.
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
