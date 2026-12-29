"""Suan Pakkad Palace, Si Ayutthaya Road, Bangkok: the old Thai houses on posts and the Lacquer Pavilion.

From photographs on Commons (category "Suan Pakkad Palace") and Flickr, for the pavilion, the house that faces the lawn, a gabled
house and the red-roofed house beside the pavilion, and from Esri World Imagery at several dates, in which each roof can be told
from the trees. OpenStreetMap maps only the garden wall and one crude square (way 1410385850), so the plan is measured from the
aerial pictures, to about 1.5 m. No height is published. Estimated from the photographs: house floors about 2.8 m up, eaves
6 m, ridges 9 m; the pavilion 8.7 m. The three houses along the west wall and the one by the street are seen only from above and take the
same heights. Not drawn, because no photograph of their outside was found: the large hipped hall in the northeast of
the garden, and the long modern Chumbhot-Pantip building on its east side.
The frame is set at the pin: along runs north and out runs east; each house has its own frame turned to its ridge.
"""
import math


def draw(h):
    la, lo = 13.756836, 100.537122
    k = 111320 * math.cos(math.radians(la))
    P = h.part
    p, o = [], []

    def house(e, n, bearing, L, W, floor=2.8, eave=6.0, ridge=9.0, posts=0, inset=1.0):
        s = h.site(bearing, la + n / 111320, lo + e / k)
        l, w = L / 2, W / 2
        if posts:
            for i in range(posts):
                a = -l + .5 + i * (L - 1) / (posts - 1)
                for q in (-w + .5, w - .5):
                    p.append(P(s.box(a - .22, a + .22, q - .22, q + .22), 0, floor))
        else:
            p.append(P(s.box(-l + inset, l - inset, -w + inset, w - inset), 0, floor))
        p.append(P(s.box(-l + .3, l - .3, -w + .3, w - .3), floor, eave - .3))
        p.append(P(s.box(-l - .5, l + .5, -w - .5, w + .5), eave - .3, eave + .1))         # the skirt roof
        p.append(P(s.box(-l + .4, l - .4, -w + .8, w - .8), eave + .1, ridge, ridge - eave - .7, 'gabled'))
        o.append(s.box(-l, l, -w, w))

    house(-6.4, -7.7, 117, 14.5, 8.4, posts=6)              # the house with the veranda, facing the lawn
    house(-5.6, 5.8, 27, 12.5, 4.6)                         # two side by side behind it
    house(-0.6, 3.4, 27, 12.5, 4.6)
    house(9.0, 19.0, 117, 12.5, 6.8)                        # by the street
    house(-15.4, 13.6, 27, 10.5, 7.2)                       # along the west wall
    house(-14.4, 23.7, 112, 9.8, 7.6)
    house(-24.6, 4.0, 27, 11.0, 7.0)
    house(-10.8, -49.4, 102.5, 17.5, 6.4, floor=1.8, eave=4.6, ridge=7.8)      # red roof, beside the pavilion
    # the Lacquer Pavilion: open posts, gallery round the cella, steep gable to the lawn
    s = h.site(27, la - 43.2 / 111320, lo - 25.3 / k)
    for a in (-3.9, -1.3, 1.3, 3.9):
        for q in (-3.0, -1.1, 1.1, 3.0):
            if abs(a) > 3 or abs(q) > 2:
                p.append(P(s.box(a - .18, a + .18, q - .18, q + .18), 0, 2.4))
    p += [P(s.box(-4.2, 4.2, -3.3, 3.3), 2.4, 4.7),
          P(s.box(-4.8, 4.8, -3.9, 3.9), 4.7, 5.0), P(s.box(-4.2, 4.2, -3.2, 3.2), 5.0, 5.5),
          P(s.box(-3.6, 3.6, -2.3, 2.3), 5.5, 8.7, 3.2, 'gabled')]
    o.append(s.box(-4.2, 4.2, -3.3, 3.3))
    return {'o': o, 'p': p, 'v': 205, 'g': [
        '.....#.....',
        '....###....',
        '....#.#....',
        '...#####...',
        '..#.....#..',
        '.#########.',
        '..#.#.#.#..',
        '..#######..',
        '..#.#.#.#..',
        '..#.#.#.#..']}
