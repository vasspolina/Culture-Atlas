"""CEAAC (Centre europeen d'actions artistiques contemporaines), 7 rue de l'Abreuvoir, Strasbourg: the former Neunreiter
store (magasin Neunreiter), the glassware and porcelain firm's shop and warehouse in the courtyard behind the street
house, by the architect Ferdinand Kalweit, built mainly in 1898 and 1902 with an extension of 1923; renovated for the
art centre by Eric Gauthier in 1995. Shop, courtyard, street house and gate listed as a historic monument since 2015
(Merimee PA67000099).

The CEAAC is an association; the building it stands for is the shop it has occupied since 1995, a long block on the
south-west side of the courtyard, plus the carved stone gate ("NEUNREITER") on the street through which it is
entered. The street house at the corner of the same plot (apartments and shops on the street) is not the centre's and
is left out. OpenStreetMap way 40702738 ("Magasin Neunreiter", ref:mhs PA67000099, wikidata Q24082380) outlines shop and
street house together; it matches the IGN aerial photograph, and the shop is its long north-west arm, whose light roof
with a row of dormers on the courtyard side the aerial shows. Photographs seen (Wikimedia Commons, category "Ancien
magasin Neunreiter"): the courtyard front twice ("Strasbourg-7, rue de l'Abreuvoir-Cour interieure (1)" and "(2)"):
a brick ground floor of shop windows between piers, a tall first floor of arched windows, a plastered second floor,
the eaves, then dormers in the roof; and the gate from the street ("CEAAC exterieur 1", "Strasbourg-7 rue de
l'Abreuvoir (1)" to "(5)").

Published: three levels (Merimee notice). Plan from the mapped outline. Estimated from the photographs: ground floor
4.2 m, first floor 4.3 m, second 3.5 m, so the eaves at 12 m; roof 4 m to a ridge at 16 m; dormers 1.4 m wide every
4.5 m; the gate 9 m wide and about 7 m to its crest.

`along` runs north-north-west (bearing 329) along the shop's courtyard front, from its south-east end by the street
house (along = 0) to its north-west end (along = 29); `out` runs east-north-east into the courtyard, so the shop is
at out = -8.2 to 0. The gate stands on the rue de l'Abreuvoir at along = -8 to -5, out = 7 to 15. The pin stands about
38 m east of the shop's middle, on the neighbouring apartment block; the shop's middle is near 48.57913, 7.75982.
"""


EAVE = 12.0
RIDGE = 16.0


def draw(h):
    s = h.site(329, 48.5790322, 7.7599723)
    part = h.part
    shop = s.box(1.0, 29.0, -8.2, 0.0)
    gate = s.ring([(-8.0, 7.0), (-4.9, 15.4), (-5.6, 15.7), (-8.7, 7.3)])
    p = []
    # The shop to its eaves, and its roof, the ridge along the block.
    p.append(part(shop, 0, EAVE))
    p.append(part(shop, EAVE, RIDGE, RIDGE - EAVE, 'gabled'))
    # The dormers on the courtyard slope.
    for a in (3.5, 8.0, 12.5, 17.0, 21.5, 26.0):
        p.append(part(s.box(a - 0.7, a + 0.7, -2.4, -0.9), EAVE, EAVE + 2.8, 1.0, 'gabled'))
    # The gate on the street: the side piers, the arch and its carved crest.
    p.append(part(gate, 0, 6.2))
    p.append(part(s.ring([(-7.0, 9.9), (-6.2, 12.0), (-6.9, 12.3), (-7.7, 10.2)]), 6.2, 7.2, 1.0, 'gabled'))
    return {
        'o': [shop, gate],
        'p': p,
        'v': 239,
        'g': [
            "..#..#..#..",
            ".#########.",
            "###########",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
        ],
    }
