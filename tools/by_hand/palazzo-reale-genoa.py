"""Palazzo Reale (Palazzo Stefano Balbi), Via Balbi 10, Genoa (Pier Francesco Cantone and Michele Moncino, 1643 to
1655; enlarged for the Durazzo family by Carlo Fontana from 1705).

Plan: OpenStreetMap's outline and court for the palace, with the two ends of its front on Via Balbi, which are mapped
apart (the whole front is about 92 m long); the roofs are from the straight-down aerial (Esri World Imagery). From the
range on the street two tower-like wings come forward to the court, two lower wings with terraces on their roofs run
on toward the harbour, and a screen of three open arches carries the terrace across the end, before the hanging garden.

No published height was found. The heights are estimated from Wikimedia Commons photographs, scaled by the court's
mapped width of 21 m: "Genova-palazzo reale-esterno giardino1.jpg" (the arches: terrace about 11.5 m) and "Genova,
palazzo reale, controfacciata 02.JPG" (taken from that terrace: the glazed bays about 16.5 m, the middle terrace about
19 m, the towers' cornice about 24.5 m). The three heights of the street front are from the engraving "Genova. Palazzo
Reale (acquaforte).jpg", its middle a little taller than its ends. The houses that touch the palace on the south-east
and the blocks north-west of the terraces are left out.

`along` runs with Via Balbi, bearing 126 (south-east); `out` runs away from the street, toward the harbour.
"""


def draw(h):
    s = h.site(126, 44.4147, 8.9260)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, eave, roof, shape='hipped'):
        p.append(part(s.box(a0, a1, o0, o1), 0, eave))
        p.append(part(s.box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.5), eave, eave + 0.7))
        p.append(part(s.box(a0 - 0.2, a1 + 0.2, o0 - 0.2, o1 + 0.2), eave + 0.7, eave + 0.7 + roof, roof, shape))

    # The front on Via Balbi: the middle, a little taller, and its two ends; the north-west end turns back.
    block(-25.0, 10.4, -30.4, -17.5, 25.0, 4.0)
    block(10.9, 38.0, -30.1, -17.2, 23.8, 3.6)
    block(-54.0, -25.5, -30.7, -23.5, 23.8, 2.6)
    block(-53.6, -45.2, -23.0, -7.2, 23.8, 2.6)
    # The portal's balcony and the course under the main floor.
    p.append(part(s.box(-10.5, -4.3, -31.9, -30.4), 7.0, 8.4))
    p.append(part(s.box(-25.0, 10.4, -30.9, -30.4), 6.3, 7.0))
    # The painted gable over the middle, toward the court.
    p.append(part(s.box(-11.2, -3.8, -17.5, -16.9), 24.0, 27.6, 2.0, 'gabled'))
    p[-1][5] = 126      # its slopes fall to either side, so its face is to the court
    # The two towers.
    block(-25.0, -15.0, -17.5, 0.6, 24.3, 3.4)
    block(0.0, 10.7, -17.5, 0.6, 24.3, 3.4)
    # Between them the middle terrace, over the way in from the street.
    p.append(part(s.box(-15.0, -10.3, -17.5, -6.8), 0, 16.5))
    p.append(part(s.box(-4.7, 0.0, -17.5, -6.8), 0, 16.5))
    p.append(part(s.box(-10.3, -4.7, -17.5, -11.0), 0, 8.4))
    p.append(part(s.box(-11.4, -3.6, -17.5, -6.8), 8.4, 18.4))
    p.append(part(s.box(-11.4, -3.6, -7.3, -6.8), 18.4, 19.4))
    # The glazed bays that stand before the towers, with statues on their balustrades.
    for a0, a1 in ((-17.6, -11.4), (-3.6, 2.6)):
        p.append(part(s.box(a0, a1, -6.8, 2.7), 0, 15.6))
        p.append(part(s.box(a0 - 0.3, a1 + 0.3, 0.6, 3.0), 15.2, 15.8))
        p.append(part(s.box(a0, a1, 2.3, 2.7), 15.8, 16.8))
        p.append(part(s.box(a0, a1, 2.7, 3.1), 8.2, 8.9))
    # The two low wings and their terraces.
    left = [(-24.9, 0.6), (-17.6, 0.6), (-17.4, 31.2), (-24.2, 31.2)]
    right = [(2.6, 0.6), (10.7, 0.6), (11.0, 31.2), (3.7, 31.2)]
    p.append(part(s.ring(left), 0, 11.5))
    p.append(part(s.ring(right), 0, 11.5))
    p.append(part(s.box(-17.8, -17.3, 2.7, 31.2), 11.5, 12.6))
    p.append(part(s.ring([(2.9, 2.7), (3.4, 2.7), (4.1, 31.2), (3.6, 31.2)]), 11.5, 12.6))
    p.append(part(s.ring([(-25.0, 2.0), (-24.5, 2.0), (-23.8, 34.0), (-24.3, 34.0)]), 11.5, 12.6))
    p.append(part(s.box(10.6, 11.1, 2.0, 33.9), 11.5, 12.6))
    # The screen of three arches, 4, 5.6 and 4 m wide.
    piers = (-24.2, -16.4), (-12.4, -9.7), (-4.1, -1.4), (2.6, 11.0)
    for a0, a1 in piers:
        p.append(part(s.box(a0, a1, 31.2, 34.0), 0, 8.0))
    p.append(part(s.box(-24.2, 11.0, 31.2, 34.0), 8.0, 11.5))
    p.append(part(s.box(-24.4, 11.2, 33.7, 34.3), 11.5, 12.6))
    p.append(part(s.box(-17.4, 3.7, 31.0, 31.5), 11.5, 12.6))
    # The marble fountain on the middle of the balustrade.
    p.append(part(s.circle(-6.9, 31.4, 0.9, 12), 12.6, 13.4))
    o = [s.ring([(-54.0, -30.7), (38.0, -30.1), (38.0, -17.2), (10.6, -17.2), (10.7, 6.0), (11.0, 34.0), (-24.2, 34.0),
                 (-24.7, 12.7), (-25.2, 0.8), (-25.0, -23.5), (-45.2, -23.5), (-45.2, -7.2), (-53.6, -7.2)]),
         s.ring([(-17.6, 2.7), (-11.4, 2.7), (-11.4, -6.8), (-3.6, -6.8), (-3.6, 2.7), (2.6, 2.7), (3.7, 31.2), (-17.4, 31.2)])]
    # Its mark: the court front, two towers with a lower middle and the arch below.
    mark = ['####...####',
            '#.#######.#',
            '####...####',
            '#.##...##.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # From over the harbour garden.
    return {'o': o, 'p': p, 'v': 36, 'g': mark}
