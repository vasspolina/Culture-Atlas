"""Galerija Murska Sobota, Kocljeva 7: a low pavilion of flat roofs on the town square, with a row of raked concrete
buttresses along its west front, a higher block at the north-west corner and a top-lit main hall behind.

Plan: OpenStreetMap's outline (way 299065490) and the Slovenian state aerial of 1 May 2025 (25 cm), which shows the steps
between the roofs; they agree within half a metre. The buttresses are not mapped: their places come from their shadows on
the aerial and from two photographs of the square front.
Heights: fitted from those two photographs together (cameras solved on plan corners): north-west block 6.3 m, main hall
6.7 m, low roofs 4.4 m, outer ends of the buttresses about 1.7 m. The shadow of the north-west block on the dated aerial
gives 5.6 to 6 m. The state building register (through EUBUCCO) says 7.5 m, which both checks speak against, so the
fitted heights are used.
Estimated: the slope of the narrow roof between the buttresses. Left out: roof lights, which stand under half a metre high.

`along` runs east (bearing 93.5), away from the square; `out` runs south along the square front.
"""


def draw(h):
    s = h.site(93.5, 46.6598, 16.1643)
    part, box, ring = h.part, s.box, s.ring
    west = (93.5 + 180) % 360
    p = []
    # The higher block at the north-west corner and its arm along the north side.
    p.append(part(ring([(-10.2, -18.7), (6.4, -18.4), (7.2, -17.5), (7.6, -15.3), (-2.0, -15.3), (-2.0, -6.0),
                        (-9.4, -6.0), (-9.4, -14.3), (-10.2, -15.4)]), 0, 6.3))
    # The main hall.
    p.append(part(box(-1.8, 13.6, -15.3, 10.0), 0, 6.7))
    # The low aisle behind the buttresses and the low south block.
    p.append(part(box(-7.5, -1.8, -6.0, 9.6), 0, 4.4))
    p.append(part(ring([(-7.5, 9.6), (-1.8, 9.6), (-1.8, 10.0), (13.0, 10.0), (13.0, 17.8), (5.0, 17.8), (5.0, 19.2),
                        (-7.5, 19.2)]), 0, 4.4))
    # The wall under the narrow sloping roof between the buttresses.
    p.append(part(box(-9.2, -7.5, -6.0, 9.4), 0, 3.4))
    q = part(box(-10.9, -7.5, -6.0, 9.4), 3.3, 4.2, 0.7, 'skillion')
    q[5] = west
    p.append(q)
    # The five buttresses, raked down to the square.
    for o in (-6.6, -2.8, 1.1, 5.0, 9.0):
        q = part(box(-15.2, -9.2, o - 0.2, o + 0.2), 0, 4.1, 2.4, 'skillion')
        q[5] = west
        p.append(q)
    outline = ring([(-10.2, -18.7), (6.4, -18.4), (7.2, -17.5), (7.6, -15.3), (13.6, -15.3), (13.6, 10.0), (13.0, 10.0),
                    (13.0, 17.8), (5.0, 17.8), (5.0, 19.2), (-7.5, 19.2), (-7.5, 9.4), (-9.2, 9.4), (-9.4, -14.3),
                    (-10.2, -15.4)])
    # The mark: the higher block on the left, the hall roof, and the raked buttresses.
    mark = ['####.......',
            '#########..',
            '#..#.......',
            '###########',
            '####.#.#.#.',
            '#.##.#.#.#.',
            '####.######']
    # Seen from the square, from the west and a little from the south.
    return {'o': [outline], 'p': p, 'v': 68, 'g': mark}
