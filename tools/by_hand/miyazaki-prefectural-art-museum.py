"""Miyazaki Prefectural Art Museum, Miyazaki: a long stone-clad block in the culture park, by Shinichi Okada (opened 1995).

The east side, on the park square, rises in three steps: a rough stone base, two smooth walls with a gap between them,
and a metal-clad top storey. The west side has the entrance under a projecting glass room, between a square tower set at
45 degrees and a low gallery on a quarter circle. From photographs of the east, south-east and west sides (Miyazaki's
tourist board, kanko-miyazaki.jp; museum.or.jp) and two aerial pictures (the Geospatial Information Authority of Japan
and Esri), which give the plan. The architect is from tabi-mag.jp, the year from bunka.go.jp. No height is published that we found.
The heights are estimated from the front seen square on, against its mapped length of 93.5 m: base 7.2 m, walls 17 m, top
22 m. The tower (14 m), the gallery and the south-west block (6.5 to 7.5 m) come from their shadows beside that of the
main block, the glass room from a photograph. The round terrace, stairs, planting walls and pergola are left out.
`along` runs east (91.9 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(91.9, 31.93416667, 131.41944444)
    top, sunk = 22, 20
    p = [
        # The main block: base, walls with the gap over the entrance, top storey.
        h.part(s.box(-20, 5.7, -57, 36), 0, 7.2),
        h.part(s.box(-20, 1.2, -57, 36), 7.2, sunk),
        h.part(s.box(1.2, 3.6, -55, -17.6), 7.2, 17),
        h.part(s.box(1.2, 3.6, -7.5, 34), 7.2, 17),
        h.part(s.box(-20, 1.2, -57, -17), sunk, top),
        # The southern half of the roof lies sunk behind its rim.
        h.part(s.box(-20, -19, -17, 36), sunk, top),
        h.part(s.box(.2, 1.2, -17, 36), sunk, top),
        h.part(s.box(-19, .2, 35, 36), sunk, top),
        h.part(s.box(-19, .2, 6, 7), sunk, top),
        # The west front: the glazed hall along it, and the glass room over the entrance.
        h.part(s.box(-24, -20, -55, 34), 0, 13),
        h.part(s.box(-31, -24, -17, -3.5), 4.5, 11.5),
        h.part(s.box(-31, -30.2, -17, -16.2), 0, 4.5),
        h.part(s.box(-31, -30.2, -4.3, -3.5), 0, 4.5),
        # The gallery on the quarter circle, with its straight wall towards the entrance and its curved one round the forecourt.
        h.part(s.ring([(-52.8, -28.4), (-47, -36), (-40, -43), (-34, -46.5), (-24, -49), (-24, -36), (-29, -36), (-34, -34.8), (-38, -31), (-40, -26),
                       (-39, -23.2)]), 0, 6.5),
        h.part(s.ring([(-53.2, -28.6), (-38.7, -23.4), (-39, -22.4), (-53.6, -27.6)]), 0, 7.5),
        # The tower, and the block south of it.
        h.part(s.ring([(-35, -3), (-27.6, 4), (-34.8, 11), (-42, 4.2)]), 0, 14),
        h.part(s.box(-37, -24, 15, 31), 0, 6.5),
    ]
    o = s.ring([(-24, -57), (5.7, -57), (5.7, 36), (-24, 36), (-24, 31), (-37, 31), (-37, 15), (-34.8, 11), (-42, 4.2), (-35, -3), (-31, -3.5), (-31, -17),
                (-39, -22.4), (-53.6, -27.6), (-47, -36), (-40, -43), (-34, -46.5), (-24, -49)])
    mark = ['###########',
            '###########',
            '...........',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '...........',
            '#####.#####',
            '#####.#####']
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
