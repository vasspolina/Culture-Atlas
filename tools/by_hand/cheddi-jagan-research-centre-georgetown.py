"""Red House (Cheddi Jagan Research Centre), High Street, Kingston, Georgetown: the red shingled timber house and its tower.

A three-storey timber house of the later 19th century under two parallel gabled roofs, with a square four-storey tower
standing forward of the street front near its south end, a two-storey open verandah on posts beside the tower, a lower
wing at the north end and a square wing behind to the south-east. From many photographs that show the Centre's name on
the tower (National Trust of Guyana, Alamy, the Centre's own pages; views from the street, from both ends and from the
garden) and Esri's satellite picture. The plan is OpenStreetMap's outline, which carries the name; the verandah, which
it leaves out, is added from the photographs. Heights read from the photographs against doors and storeys: main eaves
about 10 m and ridges 12 m, tower eaves about 13.3 m and the point of its roof 14.3 m, verandah 7 m. The heights of the
north wing (two storeys, the upper one set back) and the rear wing are looser readings from oblique views. The outside
stair at the north end and the small kiosk by the gate are left out.
`along` runs north-north-east with High Street, `out` runs east-south-east, away from it; the frame's origin is the
middle of the house, which is about 32 m north-east of the record's pin.
"""


def draw(h):
    s = h.site(14, 6.822784, -58.162357)
    p = [h.part(s.box(-7.5, 8, -10.1, -1.9), 0, 12, 2, 'gabled'),       # the house: front roof
         h.part(s.box(-7.5, 8, -1.9, 6.3), 0, 12, 2, 'gabled'),         # back roof
         h.part(s.box(-3.2, 1.5, -14.3, -9.6), 0, 13.3),                # the tower
         h.part(s.box(-3.7, 2, -14.8, -9.1), 13.3, 14.3, 1, 'pyramidal'),
         # the verandah: two floors and a roof on posts
         h.part(s.box(1.5, 9, -13.3, -10.1), 3.3, 3.6),
         h.part(s.box(1.5, 9, -13.3, -10.1), 6.6, 7.1),
         # the north wing: a glazed ground floor, the upper room set back
         h.part(s.box(8, 12.9, -10.1, 5.4), 0, 3.6),
         h.part(s.box(8, 10.6, -5.6, 5.4), 3.6, 7.6, 1, 'skillion'),
         # the rear wing
         h.part(s.box(-11.8, -2.1, 6.3, 16.2), 0, 9, 2, 'hipped')]
    for a in (4, 6.5, 8.8):
        p.append(h.part(s.box(a - 0.12, a + 0.12, -13.25, -13.0), 0, 6.6))
    ring = s.ring([(12.9, 5.4), (12.9, -10.1), (9, -10.1), (9, -13.3), (1.5, -13.3), (1.5, -14.3), (-3.2, -14.3),
                   (-3.2, -10.1), (-7.5, -10.1), (-7.5, 6.3), (-11.8, 6.3), (-11.8, 16.2), (-2.1, 16.2), (-2.1, 6.3),
                   (8, 6.3), (8, 5.4)])
    mark = ['......###..',
            '......#.#..',
            '.####.###..',
            '#####.#.#..',
            '#.#.#.###..',
            '#####.#.#..',
            '#####.###..',
            '#.#.#.#.#..',
            '#####.###..',
            '#.#.#.###..']
    return {'o': [ring], 'p': p, 'v': 104, 'g': mark}
