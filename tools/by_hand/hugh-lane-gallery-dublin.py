"""Hugh Lane Gallery (Dublin City Gallery The Hugh Lane), Charlemont House, 22 Parnell Square North, Dublin.

Charlemont House was designed by William Chambers for the 1st Earl of Charlemont and built from 1763: a five-bay,
three-storey stone-fronted house set back behind a forecourt, held between two curved quadrant screen walls with
balustrades. The gardens behind it were built over from 1929 for the Municipal Gallery, which opened in 1933 (city
architect Horace O'Rourke): top-lit halls between two long side galleries. Gilroy McMahon's extension, on the ground
to the east behind Nos. 20 and 21, opened in May 2006 with a glass stair box beside the house. The gallery closed in
September 2025 for refurbishment; the buildings stand and are drawn as they are.

Sources: OpenStreetMap way 357707494 "Hugh Lane Gallery" (outline, kept as it is) and its parts 1503600170 to
1503600180 and 1512294744 (the house, its roof and the two side bays; no heights); the Esri World Imagery aerial,
rectified into this frame (it sits about 3 m nearer the street than the OpenStreetMap outline and was shifted to
match), which shows the 1930s block's two side galleries, six square roof-lanterns in two columns of three, a large
hipped glazed roof at the front of it with small round turrets at its corners, and the extension's white flat roofs;
Wikimedia Commons "Hugh Lane Gallery Dublin.jpg" (the street front, square on) and "Dublin - Dublin City Gallery The
Hugh Lane - 20230710135129.jpg". Published: the dates and architects (Wikipedia). Estimated: every height. Scaled
from the street photograph, with the house's 18.3 m mapped width as the measure: cornice 17 m, quadrant walls with
balustrade 7 m, glass stair box 14.5 m. The roofs behind the parapet (hipped, to 19.5 m), the 1930s halls (9 m walls,
lanterns to 12 m, glazed hall to 13 m) and the extension (15 to 17 m) are guesses from the aerial; no photograph of
them was seen.

Frame: h.site(58) at the pin: `along` runs east-north-east with Parnell Square North, `out` runs square to it toward
the square (south-south-east); the house front stands at out 43, the 1930s halls run back to out -25.
"""

OUTLINE = [(-11.7, -25.6), (-11.8, -35.7), (-0.5, -41.9), (4.9, -42.0), (5.3, -9.9), (23.9, -10.1), (25.7, 25.7),
           (13.6, 25.7), (13.6, 27.8), (6.3, 31.2), (6.3, 33.4), (6.4, 37.4), (6.5, 42.1), (0.5, 42.1), (0.5, 43.0),
           (-6.0, 43.0), (-6.1, 44.3), (-11.5, 44.4), (-11.5, 43.1), (-12.4, 43.0), (-17.8, 43.0), (-17.7, 42.0),
           (-24.3, 42.0), (-24.3, 35.4), (-24.6, 33.6), (-25.3, -25.4)]
# Charlemont House itself (OpenStreetMap part 1503600170), with its steps.
HOUSE = [(-17.8, 43.0), (-12.4, 43.0), (-11.5, 43.1), (-6.0, 43.0), (0.5, 43.0), (0.5, 23.9), (-16.2, 23.9),
         (-16.3, 30.8), (-17.8, 30.7)]


def draw(h):
    s = h.site(58)
    part = h.part
    box = s.box
    p = []
    # Charlemont House: walls to the cornice, two hipped piles behind the parapet, one chimney stack.
    p.append(part(s.ring(HOUSE), 0, 17))
    p.append(part(box(-17.3, 0.0, 33.4, 42.5), 17, 19.5, 2.5, 'hipped'))
    p.append(part(box(-15.8, 0.0, 24.4, 33.4), 17, 19.5, 2.5, 'hipped'))
    p.append(part(box(-3.0, -1.2, 32.6, 34.2), 17, 21))
    # The bays either side of the house behind the quadrants: low on the west, the 2006 glass stair box on the east.
    p.append(part(box(-24.3, -17.8, 35.4, 42.0), 0, 6))
    p.append(part(box(0.5, 6.4, 37.4, 42.1), 0, 14.5))
    p.append(part(box(0.5, 6.3, 28.5, 37.4), 0, 12))
    # The quadrant screen walls, curving forward from the house's corners to the terrace's front line.
    p.append(part(s.arc(0.5, 49.5, 5.6, 6.4, -90, 0, 12), 0, 7))
    p.append(part(s.arc(-17.8, 49.5, 5.6, 6.4, 180, 270, 12), 0, 7))
    # The 1933 gallery: two long side galleries with pitched glazed roofs, the top-lit halls between them.
    p.append(part(box(-25.2, -20.0, -25.4, 23.9), 0, 9, 1.5, 'gabled'))
    p.append(part(box(0.0, 5.3, -25.4, 23.9), 0, 9, 1.5, 'gabled'))
    p.append(part(box(-20.0, 0.0, -25.4, 23.9), 0, 9))
    for a0 in (-20.0, -10.0):
        for o0 in (-25.0, -13.0, -1.0):
            p.append(part(box(a0 + 1.8, a0 + 8.2, o0 + 2.0, o0 + 10.0), 9, 12, 2.2, 'hipped'))
    # The glazed hall at the front of the 1933 block, with a small round turret at each corner.
    p.append(part(box(-20.0, 0.0, 11.0, 21.0), 9, 13, 3.5, 'hipped'))
    for a, o in ((-21.0, 11.5), (1.0, 11.5), (-21.0, 20.0), (1.0, 20.0)):
        p.append(part(s.circle(a, o, 1.7, 16), 0, 13, 1.7, 'dome'))
    # The low block behind, to the north.
    p.append(part(s.ring([(-11.7, -25.4), (-11.8, -35.7), (-0.5, -41.9), (4.9, -42.0), (5.1, -25.4)]), 0, 6))
    # Gilroy McMahon's 2006 extension: a white flat-roofed block with a higher middle band.
    p.append(part(s.ring([(5.3, -9.9), (23.9, -10.1), (25.7, 25.7), (13.6, 25.7), (13.6, 27.8), (6.3, 31.2),
                          (6.3, 28.5), (5.3, 28.5)]), 0, 15))
    p.append(part(box(14.0, 22.0, -6.0, 20.0), 15, 17))
    # The street front: the five-bay house between its balustraded quadrants.
    mark = ['..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '#.#######.#',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Parnell Square, looking north-north-west at the house front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 328, 'g': mark}
