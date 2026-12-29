"""Okinawa Prefectural Museum & Art Museum, Omoromachi, Naha (opened 2007).

A pale walled mass made in the likeness of a gusuku, an Okinawan castle: windowless walls that lean inward, stepping up in
tiers from a long base to two high blocks, with a walled garden on the car-park side. From the museum's own aerial view from
the south (okimu.jp), photographs of the walls and the entrance canopy on japan-experience.com, and Esri's satellite
picture, which gives the tiers. The outline agrees with OpenStreetMap's. No height is published: 10, 14 and 21 m for the
tiers are judged from the vehicles beside the wall in the aerial view. The north-east wing is seen only from above. The old
houses in the garden and the roof-lights are not drawn. `along` runs north-east (48 degrees) with the street wall, `out`
runs to the street.
"""


def draw(h):
    s = h.site(48, 26.227, 127.6938)
    p = []

    def add(ring, base, top):
        p.append(h.part(ring, base, top))

    def leaning(a0, a1, o0, o1, base, top, lean=2.1):
        """A block whose four walls lean inward, in three steps."""
        for i in range(3):
            d = lean * i / 2
            add(s.box(a0 + d, a1 - d, o0 + d, o1 - d), base + (top - base) * i / 3, base + (top - base) * (i + 1) / 3)

    # The long base along the street, and the gallery at its east end.
    leaning(-42, 35, 5, 67, 0, 10.0)
    leaning(24, 66, 41, 61, 0, 12.0)
    # The middle tier and the high block on it.
    leaning(-12, 46, 5, 45, 9.0, 14.0, 1.4)
    leaning(-1, 45.5, 7, 37.5, 13.0, 21.0)
    # Behind: the hall with the round roof-lights, and the high block beyond it.
    leaning(-10, 2, -38, 6, 0, 13.0, 1.4)
    add(s.box(0, 46.5, -36, 8), 0, 16.0)
    leaning(0, 49, -66, -35, 0, 19.5)
    leaning(28, 50, -76, -60, 12.0, 20.0, 1.0)
    # The lower wings to the north and north-east.
    leaning(-33, 21, -83, -65, 0, 8.5, 1.4)
    leaning(19, 57, -84, -20, 0, 12.5, 1.4)
    leaning(55, 85, -87, -19, 0, 11.0, 1.4)
    # The garden wall and the covered way in.
    add(s.ring([(-34.5, -66), (-32.5, -66), (-32.5, 5), (-40, 5), (-40, -10), (-37, -14), (-37, -40), (-34.5, -44)]), 0, 5.0)
    add(s.box(-34, -12, -5, 1), 0, 5.0)
    # The entrance canopy on its piers.
    for o in (-9.5, -3.5, 2.5, 8.5, 13.5):
        add(s.box(-51, -48.5, o - 0.6, o + 0.6), 0, 3.8)
    add(s.box(-53, -46.5, -11.5, 15), 3.8, 4.8)
    o = s.ring([(-42, 67), (35, 67), (35, 61), (66, 61), (66, 41), (46.5, 41), (46.5, -20), (85, -19), (85, -87), (55, -87), (55, -84),
                (19, -84), (-33, -83), (-34.5, -44), (-37, -40), (-37, -14), (-40, -10), (-40, 5)])
    mark = ['.....####..',
            '.....####..',
            '.##.######.',
            '.##.######.',
            '.##########',
            '###########',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 8, 'g': mark}
