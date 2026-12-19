"""Darat al Funun, Jabal al-Weibdeh, Amman: Beit al Beiruti, the house the pin stands on.

Darat al Funun is a hillside compound of 1920s-1940s houses between Muhammad Ali al-Sa'di Street (above, north) and
Nadim al-Mallah Street (below, south), cut by a public stair. The pin, and OpenStreetMap's "Darat al Funun" arts-centre
node, fall on OSM way 512019474, a stone house just west of the stair below the upper street. That house is taken here
to be Beit al Beiruti (built in the 1930s by Abdul Hafith Itani al Beiruti, renovated by Nabil al-Na'uri in 2013,
since 2018 "The Museum"): the foundation's photograph of it ("9-Beit-al-Beiruti.jpg", daratalfunun.org) shows a
two-storey cube of stone, seven bays wide and three deep, arched and shuttered windows on the upper floor, a central
balcony and a smaller one to the left, a flat roof with a cornice, a stair climbing past its right side and a tall
block of flats behind it to the left; the OSM outline (16.2 by 11.8 m, the long face to the south, a 4.5 m bump at the
middle of the south face) and the Esri aerial (flat roof, the stair court to the east, the flats across the street to
the north-west) fit that view taken from the south-east. The Main Building (1918-20, the house with the semicircular
eastern end and the portico, Byzantine church in its garden) is OSM way 517282341, about 75 m to the east across the
stair, and is not drawn here.

Published: two storeys (the photograph), the plan from OSM. Estimated: ground floor 4.6 m, upper floor with its tall
arched windows 5 m, cornice to 10 m above the terrace in front; balcony sizes from the photograph. The ground falls to
the south, so the north side stands lower above the upper street; the model is drawn from the terrace on the south.
The low white roof south of the house (a terrace over lower rooms, not mapped) and the small buildings in the court to
the east are left out.

`along` runs east along the south facade (bearing 84); `out` runs south, square to it; the facade is at out = 1.95.
"""


def draw(h):
    s = h.site(84, 31.953991, 35.930024)
    part = h.part
    a0, a1, o0, o1 = -12.2, 4.0, -9.85, 1.95     # the main block
    p = []
    # The two storeys, with a string course between them and a cornice at the top.
    p.append(part(s.box(a0, a1, o0, o1), 0, 4.5))
    p.append(part(s.box(a0 - 0.15, a1 + 0.15, o0 - 0.15, o1 + 0.15), 4.5, 4.8))
    p.append(part(s.box(a0, a1, o0, o1), 4.8, 9.6))
    p.append(part(s.box(a0 - 0.3, a1 + 0.3, o0 - 0.3, o1 + 0.3), 9.6, 10.0))
    # The bump on the north side, under the same roof.
    p.append(part(s.box(-8.3, 1.25, -11.6, o0 + 0.1), 0, 9.6))
    p.append(part(s.box(-8.6, 1.55, -11.9, o0), 9.6, 10.0))
    # The central balcony on the south facade, its railing, and the smaller balcony on the left (west).
    p.append(part(s.box(-6.1, -1.55, o1, o1 + 1.3), 4.4, 4.7))
    p.append(part(s.box(-6.0, -1.65, o1 + 1.15, o1 + 1.3), 4.7, 5.7))
    p.append(part(s.box(-11.6, -8.6, o1, o1 + 0.9), 4.4, 4.7))
    p.append(part(s.box(-11.5, -8.7, o1 + 0.75, o1 + 0.9), 4.7, 5.7))
    # The ground the house covers, as OpenStreetMap outlines it (way 512019474).
    o = [[35.9298865, 31.9540672], [35.9299257, 31.9540699], [35.929924, 31.9540877], [35.9300245, 31.9540948],
         [35.9300258, 31.9540813], [35.9300557, 31.9540834], [35.9300661, 31.9539771], [35.9300102, 31.9539731],
         [35.9300126, 31.9539477], [35.9299645, 31.9539443], [35.9299622, 31.9539672], [35.9298967, 31.9539626]]
    o = [[round(x, 6), round(y, 6)] for x, y in o]
    # Its mark: the south facade, tall arched windows over the balcony line, plain windows below.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen as in the photograph, from the terrace to the south-east, looking north-west at the arched facade.
    return {'o': [o + [o[0]]], 'p': p, 'v': 340, 'g': mark}
