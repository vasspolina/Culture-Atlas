"""National Museum of Denmark, Ny Vestergade 10, Copenhagen (Prinsens Palae: J. C. Krieger 1725, Nicolai Eigtved
1743-44, Lauritz de Thurah 1757; museum wings Mogens Clemmensen and Arne Nystrom 1929-38; glass-roofed hall and Ny
Vestergade entrance Gehrdt Bornebusch 1992).

The museum fills the whole block between Frederiksholms Kanal, Stormgade, Vester Voldgade and Ny Vestergade.
OpenStreetMap outlines it as one footprint (relation 1989714, "Nationalmuseet", alt name Prinsens Palae) with four
open courts and no heights; the outline and courts are kept here as mapped, in metres. There is no tools/by_hand/mapped
file for it; the outline was read from the OpenStreetMap API.

Sources: the canal front (Wikimedia Commons "Prinsens Palae Copenhagen.jpg" and "Nationalmuseet kbh.jpg"), the view
from the Stormgade corner ("National Museum of Denmark.jpg"), the Ny Vestergade entrance court ("Kopenhagen (DK),
Nationalmuseum -- 2017 -- 1471/1472"), the gallery roof from above (panoramio 80, 81), Ny Vestergade from the
Christiansborg tower ("Ny Vestergade, Kbh fra Christiansborg 2024"), Esri aerial imagery, and the English and Danish
Wikipedia articles on the Prince's Mansion (three wings round a court closed to the canal by a one-storey gallery with a
balustrade; north wing ten bays, south wing three; Clemmensen's four-winged block behind; the colonnade along Stormgade;
Bornebusch's glass roof over the connecting court). No heights are published: every height here is estimated from the
photographs by counting storeys and scaling against the 40 m gallery (palace wings three storeys, cornice about 15 m,
steep slate hipped roofs to about 22 m; the gallery about 7 m; the 1930s wings four storeys, cornice about 17 m).
Wing depths are read from the aerial imagery.

`along` runs down the canal front from the Stormgade corner (along = 0) south-south-east to the Ny Vestergade corner
(along = 81); `out` runs square to it, west-south-west, from the canal front (out = 0) to Vester Voldgade (out = 179).
"""


def draw(h):
    # The Stormgade / Frederiksholms Kanal corner of the block.
    s = h.site(146.5, 55.675402, 12.575615)
    part = h.part
    p = []

    def wing(a0, a1, o0, o1, eave, top, shape='hipped', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, top - eave, shape))

    # Prinsens Palae, on the canal: the gallery with its balustrade across the cour d'honneur, the south wing (three
    # bays, steep slate roof) at the Ny Vestergade corner, the north wing (ten bays) round its small court, and the
    # main wing behind the court, with its pediment over the middle.
    wing(30, 70, 0, 8.4, 6.3, 7.2)
    wing(70, 81.3, 0, 27, 15, 22.5)
    wing(0, 30, 0, 11.4, 15, 22)
    wing(0, 9.8, 11.4, 27, 15, 20.5)
    wing(21.3, 30, 11.4, 27, 15, 20.5)
    wing(21.3, 81.3, 27, 41.6, 14, 21)
    wing(44, 56, 25.6, 27, 14, 17, 'gabled')
    # Round the garden court (Eigtved's garden): the long wing down Ny Vestergade, the wing south of the garden, and
    # the wings between the garden and Stormgade, round the narrow light court.
    wing(70, 80, 41.6, 97, 16, 22)
    wing(30, 70, 81.2, 97, 16, 22)
    wing(14.8, 30, 41.6, 97, 16, 22)
    wing(0, 14.8, 27, 39.6, 15.5, 20)
    wing(0, 4.8, 39.6, 65.6, 15.5, 20)
    wing(0, 14.8, 65.6, 97, 15.5, 20)
    # The Ny Vestergade entrance court (open to the street, four storeys round it) and the wings round Bornebusch's
    # glass-roofed hall, with the hall's roof standing a little above the cornice.
    wing(41, 56.8, 97, 125, 17, 23.5)
    wing(56.8, 79.8, 114, 125, 17, 23.5)
    wing(9, 41, 97, 100, 17, 21)
    wing(9, 41, 118, 125, 17, 21)
    wing(10, 40, 100, 118, 17, 19.5, 'gabled')
    # Clemmensen's four-winged block on Vester Voldgade: copper roofs round a court roofed over low down.
    for a0, a1, o0, o1 in ((9, 79, 125, 134), (9, 19, 134, 174), (66, 79, 134, 160), (19, 66, 162, 173)):
        wing(a0, a1, o0, o1, 17, 21.5)
    p.append(part(s.ring([(19, 134), (66, 134), (66, 160), (19, 168)]), 0, 9))
    p.append(part(s.ring([(66, 160), (78.8, 158.6), (79, 162), (19, 177), (19, 173), (66, 162)]), 0, 17))
    p.append(part(s.ring([(9, 174), (19, 173), (19, 177), (4, 179)]), 0, 17))
    # The Stormgade range, the colonnade of 38 granite columns at its foot, the whole length of the block.
    wing(0, 9, 97, 179, 15.5, 20)

    # The ground the museum covers, as OpenStreetMap outlines it, with its four open courts.
    outer = [(0, 0), (81.3, 0), (79.8, 97), (56.8, 97), (56.4, 104.5), (55.9, 113.8), (79.8, 113.9), (78.8, 158.6), (3.4, 179.3)]
    courts = [[(29.8, 8.4), (30.1, 27.0), (70.1, 26.5), (69.8, 7.9)],
              [(30.3, 81.4), (29.9, 41.8), (69.6, 41.5), (70.0, 81.0)],
              [(10.3, 26.7), (9.8, 11.6), (20.8, 11.2), (21.3, 26.3)],
              [(4.8, 39.6), (14.5, 39.4), (14.9, 65.5), (5.3, 65.6)]]
    o = [s.ring(outer)] + [s.ring(c) for c in courts]
    # Its mark: the canal front, the south pavilion's tall roof, the main wing's pediment over the gallery and
    # balustrade, and the north wing.
    mark = ['.#.........',
            '###........',
            '###..#.####',
            '###.#######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '###########']
    # Seen from across Frederiksholms Kanal, the camera looking west-south-west at the gallery and its court.
    return {'o': o, 'p': p, 'v': 236, 'g': mark}
