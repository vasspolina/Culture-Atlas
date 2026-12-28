"""Palazzo Mosca, Musei Civici, Pesaro: a brick palace of three storeys on Piazzetta Mosca, four ranges round two narrow courts.

Plan: OpenStreetMap (relation 19417921), checked against the region's aerials of 2019 and 2022 and Esri's of 2025; the hips and ridges are read
from those pictures. The houses joined to its back are not the museum's and are left out.
No open roof heights exist for the Marche. The eaves of the front (13.0 m above the piazzetta) are solved from a photograph that shows the whole
front, from its mapped length of 34.5 m; the solution puts the tops of the stone corners at 6.2 m and follows the eaves within 2 pixels.
Estimated: the ridges (roofs taken at about 18 degrees), the higher block at the west corner (its shadow falls on the roof beside it, so it stands
above it) and the lower range behind, and the roof of the link between the courts.

`along` runs north-east with the front, `out` south-east to the piazzetta.
"""


def draw(h):
    s = h.site(46.6, 43.91124, 12.9131)
    r, box, part = s.ring, s.box, h.part

    def lean(ring, high, low, falls):
        q = part(r(ring), low, high, high - low, 'skillion')
        q[5] = (falls + 46.6) % 360              # 0 falls north-east (along), 90 south-east (out)
        return q
    E, R = 13, 14.6
    outline = [(-15.7, 14.3), (-17.6, -12.1), (20.4, -12.2), (18.8, 14.3)]
    # front range and the two side ranges
    p = [part(box(-15.7, 18.8, 5.4, 14.3), 0, E),
         part(r([(-15.7, 5.4), (-16.7, 1.4), (-7.3, 1.4), (-7.3, 5.4)]), 0, E),
         part(r([(9.8, 1.4), (19.6, 1.4), (19.3, 5.4), (9.8, 5.4)]), 0, E)]
    f, a, b, o = 15.2, -11.5, 14.4, 9.9          # front eaves; ridge lines
    p += [lean([(-16.6, f), (19.7, f), (b, o), (a, o)], R, E, 90),
          lean([(-7.3, 5.4), (9.8, 5.4), (b, o), (a, o)], R, E, 270),
          lean([(-16.6, f), (a, o), (a, 1.4), (-17.4, 1.4)], R, E, 180),
          lean([(-7.3, 5.4), (a, o), (a, 1.4), (-7.3, 1.4)], R, E, 0),
          lean([(19.7, f), (b, o), (b, 1.4), (20.4, 1.4)], R, E, 0),
          lean([(9.8, 5.4), (b, o), (b, 1.4), (9.8, 1.4)], R, E, 180)]
    # west corner block, higher, under a hipped roof
    w = [(-16.7, 1.4), (-17.6, -12.1), (-.6, -12.3), (-.6, 1.4)]
    p += [part(r(w), 0, 13.6), part(r([(-17.5, 1.7), (-18.4, -12.6), (-.3, -12.6), (-.3, 1.7)]), 13.6, 16.1, 2.5, 'pyramidal')]
    # rear range, lower
    p += [part(r([(-.6, 1.4), (-.6, -12.3), (20.4, -12.2), (19.6, 1.4)]), 0, 11.6),
          lean([(-.6, 1.4), (20.4, 1.4), (14.4, -5.4), (-.6, -5.4)], 13.3, 11.6, 90),
          lean([(-.6, -12.6), (21.2, -12.6), (14.4, -5.4), (-.6, -5.4)], 13.3, 11.6, 270),
          lean([(20.4, 1.4), (21.2, -12.6), (14.4, -5.4)], 13.3, 11.6, 0)]
    # link between the two courts
    p += [part(box(-1.6, 5.4, 1.4, 5.4), 0, 11)]
    return {'o': [r(outline)], 'p': p, 'v': 325,
            'g': ['###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.###.#.#',
                  '####...####',
                  '#.##...##.#',
                  '#.##...##.#',
                  '####...####']}
