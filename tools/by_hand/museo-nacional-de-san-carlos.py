"""Museo Nacional de San Carlos, the palace of the count of Buenavista, Mexico City (attributed to Manuel Tolsa, 1798 to 1805).

Plan: OpenStreetMap's outline (the curved recess of the street front, the oval patio, the portico to the garden), which
an aerial photograph (Esri World Imagery) confirms; the aerial also gives the long skylight over the garden wing.
Photographs on Wikimedia Commons show the street front ("Fachada del Museo Nacional de San Carlos 01" and "03"), the
garden front with its columned portico ("parte trasera") and the oval patio ("MNSC, patio oval"). No height is published:
the cornice is estimated at 11.5 m from the known width of the recess and a passer-by on the pavement, the balustrade
at 1.2 m more, the portico at 5.6 m from the garden front. The mapped annex on the east, round a second court, shares the
address but not the palace's front, and is left out. `e` runs east and `n` north of the pin.
"""
import math


def draw(h):
    s = h.site(90)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    part = h.part
    front = [(16.4, 26.7), (2.8, 29.8), (2.3, 27.7), (1.4, 26.4), (-0.0, 26.0), (-16.4, 29.5), (-17.7, 30.4), (-18.3, 32.0),
             (-17.8, 34.5), (-25.9, 35.4)]
    body = front + [(-41.0, 1.8), (-38.3, 0.6), (-38.5, -0.5), (7.4, -10.9)]
    oval = [(-5.0, 23.0), (-8.4, 24.1), (-12.1, 24.4), (-14.9, 24.2), (-17.5, 23.1), (-19.6, 21.2), (-21.0, 18.7), (-21.5, 15.9),
            (-21.0, 13.1), (-19.7, 10.7), (-17.6, 8.7), (-15.6, 8.0), (-12.0, 7.0), (-8.5, 6.5), (-6.8, 6.7), (-5.3, 7.3), (-3.0, 8.8),
            (-1.3, 11.0), (-0.4, 13.6), (-0.4, 16.4), (-1.2, 19.1), (-2.9, 21.3)]
    cx, cy = -11.0, 15.4
    p = [[[q(*body), q(*oval)], 0, 11.5, 0, '', None, 0]]

    # Balustrades: along the street front, and round the oval patio.
    def rail(p0, p1, top=12.7, w=.5):       # `w` thick, on the building's side of the line
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        d = math.hypot(dx, dy)
        nx, ny = dy / d * w, -dx / d * w
        p.append(part(q(p0, p1, (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)), 11.5, top))
    # The dressed front is seven bays wide; the plain ends beyond it have no balustrade.
    dressed = [(8.2, 28.6)] + front[1:-1] + [(-23.0, 34.7)]
    for a, b in zip(dressed, dressed[1:]):
        rail(a, b)
    wide = [(cx + (e - cx) * 1.05, cy + (n - cy) * 1.05) for e, n in oval]
    p.append([[q(*wide), q(*oval)], 11.5, 12.6, 0, '', None, 0])
    # The balustrade of the garden front.
    rail((-38.5, -0.5), (7.4, -10.9))
    # The raised panel over the middle of the front, with the museum's name under it.
    p.append(part(q((-4.9, 27.05), (-11.5, 28.45), (-11.65, 27.7), (-5.05, 26.3)), 11.5, 13.1))
    # Vases on the posts of the front.
    for e, n in ((7.8, 28.2), (3.2, 29.2), (0.2, 25.6), (-4.7, 26.6), (-11.8, 28.1), (-16.2, 29.0), (-18.0, 33.9),
                 (-22.6, 34.2)):
        p.append(part(q((e - .35, n - .35), (e + .35, n - .35), (e + .35, n + .35), (e - .35, n + .35)), 12.7, 13.8, .7, 'pyramidal'))
    # The portico on the garden side: a terrace, columns, and a balcony on top.
    def px(t, w):       # t metres along the garden front from its west end, w metres out from it
        return (-20.5 + t * .975 - w * .222, -4.6 - t * .222 - w * .975)
    p.append(part(q(px(0, 0), px(10, 0), px(10, 2.9), px(0, 2.9)), 0, 1.1))
    p.append(part(q(px(0, 0), px(10, 0), px(10, 2.9), px(0, 2.9)), 5.0, 6.4))
    for t in (.4, 3.2, 4.1, 5.9, 6.8, 9.6):
        p.append(part(q(px(t - .3, 2.2), px(t + .3, 2.2), px(t + .3, 2.8), px(t - .3, 2.8)), 1.1, 5.0))
    # The long skylight over the garden wing.
    p.append(part(q((-35.2, 8.4), (-17.3, 4.2), (-18.4, -0.6), (-36.6, 3.7)), 11.5, 13.0, .8, 'gabled'))
    outline = q(*(front + [(-41.0, 1.8), (-38.3, 0.6), (-38.5, -0.5), (-20.5, -4.6), (-21.1, -7.3), (-11.3, -9.5), (-10.7, -6.8), (7.4, -10.9)]))
    # The street front: two wings, the hollow between them, and the door in its middle.
    mark = ['##.......##',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline, q(*oval)], 'p': p, 'v': 167, 'g': mark}
