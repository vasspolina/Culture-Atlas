"""Tate Britain, Millbank, London (Sidney R. J. Smith, 1893 to 1897; galleries added behind to 1937, the Duveen sculpture
galleries by John Russell Pope; Clore Gallery, James Stirling, 1987; rotunda reworked by Caruso St John, 2013).

OpenStreetMap maps the outline well (tools/by_hand/mapped/tate-britain.json, 'Tate Britain'): it matches an aerial
photograph (Esri World Imagery) to within a few metres, including the portico and its steps out on Millbank and the
L of the Clore Gallery at the north end. It gives no heights, only four storeys. The outline is kept and the masses
are stood on it from photographs: the Millbank front from the street (Wikimedia Commons, "Tate Britain (5822081512)
(2).jpg" and "Tate Britain art museum, London, England (U.K.) (53337196625).jpg"), the south corner pavilion from the
lawn on Atterbury Street (Commons, geograph 5247071), the Clore Gallery from its garden (Commons, "Clore Gallery
London Dec07.JPG"), and the roofs from the aerial view: the ribbed dome behind the portico, about 15.5 m across on a
square base about 30 m wide, and the long skylit gallery ranges behind.
No heights are published; every height is an estimate measured from the photographs against people on the steps:
the portico's entablature about 19.5 m above the street and its pediment 23.5 m, Britannia's pedestal 26 m; the front
block 20 m to its balustrade; the dome about 28 m; the corner pavilions 18 m to the cornice with an attic to 21.5 m;
the wings of the front 15 m with glass roofs to 18 m; the galleries behind 14 m, the Duveen galleries' raised roof
19 m; the Clore Gallery 12 m, its brick part on the garden 15 m.
`along` runs north-north-east with Millbank (bearing 28.5), from Atterbury Street (along = -44) to the Clore Gallery;
`out` runs east-south-east towards Millbank and the Thames: the back on John Islip Street is at out = -57, the front at
out = 58 to 60, the portico steps reach out = 74.
"""


def draw(h):
    part = h.part
    m = h.mapped
    s = h.site(28.5, 51.49112, -0.12782)
    ring = m['o'][0]
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    # The galleries behind the front, to their parapets: the mapped outline without the Clore Gallery and the portico.
    body = ring[1:14] + ring[18:22]
    p.append([[body + [body[0]]], 0, 14.0, 0, '', None, 0])
    # The Duveen sculpture galleries down the middle, from the rotunda back to John Islip Street, with their raised roof
    # and the octagon at the crossing.
    box(-6, 9, -50, 32, 14.0, 19.0)
    p.append(part(s.circle(3.5, -7, 6, 8), 19.0, 22.0, 3.0, 'dome'))
    # The front range on Millbank: the corner pavilions, and two wings with glass roofs (ridges running with the front)
    # either side of the central block.
    box(-44, -28, 40, 60, 0, 18.0)          # south corner pavilion, on Atterbury Street
    box(-42, -30, 42, 58, 18.0, 21.5)       # its attic
    box(25, 41, 40, 58, 0, 18.0)            # north corner pavilion, by the Clore garden
    box(27, 39, 42, 56, 18.0, 21.5)
    box(-28, -15, 38, 59, 0, 18.0, 3.0, 'gabled', 1)
    box(16, 25, 38, 58, 0, 18.0, 3.0, 'gabled', 1)
    # The central block behind the portico, to its balustrade, and the dome over the rotunda.
    box(-15, 16, 30, 58.5, 0, 20.0)
    p.append(part(s.circle(1, 45, 8.5), 20.0, 22.5))
    p.append(part(s.circle(1, 45, 7.8), 22.5, 28.0, 5.5, 'dome'))
    # The portico: six columns under a pediment facing Millbank, Britannia on its peak, and the steps up to it.
    box(-12.5, 10.5, 58, 66.5, 0, 19.5)
    box(-12.5, 10.5, 56, 66.5, 19.5, 23.5, 4.0, 'gabled', 1)
    box(-2.5, 0.5, 63, 66, 23.5, 26.0)
    box(-15, 13, 66.5, 70, 0, 2.5)
    box(-15, 13, 70, 73.5, 0, 1.2)
    # The Clore Gallery: the long range of top-lit galleries, and the brick part on the garden towards Millbank.
    clore = [ring[13], ring[14], ring[15], ring[16], ring[17], ring[18]]
    p.append([[clore + [clore[0]]], 0, 12.0, 0, '', None, 0])
    box(44, 90, 27, 38, 12.0, 14.5)
    box(70, 95, 44, 66.5, 12.0, 15.0)
    # Its mark: the portico, Britannia on the pediment, the six columns and the steps.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    # Seen from Millbank: the camera looks west-north-west, square to the portico.
    return {'o': m['o'], 'p': p, 'v': 298.5, 'g': mark}
