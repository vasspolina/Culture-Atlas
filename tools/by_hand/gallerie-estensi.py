"""Gallerie Estensi, Modena: the Galleria Estense on the top floor of the Palazzo dei Musei.

The Palazzo dei Musei was built in 1764-1771 for Duke Francesco III d'Este as the Grande Albergo dei Poveri, to a
design by Pietro Termanini, on the site of the Este arsenal and the Augustinian convent. Ercole III made it the
Albergo delle Arti in 1788. The Este collections moved in after 1868, and the Galleria Estense has been there since
1894. The Comune bought the building in 1881 and put the Museo Civico, the Archivio Storico and the Biblioteca
Poletti in it. The Biblioteca Estense is also there. The long brick front of three storeys (a tall ground floor, a
piano nobile with pedimented windows and a row of attic windows under the cornice, a central arched portal) faces
north-north-east onto Largo Porta Sant'Agostino. The church of Sant'Agostino adjoins it at the east end. Behind the
front, stuccoed ranges stand higher than the front range round the northern courtyard (the reception court). The
west wing holds a glass-roofed court (the Lapidario Romano) and the gallery's skylit halls. The garden courtyard with
the statue of Borso d'Este lies against the south side. Its other three sides, and the courtyard beyond it, belong to
the former Ospedale Estense (OSM way 167170351), a separate building, and are left out.

Sources: OpenStreetMap relation 1640895 (Palazzo dei Musei, with its courtyard, way 109896698), used as it is for
the outline. Bing aerial imagery (zoom 19), shifted by about 5 m to agree with OSM, for the ranges, ridges, skylights
and the glass roof. Commons photographs: the front from Largo Porta Sant'Agostino, seen from the north-east and
head-on, and the garden courtyard (three storeys and an attic round porticoes). Wikipedia (it) for the history. No
heights are published. These are estimates from the photographs: front range 19 m to the cornice and 23 m to the
ridge; the higher ranges round the northern courtyard 22 m and 26.5 m; the south side 17 m and 21 m; the glass roof
of the Lapidario Romano at 13 m.

Frame: origin at the north-west corner of the front (OSM node, 44.648403, 10.920545). `along` runs east-south-east
along the front (bearing 112.6) to the church at along 77.7. `out` runs south-south-west into the building, to its
south side at out 65 to 75. The pin (44.64807, 10.92117) falls at along 60, out 15, on the front range.
"""


def draw(h):
    s = h.site(112.6, 44.648403, 10.920545)
    P = h.part
    parts = []

    def rng(a0, a1, o0, o1, eave, ridge, base=0, shape='hipped'):
        parts.append(P(s.box(a0, a1, o0, o1), base, ridge, ridge - eave, shape))

    # northern block (the OSM Palazzo dei Musei), round the reception courtyard (along 33-50, out 22-47)
    rng(0, 77.7, 0, 14, 19, 23)                 # front range on Largo Porta Sant'Agostino
    rng(0, 12, 0, 75.4, 19, 23)                 # outer range of the west wing
    rng(12, 24, 14, 40, 19, 22.5)               # west wing, middle, with the gallery's skylights
    parts.append(P(s.box(12, 24, 40, 63), 0, 13))            # the glass-roofed court of the Lapidario Romano
    rng(12, 22.2, 63, 75.4, 19, 22.5)
    # the higher ranges round the court
    rng(22, 64, 14, 22, 22, 26.5)
    rng(22, 57.9, 46.6, 58.5, 22, 26.5)
    rng(22, 33, 14, 58.5, 22, 26.5)
    rng(50.2, 64, 14, 57.2, 22, 26.5)
    rng(64, 73.1, 8.7, 50, 19, 23)              # east range beside the church
    rng(64, 77.7, 0, 8.7, 19, 23)
    parts.append(P(s.ring([(61.9, 57.2), (77.7, 57.4), (77.9, 68.8), (61.9, 68.7)]), 0, 15))  # low block, south-east
    # the south side: the ranges the Museo Civico runs round, on the north side of the garden courtyard
    rng(22.2, 36.8, 58.5, 72.4, 17, 21)
    rng(36.8, 57.9, 58.5, 65.3, 17, 19.5)

    # outline: OSM relation 1640895 as it is
    o = [s.ring([(0, 0), (40.5, -0.2), (77.7, -0.1), (77.6, 8.6), (73.2, 8.7), (73.1, 21.1), (72.8, 50.0),
                 (64.4, 50.0), (64.3, 57.2), (77.7, 57.4), (77.9, 68.8), (61.9, 68.7), (61.9, 58.5), (57.9, 58.5),
                 (58.0, 65.3), (36.8, 65.3), (36.8, 72.4), (22.2, 72.5), (22.2, 75.5), (-0.3, 75.4)])]

    g = ['...#####...',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '#.##...##.#',
         '#.##...##.#',
         '###########']

    # the camera looks south-south-west at the front, from a little east of it, as the photographs do
    return {'o': o, 'p': parts, 'v': 210, 'g': g}
