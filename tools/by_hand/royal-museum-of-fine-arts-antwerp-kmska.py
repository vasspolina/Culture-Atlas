"""Royal Museum of Fine Arts Antwerp (KMSKA), Leopold de Waelplaats (Jacob Winders and Frans Van Dijk, 1884 to 1890;
completed 1894; renovation and extension in the light wells by KAAN Architecten, reopened 2022).

OpenStreetMap outlines the building well (way 23221247, building=museum, neoclassicism) but gives it no height, so it
would stand as a slab. Here that outline is kept as the ground the building covers, and the massing is drawn from: the
front elevation drawn on the city's information panel at the museum (Wikimedia Commons, "Koninklijk Museum voor Schone
Kunsten Antwerpen 01.jpg"), the view of the west front in snow ("Royal Museum of Fine Arts Antwerp 3.jpg"), the view of
the north side ("Antwerpen KMSKA exterior 2485.jpg"), and Esri World Imagery, which shows the roof: the glazed roof of
the entrance hall behind the portico, the KAAN volume set in the four light wells with a U-shaped top round the
skylight of the Rubens and Van Dyck halls (Architectural Record, 2022), and the two Fame quadrigas by Thomas Vincotte on
the towers at the ends of the central block. The imagery leans about 0.3 m south-east and 0.16 m south-west for each
metre of height; roof positions taken from it are corrected for that.

Published: the plan (from the outline, about 63 m by 112 m), the three levels, the light wells and the U-shaped top of
the extension. Estimated, from the elevation drawing scaled to the 63 m front: side wings to the cornice 20.8 m, the
central block's cornice 23 m, its attic 30.4 m, the towers 32.5 m and the quadrigas to about 36.5 m; the corner finials
26 m; the hall roof 29 m and the extension's top 26 m (it is not seen from the street, so kept below the attic).

`along` runs north-east along the west front, from the Schildersstraat corner towards the Plaatsnijdersstraat corner
(bearing 38.5); `out` runs south-east, from the front on the Leopold de Waelplaats (out = -34, the central block
at -37, the steps to -39) to the rear (out = 77.5). The front is centred on along = -1.5.
"""


def draw(h):
    s = h.site(38.5, 51.20859, 4.39463)
    part = h.part
    # The ground the museum covers, as OpenStreetMap outlines it: [along, out] of its corners.
    outline = [(-33.2, -34.1), (-28.9, -34.1), (-28.9, -33.5), (-19.8, -33.5), (-20.0, -39.0), (16.0, -39.3),
               (16.0, -34.3), (29.4, -34.8), (29.6, -31.5), (30.5, -31.5), (30.6, -18.1), (29.6, -18.2),
               (30.0, 43.6), (30.1, 55.0), (31.3, 55.0), (31.4, 58.4), (36.5, 58.4), (36.7, 65.0), (31.5, 65.1),
               (31.6, 68.4), (30.4, 68.5), (30.7, 77.1), (8.7, 77.2), (8.7, 78.8), (-10.3, 79.3), (-10.3, 77.5),
               (-31.7, 77.9), (-31.8, 69.6), (-33.1, 69.2), (-33.2, 56.0), (-32.0, 56.0), (-32.0, 52.8),
               (-32.8, -17.0), (-34.1, -17.3), (-34.2, -30.6), (-33.2, -31.8)]
    o = s.ring(outline)
    p = []
    # The raised plinth and the broad flight of steps up to the portico.
    p.append(part(o, 0, 2.5))
    # The main block: three levels round the four light wells, to the side wings' cornice.
    p.append(part(s.box(-33, 30, -34, 77.5), 0, 20.8))
    # The low roofs over the top-lit galleries that run round the block behind the cornice.
    for a0, a1, o0, o1 in ((19, 30, -28, 77.5), (-33, -22, -28, 77.5), (-22, 19, 66, 77.5),
                           (-33, -20, -34, -24), (16, 30, -34, -24)):
        top = 22.3 if o0 == -34 else 23.5     # the front wings' roofs are low behind their balustrade
        p.append(part(s.box(a0, a1, o0, o1), 20.8, top, top - 20.8, 'hipped'))
    # The finials on the four corners.
    for a, oo in ((-32, -33), (29, -33), (-32, 76.5), (29, 76.5)):
        p.append(part(s.box(a - 0.9, a + 0.9, oo - 0.9, oo + 0.9), 20.8, 26.0, 2.5, 'pyramidal'))
    # The central block: the portico of Corinthian columns under its cornice, a little forward of the wings.
    p.append(part(s.box(-20, 16, -37, -24), 0, 23.0))
    # Above it the attic with its medallions, between two towers that carry the Fame quadrigas.
    p.append(part(s.box(-14, 10, -36, -27), 23.0, 30.4))
    for a0 in (-20, 10):
        p.append(part(s.box(a0, a0 + 6, -36.5, -27), 23.0, 32.5))
        p.append(part(s.box(a0 + 1.5, a0 + 4.5, -34.5, -29), 32.5, 36.5, 1.5, 'gabled'))
    # Behind the attic, the glazed roof of the entrance hall and the two smaller glass roofs beside it.
    p.append(part(s.box(-9.5, 9.5, -20, -7), 20.8, 29.0, 5.0, 'hipped'))
    p.append(part(s.box(-19, -12, -21, -2), 20.8, 23.5))
    p.append(part(s.box(9, 16, -21, -2), 20.8, 23.5))
    # KAAN's extension in the light wells: its U-shaped top round the skylight of the Rubens and Van Dyck halls.
    p.append(part(s.box(-20, 19, -2, 9), 20.8, 26.0))
    p.append(part(s.box(5.5, 19, 9, 58), 20.8, 26.0))
    p.append(part(s.box(-20, -6, 9, 58), 20.8, 26.0))
    p.append(part(s.box(-6, 5.5, 46, 58), 20.8, 26.0))
    p.append(part(s.box(-6, 5.5, 9, 46), 20.8, 24.5, 2.5, 'hipped'))
    # Its mark: the west front, the two quadrigas on their towers, the attic, the columns, the corner finials.
    mark = ['..#.....#..',
            '.###...###.',
            '.#########.',
            '.#########.',
            '#.#######.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # Seen from the Leopold de Waelplaats: the camera looks south-east at the west front.
    return {'o': [o], 'p': p, 'v': 128.5, 'g': mark}
