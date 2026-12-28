"""Otto-Pankok-Museum, Hünxe: the big brick barn of the Haus Esselt estate, a museum since 1968 (per pankok.de), with a flat-roofed glazed
foyer added on its south side and a new exhibition room behind it (farwickgrote.de describes both).

Measured: North Rhine-Westphalia's open surface model (0.5 m) and terrain model for the older parts: barn ridge 9.8 m and eaves
about 4 m, rear range ridge 9.4 and eaves 4.6, link about 3.4 m. The plan, additions included, is read from the state's 20 cm aerial,
which is newer than the heights and the building model.
Photographs seen: the west gable and foyer from the front and both corners, the exhibition room inside (Bing image search thumbnails).
Estimated: the openings of the west gable, the heights of the foyer (3.9 m), of the exhibition room (3.8 m) and of its long roof light, all newer than the height data.
Left out: solar panels, the foyer's two roof lights, the small hut south of the foyer, the long shed, and the Pankok family's
house to the north, a separate building.

Frame: h.site(121, 51.709955, 6.699807), on the barn's ridge at its east end: `along` runs east-south-east, `out` south-south-west.
"""


def draw(h):
    s = h.site(121, 51.709955, 6.699807)
    loft = h.part(s.box(-20, -19.8, -1.8, 1.8), 8, 9.5, 1.5, 'gabled')         # glazed top of the west gable
    loft[6] = 1
    P = [
        loft,
        h.part(s.box(-20, -19.8, -.7, .7), 5.6, 6.7),                          # loft window
        h.part(s.box(-20, -19.8, -3, -.6), .3, 2.6),                           # door
        h.part(s.box(-20, -19.8, 3.2, 4.8), 1.4, 2.6),                         # window
        h.part(s.box(-19, -16.8, 13.3, 13.6), .6, 3.2),                        # foyer's corner window
        h.part(s.box(-19.9, -1.1, -6.6, 6.7), 0, 9.8, 5.8, 'gabled'),          # barn
        h.part(s.box(-19.7, -1.1, 6.7, 13.5), 0, 3.9),                         # foyer
        h.part(s.box(-19.9, -19.6, 7.5, 12.6), .4, 3.2),                       # its glazed front
        h.part(s.box(-1.1, 12.6, -5.2, 5), 0, 3.8),                            # exhibition room
        h.part(s.box(.6, 10.8, -3.8, 1), 3.8, 5, 1, 'gabled'),                 # its roof light
        h.part(s.box(-1.1, 21.8, 5, 10.3), 0, 3.4),                            # link
        h.part(s.box(13.3, 23.7, -15.2, 7.5), 0, 9.4, 4.8, 'gabled'),          # rear range
    ]
    o = s.ring([(-19.9, -6.6), (-1.1, -6.6), (-1.1, -5.2), (13.3, -5.2), (13.3, -15.2), (23.7, -15.2), (23.7, 7.5), (21.8, 7.5),
                (21.8, 10.3), (-1.1, 10.3), (-1.1, 13.5), (-19.9, 13.5)])
    return {
        'o': [o],
        'p': P,
        'v': 95,
        'g': ['...#.......',
              '..###......',
              '.#####.....',
              '#######....',
              '###########',
              '#######...#',
              '##.####...#',
              '##.####...#'],
    }
