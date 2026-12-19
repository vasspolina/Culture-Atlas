"""Bourse de Commerce (Pinault Collection), Paris: the round former grain hall and stock exchange at Les Halles, with the
Colonne Médicis against its south-south-east side.

Nicolas Le Camus de Mézières built the ring of the Halle au Blé in 1763-67. Its open court was roofed in timber
(1783), then in iron (Bélanger, 1811). Henri Blondel rebuilt the hall as the Bourse de Commerce in 1886-89, keeping
the ring and adding the west entrance with its four-column portico, and he put up the present iron dome, slate below
and glass at the crown. The Colonne Médicis (Jean Bullant, 1570s), the last remnant of Catherine de Médicis's mansion,
stands outside the ring. Tadao Ando's 9 m concrete cylinder inside the rotunda (2017-21) cannot be seen from outside
and is not drawn.

Sources: OpenStreetMap (way 19856722 for the outline, height 20; the multipolygon for the ring building at 19.4 m with
a 1.8 m roof; parts 227149360 for the slate dome (to 34.8 m) and 1467306819-1467306828 for the glass crown, the
lantern and the west portico; way 942543401 for the base of the Colonne Médicis), French Wikipedia (Bourse de commerce,
Colonne Médicis), Ando's interview on pinaultcollection.com, and a Dezeen photograph of the ring roof and dome from the
roof (2021: low zinc ring roof, the slate dome springing straight from it, the column top beyond).
Published: building about 60 m across, rotunda 38 m, dome 35 m high (Ando); Colonne Médicis 31 m tall, 3 m across
(Wikipedia). From OpenStreetMap, kept as mapped: the outline (about 66 m across, 73 m with the portico), ring and dome
heights, the portico's columns and pediment. Estimated: the split of the ring into walls (17.6 m) and roof band, the
glass crown and lantern bases (inside the slate dome), and the column's pedestal, capital and cage heights.

Frame: origin at the centre of the dome (on the pin, 0.6 m south of it); `along` runs north, `out` runs east. The
entrance portico faces west-north-west onto rue de Viarmes, so the camera looks east, a little south of it, with the
column to the right behind the dome.
"""
import math


def draw(h):
    s = h.site(0, 48.862812, 2.342835)
    P = h.part

    def pol(deg, r):     # math angle (0 = east, counter-clockwise) and radius, as (along, out)
        t = math.radians(deg)
        return (r * math.sin(t), r * math.cos(t))

    # The outline: the ring at 33.3 m (out to its pilasters), and the portico on the west-north-west.
    pts = [pol(172 + 330 * i / 66, 33.3) for i in range(67)]          # 172 deg round to 142 deg
    pts += [pol(142, 35.0), pol(146.8, 36.9), pol(168.2, 36.6), pol(172, 34.8)]
    o = [s.ring(pts)]

    p = []
    # The ring building round the rotunda: walls to the cornice, then the low zinc roof band, in four quarters.
    for a0 in (0, 90, 180, 270):
        p.append(P(s.arc(0, 0, 20.2, 32.6, a0, a0 + 90, 12), 0, 17.6))
        p.append(P(s.arc(0, 0, 20.2, 31.8, a0, a0 + 90, 12), 17.6, 19.4))
    # The dome: slate from the ring roof, the glass crown, the lantern.
    p.append(P(s.circle(0, 0, 20.2, 48), 0, 34.8, 16.8, 'dome'))
    p.append(P(s.circle(0, 0, 15.4, 40), 28.0, 34.9, 6.5, 'dome'))
    p.append(P(s.circle(0, 0, 6.7, 24), 33.7, 36.3, 2.6, 'cone'))
    # The west entrance as mapped: the entrance bay through the ring, the portico's four columns on two pedestals,
    # and its pediment.
    p.append(P([[2.342439, 48.862979], [2.342615, 48.862934], [2.342557, 48.862834], [2.34238, 48.862879],
                [2.342439, 48.862979]], 0, 20.5, 2.5, 'gabled'))
    for r in ([[2.342413, 48.862993], [2.342443, 48.862986], [2.342425, 48.862955], [2.342395, 48.862963]],
              [[2.342364, 48.86291], [2.342394, 48.862902], [2.342376, 48.862872], [2.342346, 48.862879]]):
        p.append(P(r + [r[0]], 0, 1.5))
    for r in ([[2.34243, 48.862983], [2.342425, 48.862975], [2.342415, 48.862979], [2.342421, 48.862986]],
              [[2.342422, 48.862969], [2.342418, 48.862962], [2.342407, 48.862966], [2.342411, 48.862972]],
              [[2.342374, 48.862887], [2.342369, 48.862879], [2.342359, 48.862883], [2.342365, 48.86289]],
              [[2.342381, 48.862899], [2.342376, 48.862892], [2.342366, 48.862896], [2.342372, 48.862902]]):
        p.append(P(r + [r[0]], 0, 17.3))
    ped = [[2.342413, 48.862993], [2.342346, 48.862879], [2.342376, 48.862872], [2.342443, 48.862986]]
    p.append([[ped + [ped[0]]], 17.3, 19.3, 2.0, 'gabled', None, 1])
    # The Colonne Médicis, 31 m: pedestal, fluted shaft, capital and the iron cage on its platform.
    ca, co = -32.2, 12.0
    p.append(P(s.circle(ca, co, 2.1, 16), 0, 3.0))
    p.append(P(s.circle(ca, co, 1.5, 16), 3.0, 26.0))
    p.append(P(s.circle(ca, co, 2.1, 16), 26.0, 27.6))
    p.append(P(s.circle(ca, co, 1.3, 12), 27.6, 31.0, 3.4, 'cone'))

    g = ['....###....',
         '...#####...',
         '..#######..',
         '.#########.',
         '.#########.',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': o, 'p': p, 'v': 100, 'g': g}
