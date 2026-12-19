"""Galeria Ze dos Bois (ZDB), Rua da Barroca 59, Bairro Alto, Lisbon: an 18th-century town palace (architect unknown),
once the house of the Baroness of Almeida; Almeida Garrett lived on its first floor in 1839-1840 (ZDB's own visit page,
which gives the palace as 2,500 m2 of floor). An art centre since 1994.

Sources: OpenStreetMap, whose address node for ZDB (number 59) sits on the street face of building way 242825270, the
corner plot of Rua da Barroca and Travessa dos Fieis de Deus; and the Esri World Imagery aerial view of that block, which
shows one long hipped roof over the range on Rua da Barroca, smaller hipped roofs over the back range, and a low, light,
flat-roofed corner to the southwest. No captioned photograph of the facade itself was found. The footprint (22.5 m on the
street, 15.5 m deep) is OpenStreetMap's; all heights are estimates: four storeys, eaves at about 14.5 m on the street
range, the back range a little lower, as on the neighbouring palaces of the Bairro Alto.

`along` runs north up Rua da Barroca (bearing 354), from the plot's south end (along -17.4) to the Travessa dos Fieis de
Deus (along 5.1); `out` runs east, square to the street, so the facade is at out = 0 and the back wall at out = -15.5.
"""

OUTLINE = [[-9.1445874, 38.7116247], [-9.144585, 38.7116063], [-9.1446474, 38.7116015], [-9.1446499, 38.7116209],
           [-9.1446748, 38.7116189], [-9.1446723, 38.7115996], [-9.144719, 38.711596], [-9.1447361, 38.7117316],
           [-9.1447436, 38.7117922], [-9.1445655, 38.7118111], [-9.1445375, 38.7116098], [-9.1445655, 38.7116078],
           [-9.1445678, 38.7116262], [-9.1445874, 38.7116247]]


def draw(h):
    s = h.site(354, 38.711765, -9.144561)
    part = h.part
    p = []
    # The street range on Rua da Barroca: the palace front, four storeys under one long hipped roof.
    p.append(part(s.box(-17.4, 5.1, -9.5, 0), 0, 18.0, 3.5, 'hipped'))
    # The back range towards Rua da Atalaia, a little lower, under its own hipped roofs.
    p.append(part(s.box(-3.0, 5.1, -15.5, -9.5), 0, 16.5, 3.0, 'hipped'))
    p.append(part(s.box(-11.0, -3.0, -15.5, -9.5), 0, 15.5, 2.8, 'hipped'))
    # The southwest corner: low and flat-roofed, light in the aerial view.
    p.append(part(s.box(-17.4, -11.0, -15.5, -9.5), 0, 10.5))
    # The facade as a mark: hipped roof, three rows of windows over a row of doors.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#']
    # The front faces east onto Rua da Barroca: the camera looks west at it.
    return {'o': [OUTLINE], 'p': p, 'v': 264, 'g': mark}
