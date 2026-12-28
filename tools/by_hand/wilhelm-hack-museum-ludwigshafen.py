"""Wilhelm-Hack-Museum, Berliner Strasse 23, Ludwigshafen am Rhein: the concrete museum opened on 28 April 1979 (Hagstotz
and Kraft, Stuttgart, winners of the 1972 competition; rheinpfalz.de, wilhelmhack.museum), known for the tiled wall by
Joan Miro and Joan Gardy Artigas along its south-east side, 55 m long and 10 m high.

Measured: Rhineland-Palatinate's open LoD2 building model (DERPLP110000okpn and its small neighbours) for the outline and
the heights: museum block 17.2 to 17.5 m, two white boxes over the entrance 13.4 and 12.8 m, low wings
6.1 to 7.6 m. The state's 20 cm aerial gives the split between the long gallery block behind the Miro wall and the hall
with its six ridges of roof lights. Photographs seen: museumsportal-rlp.de, rheinpfalz.de, lokalmatador.de,
ludwigshafen-wow.de, cityrundgang.de and wilhelmhack.museum (south, east and north-east sides, and the south-west corner). Estimated: the
hall wall behind the gallery block at 15.4 m and its ridges to 16.9 m (the photographs show a step the model levels out),
the height of the raised street end and boxes above the ground (4.5 and 5 m), the piers, and the slope of the low wing's
glazed side (its width is OpenStreetMap's, way 79420929). Left out: the museum garden, the sculptures, roof plant, the
tile pattern, the plaza walls.

Frame: h.site(51.5, 49.4801, 8.44407): `along` runs north-east along the Miro wall, `out` runs south-east out of it, in
metres from the record's pin.
"""


def draw(h):
    s = h.site(51.5, 49.4801, 8.44407)
    P = [h.part(s.box(-54.7, -2.8, -8.7, 17.2), 0, 15.4),            # hall
         h.part(s.box(-54.8, -26.8, 17.2, 28.5), 0, 17.4),           # gallery block behind the Miro wall
         h.part(s.box(-26.8, 2.6, 17.2, 28.5), 4.5, 17.4),           # its street half, raised over the ground floor
         h.part(s.box(-26.8, .4, 17.2, 26.8), 0, 4.5),
         h.part(s.box(1.2, 2.6, 26.8, 28.5), 0, 4.5),                # corner pier
         h.part(s.box(-2.7, .4, -7.4, 2.9), 5, 13.4),                # white boxes over the entrance side
         h.part(s.box(-2.8, .2, 4.7, 11.8), 5, 12.8)]
    for i in range(6):                                               # roof-light ridges across the hall
        a = -51.6 + i * 7.9
        P.append(h.part(s.box(a, a + 7.7, -4.4, 15.8), 15.4, 16.9, 1.5, 'gabled'))
    P += [h.part(s.box(-54.8, -26.8, 28.5, 30.1), 0, 6.1),           # low strip under the wall
          h.part(s.box(-56.3, -54.7, 15.2, 30.0), 0, 6.3),
          h.part(s.ring([(-18.8, -8.7), (-18.8, -22.8), (-1.9, -22.8), (-2.6, -8.7)]), 0, 6.4),
          h.part(s.box(-19.7, -10.0, 28.5, 53.1), 0, 7.6)]           # low wing towards the crossing
    q = h.part(s.box(-27.4, -19.7, 30.1, 53.1), 0, 7.6, 7.2, 'skillion')
    q[5] = 231.5
    P.append(q)
    return {
        'o': [s.ring([(-54.7, -8.7), (-18.8, -8.7), (-18.8, -22.8), (-1.9, -22.8), (-2.6, -7.4), (.4, -7.4), (.4, 11.8), (-2.8, 11.8),
                      (-2.8, 17.4), (2.6, 17.4), (2.6, 28.6), (-10, 28.6), (-10, 53.1), (-27.4, 53.1), (-27.4, 30.1), (-56.3, 30.1),
                      (-56.3, 15.2), (-54.7, 15.2)])],
        'p': P,
        'v': 300,
        'g': ['###########',
              '#.##.#.##.#',
              '##.#.##.#.#',
              '#.#.##.##.#',
              '##.##.#.#.#',
              '###########',
              '.........##',
              '######...##',
              '########.##'],
    }
