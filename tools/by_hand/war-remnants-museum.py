"""War Remnants Museum (Bảo tàng Chứng tích Chiến tranh), 28 Võ Văn Tần, Ho Chi Minh City; main building of the rebuilding
of 2002 to 2010, on the site of the former US Information Agency building where the museum opened in 1975.

From the Wikimedia Commons photographs of the main front ("Main building of the War Remnants Museum ... 20120810-01/-02",
"War Remnants Museum, HCMC, front", "War Remnants Museum 2025"), Esri World Imagery over the walled grounds, and
OpenStreetMap's footprints (way 186545017 for the main building, 1152899840 for the recess in its northeast side,
1152899841 for the building behind it, 186545010 and 1237501222 for the low range along the southwest wall). The main
building is a heavy closed box, clad in grey render and stone, carried over a recessed, glazed ground floor on a row of
columns; on its northeast side a full-height recess with glazed walls, roofed in dark glass; on the flat roof a glass
pyramid over the middle (its square is OpenStreetMap's four roof facets). No dimensions are published: the heights are
estimated from the photographs, scaled from the 37.4 m front: a plinth of about 1 m with the entrance steps, the soffit
of the box at about 6.5 m, the roof at about 18.5 m, the pyramid about 3 m. The footprints are OpenStreetMap's, which
the aerial view bears out. The building behind (dark roof with a small white pyramid) and the low range on the
southwest wall (the prison and "tiger cage" displays are in these back buildings, by visitor accounts) were seen only
from above: their heights (8 m, 4.5 m) are guesses. The aircraft, tanks and guns in the yard are not drawn.
`along` runs up the front (southeast) facade from its south corner to its east corner, at 43.4 degrees; `out` runs from
the building towards Võ Văn Tần (southeast); out = 0 is the front face, along = 0 the east corner, the building reaching
back to out = -40.5.
"""


MAIN = [[106.692088, 10.779694], [106.692357, 10.779444], [106.692123, 10.7792], [106.691908, 10.779398],
        [106.69196, 10.779452], [106.691931, 10.779478], [106.691987, 10.779536], [106.69196, 10.779561],
        [106.692088, 10.779694]]


def draw(h):
    s = h.site(43.4, 10.7794439, 106.6923575)
    part = h.part
    p = []
    # Main building: the plinth under the whole footprint, with the entrance steps under the overhang.
    rear = [(-37.4, -32.2), (-29.3, -32.2), (-29.3, -36.5), (-20.4, -36.5), (-20.4, -40.5)]
    p.append(part(s.ring([(0, 0), (-37.4, 0)] + rear + [(0, -40.5)]), 0, 1.0))
    # The ground floor, glazed and set back under the box on the front and the northeast side.
    p.append(part(s.ring([(-3, -4), (-37.4, -4)] + rear + [(-3, -40.5)]), 1.0, 6.5))
    # The columns along the front that carry the box.
    for a in (-34.5, -29.9, -24.6, -16.1, -10.2, -4.5):
        p.append(part(s.box(a - 0.5, a + 0.5, -1.8, -0.8), 1.0, 6.5))
    p.append(part(s.box(-1.8, -0.8, -9.0, -8.0), 1.0, 6.5))
    p.append(part(s.box(-1.8, -0.8, -24.0, -23.0), 1.0, 6.5))
    # The box: three floors of galleries, closed, with the recess cut into its northeast side 10 m from the front.
    p.append(part(s.ring([(0, 0), (-37.4, 0)] + rear + [(0, -40.5), (0, -15.6), (-7.7, -15.6), (-7.7, -10.2), (0, -10.2)]),
                  6.5, 18.5))
    # In the recess: the glazed back wall with the stair, set back 2 m from the side, under a dark glass roof.
    p.append(part(s.box(-7.7, -2.0, -15.6, -10.2), 1.0, 18.2))
    # On the roof: the glass pyramid over the middle.
    p.append(part(s.box(-23.0, -12.2, -23.9, -12.8), 18.5, 21.5, 3.0, 'pyramidal'))
    # The building behind, to the west: two storeys with a flat roof and a small white pyramid.
    behind = s.ring([(-20.6, -58.1), (-42.2, -58.1), (-42.2, -36.6), (-20.4, -36.5), (-20.4, -40.5)])
    p.append(part(behind, 0, 8.0))
    p.append(part(s.box(-32.9, -24.6, -50.1, -43.9), 8.0, 10.0, 2.0, 'pyramidal'))
    # The low range along the southwest wall, beside the yard.
    p.append(part(s.ring([(-39.5, 31.3), (-39.4, -0.5), (-47.1, -0.2), (-47.1, 31.9)]), 0, 4.5))
    p.append(part(s.box(-47.2, -40.4, -19.0, -0.4), 0, 4.5))
    o = [MAIN, behind, s.ring([(-39.5, 31.3), (-39.4, -0.5), (-47.1, -0.2), (-47.1, 31.9)]),
         s.box(-47.2, -40.4, -19.0, -0.4)]
    # Its mark: the closed box over the dark ground floor and its columns, on the plinth.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '###########']
    # Seen from the yard, as in the photographs: the front faces southeast, so the camera looks northwest.
    return {'o': o, 'p': p, 'v': 313, 'g': mark}
