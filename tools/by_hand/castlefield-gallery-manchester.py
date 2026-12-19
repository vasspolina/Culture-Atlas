"""Castlefield Gallery, 2 Hewitt Street, Knott Mill, Manchester: the ground floor of a small modern apartment block.

The gallery moved here in 2000. It has the ground floor of a four-storey red-brick block with a flat roof, on the corner
of Hewitt Street and the old stretch of Deansgate beside the railway viaduct. Along the Deansgate side the gallery's
coloured roller shutters fill the ground floor, and its sign is there too. The two-storey building at 6 Hewitt Street
adjoins it to the east, and a Victorian terrace on Deansgate adjoins it to the south. Architect and building date not
found.

Sources: the photograph of the corner from the Deansgate and Hewitt Street junction (Wikimedia Commons, "Castlefield
Gallery, Manchester.jpg", the image on the gallery's Wikidata item Q5050498), Esri World Imagery for the roof, and
OpenStreetMap: the gallery node (2 Hewitt Street) stands inside building way 1272042265, and the footprint used here is
that way's outline as mapped. It matches the light flat roof in the aerial view, about 18 m along Hewitt Street and
11 m deep. No height is published. The 14 m is estimated from the photograph: a ground floor of about 3.9 m, three
upper floors of about 3 m, and a parapet, scaled from the floor spacing and a passer-by. No local frame is used: the
outline is the mapped [lon, lat] ring. Measured from the pin, the north face on Hewitt Street is 2.5 m north and the
west face on Deansgate is 8 to 10 m west.
"""


OUTLINE = [[-2.2511535, 53.4737886], [-2.2512916, 53.4737857], [-2.2513129, 53.4737855], [-2.2513118, 53.473797],
           [-2.2514663, 53.4738248], [-2.2514308, 53.4738896], [-2.2511604, 53.4738926], [-2.2511609, 53.4738857],
           [-2.2511535, 53.4737886]]


def draw(h):
    part = h.part
    # One flat-roofed block over the whole mapped footprint: gallery on the ground floor, three floors of flats above.
    p = [part(OUTLINE, 0, 14.0)]
    # The mark: the block's face on Deansgate, three rows of windows over the gallery's shutters.
    mark = ['###########',
            '#..#..#..##',
            '###########',
            '#..#..#..##',
            '###########',
            '#..#..#..##',
            '###########',
            '...........',
            '##.##.##.##',
            '##.##.##.##']
    # Seen as in the photograph: from the Deansgate corner, looking east-south-east at the shuttered west face.
    return {'o': [OUTLINE], 'p': p, 'v': 110, 'g': mark}
