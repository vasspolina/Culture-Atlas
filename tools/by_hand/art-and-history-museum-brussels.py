"""Art & History Museum, Brussels: the south wing of the Cinquantenaire Palace (G. Bordiau and Ch. Girault, built in
stages between 1880 and 1930, says the Brussels heritage inventory), with the domed rotunda of the entrance.

Measured: plan and heights, from OpenStreetMap's outline and the 1 m surface model of Flanders and Brussels (DHMV II).
Heights stand on the forecourt at the rotunda (76 m above sea level); the park on the north side lies about 4 m higher.
Bordiau wing 26 m, cloister wing 21 to 25 m, middle ranges 18 to 23 m, dome 39 m. Estimated from photographs (the
museum's own, pss-archi.eu): how the rotunda's height divides between columns, attic, drum and dome, and the statue on
top. Left out: the triumphal arch and its colonnade, which are a monument of their own, and the hall of Autoworld, which
joins this wing on the east.
`along` runs east-south-east with the Bordiau wing, `out` south-south-west; the origin is 50.8398, 4.3919.
"""
import math


def draw(h):
    s = h.site(107, 50.8398, 4.3919)
    p = []

    def b(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def r(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))
    # The rotunda: podium, columns round a core, entablature, attic, drum and dome, and the figure on it.
    a, o = -16, 107.7
    p.append(h.part(s.circle(a, o, 10.7), 0, 5.5))
    p.append(h.part(s.circle(a, o, 8.4), 5.5, 17.0))
    for i in range(12):
        t = math.radians(95 + i * 170 / 11)
        p.append(h.part(s.circle(a + 10 * math.cos(t), o + 10 * math.sin(t), .7, 8), 5.5, 17.0))
    p.append(h.part(s.circle(a, o, 10.9), 17.0, 19.5))
    p.append(h.part(s.circle(a, o, 9.9), 19.5, 24.0))
    p.append(h.part(s.circle(a, o, 7.6), 24.0, 31.5))
    p.append(h.part(s.circle(a, o, 8.2), 31.5, 32.5))
    p.append(h.part(s.circle(a, o, 7.3), 32.5, 39.0, 6.5, 'dome'))
    p.append(h.part(s.circle(a, o, .8, 8), 38.8, 43.0))
    # The cloister wing: the front with the rotunda, the long nave behind it with its raised lights.
    b(-15, -4, 87, 128.6, 0, 21)
    b(-7.8, 5, 78.5, 87, 0, 18.5)
    b(-4, 5, 87, 138.8, 0, 21.5)
    b(5, 22, 79, 139, 0, 22)
    b(9, 17, 87, 128, 22, 24.7, 2.7, 'gabled')
    b(5, 18, 139, 144.3, 0, 22.5)
    # Its four ranges round the cloister garden.
    b(22, 31.8, 93.7, 123.7, 0, 27.5, 6.5, 'gabled')
    b(22, 79, 80, 93.7, 0, 24.5, 3.5, 'gabled')
    b(22, 79, 124, 140.3, 0, 25.2, 4.2, 'gabled')
    b(71, 92.4, 93.5, 126.6, 0, 24.5, 3, 'gabled')
    b(79, 90.2, 80.1, 93.5, 0, 21.5)
    b(79, 89.5, 126.6, 140.7, 0, 21.5)
    # The middle: the range along the forecourt over its terrace, the small dome behind it.
    b(-7.4, -2, 18.5, 78.5, 0, 7)
    b(-20, -7.4, 47, 57.7, 0, 3)
    b(-2, 5, 18.5, 67, 0, 19.5)
    b(5, 29, 27, 39, 0, 20)
    b(5, 20, 39, 67, 0, 17.5)
    b(20, 29, 39, 79, 0, 18.5)
    p.append(h.part(s.circle(12.7, 53, 7.6), 17.5, 20.5, 3, 'dome'))
    b(-2, 20, 67, 79, 0, 10.5)
    # The covered court under its glass pyramid.
    b(29, 78.8, 29.5, 79.7, 0, 12)
    b(36, 70, 34.5, 75, 12, 19.5, 7, 'pyramidal')
    # The halls between it and the Bordiau wing.
    b(20, 79, 9, 19.3, 0, 22, 3, 'gabled')
    b(20, 79, 19.3, 29.5, 0, 22, 3, 'gabled')
    b(4, 24, -22.7, 27, 0, 20)
    b(9.5, 18, -20, 27, 20, 23, 1.5, 'gabled')
    b(24, 43, -13.3, 0.3, 0, 23, 4, 'gabled')
    p.append(h.part(s.arc(42.9, -6.6, .1, 6.4, -90, 90, 12), 0, 20))
    b(24, 43, -22.7, -13.3, 0, 21, 2, 'gabled')
    b(34.4, 79.4, -31.5, -21.5, 0, 21, 3, 'gabled')
    b(44.5, 80.2, -41.8, -31.5, 0, 21.5, 3, 'gabled')
    b(-10, 4, -13.5, -1, 0, 20.5, 2, 'gabled')
    # The Bordiau wing towards the park, with the glass roof over its great hall.
    b(-91.6, -88, -23.2, 2.7, 0, 9.5)
    b(-88.2, -73, -36.8, 16.9, 0, 26.7)
    b(-73, -20, -33.3, 14.8, 0, 25.5)
    b(-66, -27.5, -17.5, 1.5, 25.5, 28.5, 2.5, 'gabled')
    b(-20, -10, -35.2, 18.2, 0, 26.7)
    r([(-10, -35.1), (-3.4, -35), (-4, -23.2), (-10, -23)], 0, 26)
    b(-10, -6.6, 7.5, 18.4, 0, 26)
    o1 = [s.ring([(-88.2, -36.8), (-73, -36.6), (-73, -33.5), (-20, -33), (-20, -35.3), (-3.3, -35), (-4, -23), (34.4, -22.8), (34.5, -31.5),
                  (44.5, -32), (44.5, -41.8), (80.3, -41.8), (79, 9), (78.8, 80), (90.3, 80.1), (90.2, 93.4), (92.8, 93.5), (92.2, 126.6), (89.5, 126.6),
                  (89.3, 140.8), (18, 139.3), (18, 144.4), (5, 144.3), (5, 139), (-4, 138.8), (-4, 129), (-15, 128.6), (-15, 119), (-21.5, 117.2), (-25.2, 113.4),
                  (-26.7, 107.7), (-25.6, 102), (-21, 97.4), (-14.9, 96.3), (-14.3, 86.8), (-7.8, 86.7), (-7.4, 57.8), (-20, 57.8), (-20, 47), (-7.2, 47),
                  (-6.6, 18.4), (-20, 18.2), (-20, 15), (-73, 14.5), (-73.4, 17), (-88.3, 16.8), (-88, 2.7), (-91.6, 2.7), (-91.4, -23.3), (-88, -23.2)])]
    # Its mark: the rotunda, dome over drum over columns, between the two sides of the front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '###########',
            '#..#####..#',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': o1, 'p': p, 'v': 107, 'g': mark}
