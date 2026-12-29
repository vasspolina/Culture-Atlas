"""Kumamoto Prefectural Museum of Art, the main building in the castle park, by Kunio Maekawa (1976).

A low building in dark brick tile that steps back between old trees: a south block beside the entrance steps, the porch
and hall behind it, the exhibition halls to the north, a block with a ribbed white roof at their north-east corner and a
long office and store wing behind. From photographs of the south plaza and of the glazed hall (kumamoto-guide.jp, bijutsutecho.com),
two aerial pictures (the Geospatial Information Authority of Japan and Esri) and the city's 3D model (Project PLATEAU,
2022). The outline of the halls is OpenStreetMap's; the northern parts and the low south-west block stand there up to 6 m
off and are placed by the city model and the aerial pictures. The model's measured levels are used for the ribbed block
(16.4 m above the plaza), the north wing (12.7 m) and the south-west block (5.3 m). Its figure for the main part, 24.7 m, cannot be
right: from the plaza nothing shows above the porch and the ribbed roof behind it lies in full sun. That part is estimated
from the photographs instead: south block and porch 6 m, halls 8 to 8.6 m. The trees hide the west side, so its steps rest
on the map alone. The building with a court south of the plaza and the branch in Chibajo are left out.
`along` runs north (1.4 degrees), `out` runs east; the ground is drawn flat at the level of the plaza.
"""


def draw(h):
    s = h.site(1.4, 32.80752778, 130.70052778)
    wing = [(63.9, -9.8), (69.3, 5.1), (69.5, 9.8), (50.1, 9.8), (50.1, 14.7), (34.2, 14.7), (34.2, 10.5), (26.8, 10.5), (26.8, -3.6), (49.4, -3.6), (49.5, -9.9)]
    west = [(-53, -20), (-53, -6.2), (-63, -6.2), (-76, -6.2), (-76, -27.3), (-60.3, -27.3), (-60.3, -18.8)]
    halls = [(16.4, -6), (16.4, 3.2), (13, 3.2), (13, 19.8), (-23, 19.8), (-23, -3), (-26.1, -2.9), (-26.1, -6.2), (-23.4, -6.2), (-23.9, -32.7), (-9.7, -32.6),
             (-9.6, -27.6), (2.1, -27.7), (2.2, -23.5), (13.7, -24), (13.9, -6)]
    p = [
        # The exhibition halls; the eastern strip is a little higher.
        h.part(s.ring(halls), 0, 8),
        h.part(s.box(-23, 13, 1, 19.8), 8, 8.6),
        # The entrance hall and porch, the south block with its corner on the plaza.
        h.part(s.ring([(-23, 3.4), (-23, 19.8), (-28.2, 19.8), (-28.3, 24), (-43.2, 24.1), (-43.2, 14), (-41.8, 14), (-41.9, 3.6)]), 0, 6.8),
        h.part(s.ring([(-43.2, 14), (-43.2, 28.4), (-59.3, 28.4), (-59.4, 16.2), (-55.4, 16), (-55.3, 14)]), 0, 6),
        # The block with the ribbed roof.
        h.part(s.box(13, 25, 9, 25.8), 0, 16.4, 0),
        h.part(s.box(16.4, 26.5, -4.5, 9), 0, 15.4),
        # The north wing, and the low block west of the plaza.
        h.part(s.ring(wing), 0, 12.7),
        h.part(s.ring(west), 0, 5.3),
    ]
    o = s.ring([(26.8, -4.5), (26.8, 9), (25, 9), (25, 25.8), (13, 25.8), (13, 19.8), (-28.2, 19.8), (-28.3, 24), (-43.2, 24.1), (-43.2, 28.4), (-59.3, 28.4),
                (-59.4, 16.2), (-55.4, 16), (-55.3, 14), (-41.8, 14), (-41.9, 3.6), (-23.1, 3.4), (-23.1, -3), (-26.1, -2.9), (-26.1, -6.2), (-23.4, -6.2),
                (-23.9, -32.7), (-9.7, -32.6), (-9.6, -27.6), (2.1, -27.7), (2.2, -23.5), (13.7, -24), (13.9, -6), (16.4, -6), (16.4, -4.5)])
    mark = ['.......####',
            '......#####',
            '......#####',
            '.#########.',
            '##......##.',
            '##......###',
            '##......###',
            '###########']
    return {'o': [o, s.ring(wing), s.ring(west)], 'p': p, 'v': 335, 'g': mark}
