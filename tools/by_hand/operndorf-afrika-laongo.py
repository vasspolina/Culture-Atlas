"""Operndorf Afrika (Opera Village), Laongo: what stands of Francis Kéré's village for Christoph Schlingensief.

Three school wings under arched metal roofs, a broken ring of small houses and workshops with tilted roofs, and the
clinic to the east under three low pyramid roofs. The theatre meant for the middle of the ring has not been built and is
not drawn. Places and roof sizes are OpenStreetMap's (its houses lie about 5 m east of where the satellite view, Esri
World Imagery, has them). The rooms under the school roofs are from the architect's plan; the two-storey house is from
the architect's section, whose scale bar gives 7.3 m to the high roof and 8.6 m to the wind tower. The other heights are
estimated from doors and people in the architect's photographs: school roofs 5 to 6.9 m, single houses 3.4 to 5 m, clinic
4.9 m. Which houses have two storeys is judged from the split roofs on the satellite view. One building south of the
school and the latrines are left out, and one mapped house that the satellite view does not show.
`along` runs east and `out` south from the pin; corners are given as metres east and north.
"""
import math

CENTRE = (40, 38)       # the middle of the ring, where the theatre was to stand


def draw(h):
    s = h.site(90)
    p = []

    def ring(pts):
        return s.ring([(x, -y) for x, y in pts])

    class Roof:
        """A roof's four corners: u runs 0..1 along the long side, w runs 0..1 across; quad() takes metres in from each edge."""
        def __init__(self, c):
            if math.dist(c[0], c[1]) < math.dist(c[1], c[2]):
                c = c[1:] + c[:1]
            self.c = c
            self.long, self.wide = math.dist(c[0], c[1]), math.dist(c[1], c[2])

        def at(self, u, w):
            a, b, c, d = self.c
            return tuple((a[i] * (1 - u) + b[i] * u) * (1 - w) + (d[i] * (1 - u) + c[i] * u) * w for i in (0, 1))

        def quad(self, u0, u1, w0, w1):
            L, W = self.long, self.wide
            return ring([self.at(u / L, w / W) for u, w in ((u0, w0), (u1, w0), (u1, w1), (u0, w1))])

    # THE SCHOOL: classrooms standing apart on a plinth, a beam round them, and one arched roof over all.
    schools = ([(-45.2, -12.2), (-15.2, 5.0), (-9.7, -4.6), (-39.7, -21.8)], (0.30, 0.74)), \
              ([(-52.1, -48.9), (-16.8, -23.9), (-23.1, -14.9), (-58.4, -40.0)], (0.17, 0.47, 0.78)), \
              ([(-28.0, -45.7), (17.6, -36.1), (15.2, -24.8), (-30.4, -34.4)], (0.18, 0.47, 0.80))
    for c, rooms in schools:
        r = Roof(c)
        L, W = r.long, r.wide
        p.append(h.part(r.quad(0.6, L - 0.6, 0.4, W - 0.4), 0, 0.7))
        for f in rooms:
            p.append(h.part(r.quad(f * L - 4.8, f * L + 4.8, 1.7, W - 1.7), 0.7, 4.4))
        for u in (1.6, L - 2.2):
            for w in (1.7, W - 2.3):
                p.append(h.part(r.quad(u, u + 0.6, w, w + 0.6), 0.7, 4.4))
        p.append(h.part(r.quad(1.4, L - 1.4, 1.5, W - 1.5), 4.4, 4.9))
        p.append(h.part(r.quad(0, L, 0, W), 4.9, 6.9, 1.8, 'round'))

    # THE RING: brick rooms under a tilted roof on posts, high towards the middle of the village.
    houses = [
        [(-7.4, 71.3), (3.5, 69.8), (2.8, 64.6), (-8.1, 66.2)], [(-0.5, 85.5), (2.1, 89.7), (10.8, 84.3), (8.2, 80.1)],
        [(9.6, 95.0), (13.9, 99.1), (20.5, 92.1), (16.2, 88.1)], [(73.0, 83.4), (80.1, 90.7), (83.4, 87.5), (76.3, 80.2)],
        [(78.9, 77.9), (86.8, 84.4), (89.7, 80.8), (81.8, 74.3)], [(87.2, 60.4), (96.3, 62.6), (97.4, 58.0), (88.3, 55.8)],
        [(89.6, 38.9), (90.8, 42.6), (98.4, 40.1), (97.2, 36.3)], [(86.5, 28.1), (93.5, 25.0), (91.5, 20.3), (84.4, 23.3)],
        [(27.8, -18.5), (33.8, -16.1), (38.0, -26.5), (31.9, -29.0)], [(34.9, -12.9), (39.5, -11.0), (43.2, -20.0), (38.7, -21.9)],
        [(39.9, -7.9), (44.7, -5.5), (49.7, -15.1), (44.9, -17.6)], [(48.3, -4.1), (52.4, -1.0), (59.0, -9.9), (55.0, -12.9)],
        [(55.9, 0.6), (60.9, 5.5), (68.8, -2.5), (63.8, -7.4)], [(60.9, 5.5), (64.9, 9.2), (72.4, 1.2), (68.8, -2.5)],
        [(72.4, 1.2), (76.6, 5.6), (85.1, -3.2), (80.7, -7.6)], [(84.7, 10.5), (91.1, 2.4), (86.2, -1.5), (79.8, 6.7)],
        [(-39.2, 32.6), (-29.9, 36.3), (-27.6, 30.6), (-36.9, 26.9)]]
    tall = [[(-4.7, 76.1), (-2.9, 81.1), (7.1, 77.5), (5.3, 72.5)], [(87.7, 31.8), (89.1, 35.6), (97.1, 32.6), (95.7, 28.9)],
            [(88.7, 52.4), (96.7, 53.9), (97.6, 49.3), (89.6, 47.7)]]

    def facing(c):
        """The roof with u = 0 at the end nearer the middle, and the bearing it falls along."""
        r = Roof(c)
        if math.dist(r.at(0, .5), CENTRE) > math.dist(r.at(1, .5), CENTRE):
            r.c = r.c[2:] + r.c[:2]
        (x0, y0), (x1, y1) = r.at(0, .5), r.at(1, .5)
        return r, round(math.degrees(math.atan2(x1 - x0, y1 - y0)) % 360)

    for c in houses:
        r, fall = facing(c)
        L, W = r.long, r.wide
        p.append(h.part(r.quad(1.4, L - 0.8, 0.7, W - 0.7), 0, 3.5))
        p.append([[r.quad(0, L, 0, W)], 3.5, 5.0, 1.4, 'skillion', fall, 0])
    for c in tall:
        r, fall = facing(c)
        L, W = r.long, r.wide
        p.append(h.part(r.quad(1.4, L - 0.8, 0.5, W - 0.9), 0, 5.3))
        p.append([[r.quad(0, L, 0, W)], 5.3, 7.2, 1.7, 'skillion', fall, 0])
        p.append(h.part(r.quad(1.5, 2.5, 0.8, W - 1.2), 7.0, 8.4))                   # the wind tower and its own roof
        p.append(h.part(r.quad(0.9, 3.1, 0.4, W - 0.8), 8.4, 8.6))

    # THE CLINIC: three blocks round shaded courts, each under a low pyramid.
    for c in ([(160.4, -14.2), (175.4, -15.2), (174.8, -26.9), (160.3, -26.0)], [(175.9, -9.4), (189.5, -10.0), (188.8, -22.4), (175.3, -21.6)],
              [(174.7, -22.2), (192.3, -22.8), (191.7, -35.9), (174.4, -35.1)]):
        r = Roof(c)
        p.append(h.part(r.quad(0.8, r.long - 0.8, 0.8, r.wide - 0.8), 0, 3.6))
        p.append(h.part(ring(c), 3.6, 4.9, 1.1, 'pyramidal'))

    clinic = [(160.4, -14.2), (175.6, -15.2), (175.9, -9.4), (189.5, -10.0), (188.8, -22.6), (192.3, -22.8), (191.7, -35.9), (174.4, -35.1), (174.8, -26.9), (160.3, -26.0)]
    # Its mark: a school wing seen from its end, the arched roof on its two posts.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#..#.#.#..#',
            '.#########.',
            '.#.#####.#.',
            '.#.#####.#.',
            '.#.#####.#.',
            '###########']
    # Opens from the west-southwest: the school in front, the ring of houses beyond.
    return {'o': [ring(c) for c, _ in schools] + [ring(c) for c in houses + tall] + [ring(clinic)], 'p': p, 'v': 55, 'g': mark}
