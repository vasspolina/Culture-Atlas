"""Govett-Brewster Art Gallery and Len Lye Centre, 42 Queen Street, New Plymouth.

Two buildings joined. The gallery is the former Regent cinema, converted by Terry Boon (opened 1970) and extended by
Boon Cox Goldsmith Jackson (1998). The Len Lye Centre by Andrew Patterson of Pattersons Associates (opened 25 July
2015) stands to its south on the corner of Queen Street and Devon Street West: about 3,000 m2 behind a curtain of
curved precast concrete columns clad in polished stainless steel, 14 m high (published: Dezeen, ArchitectureNow,
Graphisoft case study).

Sources: OpenStreetMap way 1099645155 (named, wikidata Q5589805; no mapped file, outline taken from the OSM API), Esri
World Imagery at zoom 19 (the column teeth on the Queen Street and Devon Street faces, the gallery's raised hall roof
to the north, a low strip along the car park on the west). The column positions follow the mapped outline: eight on
Queen Street, one on the corner, eight on the Devon Street face and three where it turns west. Published: the 14 m
columns. Estimated from the imagery: the 15.5 m roof box on the centre, the gallery at 7 m with its hall at 11 m and a lantern to 12.5 m,
the west strip at 6 m.

`along` runs up Queen Street to the north-north-west (bearing 339) from the pin; `out` runs east-north-east toward
Queen Street. The column face is at out = 14 to 16, the Devon Street face at along = -25 to -27, the gallery from
along = 6 to 24 and the west edge at out = -15.4.
"""


def draw(h):
    s = h.site(339, -39.058653, 174.070016)
    part = h.part
    p = []

    # The column curtain: a sawtooth ring, from the gallery's corner on Queen Street round to the car park.
    teeth = [(6.0, 16.4), (6.1, 15.6)]
    for i in range(8):                                   # Queen Street
        d = 3.37 * i
        teeth += [(4.0 - d, 13.8), (1.6 - d, 15.9), (0.6 - d, 14.5)]
    teeth += [(-23.2, 14.0), (-25.5, 16.0), (-26.9, 14.7)]   # the corner column
    for j in range(1, 9):                                # Devon Street
        o = 14.7 - 3.41 * j
        teeth += [(-25.2, o + 1.5), (-26.9, o), (-25.6, o - 1.0)]
    for a in (-22.6, -18.8, -15.7):                      # turning west
        teeth += [(a - 1.7, -12.2), (a, -13.6), (a + 1.0, -13.0)]
    teeth += [(-14.6, -12.8), (-14.6, -10.9), (6.0, -10.9)]
    p.append(part(s.ring(teeth), 0, 14.0))
    # A raised box on the centre of the roof.
    p.append(part(s.box(-19, 1, -4, 10), 14.0, 15.5))

    # The low strip on the car park side, the whole length of both buildings.
    p.append(part(s.box(-14.6, 36.2, -15.4, -10.9), 0, 6.0))

    # The gallery in the old cinema: a two-storey block with the hall rising in its middle.
    gallery = [(6.0, -10.9), (6.0, 16.4), (23.8, 16.4), (23.8, 15.3), (23.5, 15.3), (23.3, 0.4), (24.0, 0.3),
               (24.0, -0.7), (22.4, -0.7), (22.5, -8.4), (21.2, -8.2), (21.2, -10.9)]
    p.append(part(s.ring(gallery), 0, 7.0))
    p.append(part(s.box(8, 20, -6, 12), 7.0, 11.0))
    p.append(part(s.box(11, 17, 0, 7), 11.0, 12.5, 1.0, 'hipped'))   # the lantern seen on the hall roof

    outline = [(36.2, -15.5), (36.2, -10.9)] + gallery[::-1][:-1] + teeth[2:-2] + [(-14.6, -12.8), (-12.7, -15.2)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 294,
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
