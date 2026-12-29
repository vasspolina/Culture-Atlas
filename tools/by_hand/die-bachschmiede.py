"""Die Bachschmiede, Wals (culture centre of the municipality, in an old smithy by the stream; opened 2008).

The old smithy with its half-hipped roof, a lower range behind it, a flat-roofed room against the churchyard wall, and the
timber-clad hall to the south, with an uneven ridged roof, one hipped end and a gable at the street corner. Measured, from
Austria's open 1 m laser surface model (BEV, ALS DSM 2023), counted from the yard by the stream at 431.6 m: hall ridge
13.0, its eaves 8.6 (stream) and 10.8 (churchyard), smithy ridge 12.7, range behind 11.5, flat roof 7.8. Plan:
OpenStreetMap's outlines. From photographs (wals-siezenheim.at, euregio-salzburg.info, meinbezirk.at): the gable, the
lean-to roof along the hall's yard side and the terrace between the houses, whose heights are estimates. The churchyard
behind lies 9 to 13 m higher than the yard and is not drawn; the parish church is not part of the centre.
`along` runs south-south-east down the stream toward the street, `out` west-south-west to the stream.
"""
import math


def draw(h):
    B = 159
    s = h.site(B, 47.7909, 12.9642)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # The hall: walls, then the four planes of its roof, the street gable and the lean-to.
    add([(5.4, 6.2), (20, 6.1), (29.5, 5.2), (30.5, 3.8), (30.5, -7.5), (28.7, -9.8), (13, -10), (5.4, -7.4)], 0, 8.6)
    add([(5.4, 0), (26, 0), (28.3, -9.8), (13, -10), (5.4, -7.4)], 8.6, 10.8)
    plane([(5.2, 0), (27, 0), (32.9, 7.3), (5.2, 7.3)], 8.6, 13, 4.4, 0, 1)
    plane([(5.2, 0), (27, 0), (30, -11), (13, -11), (5.2, -8.2)], 10.6, 13, 2.2, 0, -1)
    plane([(27, 0), (32.9, 7.3), (32.9, -7.5), (30, -11)], 8.6, 13, 4.4, 1, 0)
    plane([(22, 2), (28, 2), (28, 8), (22, 8)], 8.5, 11.9, 3.3, -1, 0)
    plane([(28, 2), (33, 2), (33, 8), (28, 8)], 8.5, 11.9, 3.3, 1, 0)
    plane([(5.4, 6.1), (29, 5.6), (29, 8.2), (5.4, 8.4)], 2.8, 3.7, .7, 0, 1)
    # The smithy with its half-hipped roof.
    add([(-7.5, .4), (2.6, .4), (2.8, 11.2), (-7.5, 11.2)], 0, 7.4)
    q = h.part(s.ring([(-7.5, 0), (3.6, 0), (3.6, 11.6), (-7.5, 11.6)]), 7.4, 12.7, 5.3, 'half-hipped')
    q[5] = (B + 90) % 360
    p.append(q)
    # The range behind it, and the flat roof and rounded end against the churchyard wall.
    add([(-20.2, .4), (-7.5, .4), (-7.5, 10.4), (-20.2, 10.4)], 0, 7)
    plane([(-20.4, 4.6), (-7.5, 4.6), (-7.5, 10.8), (-20.4, 10.8)], 7, 11.5, 4.5, 0, 1)
    plane([(-20.4, 0), (-7.5, 0), (-7.5, 4.6), (-20.4, 4.6)], 7, 11.5, 3.4, 0, -1)
    add([(-20, -5), (-.5, -5.2), (5.4, -7.5), (5.4, .4), (-20.2, .4)], 0, 7.8)
    add([(-20.2, 4.3), (-22.3, 4.4), (-25.5, 2.9), (-26.6, -1.2), (-23.1, -3.7), (-19.9, -3.9)], 0, 6.6)
    # The passage between the two houses: a glazed room under a terrace.
    add([(2.5, .4), (5.4, .4), (5.4, 2), (2.5, 2)], 0, 5.6)
    add([(2.5, 2), (5.4, 2), (5.4, 7.2), (2.5, 7.2)], 0, 3.3)
    o = [s.ring([(5.4, 6.2), (20, 6.1), (29.5, 5.2), (30.5, 3.8), (30.5, -7.5), (28.7, -9.8), (13, -10), (5.4, -7.4), (-.5, -5.2), (-20, -5), (-19.9, -3.9),
                 (-23.1, -3.7), (-26.6, -1.2), (-25.5, 2.9), (-22.3, 4.4), (-20.2, 4.3), (-20.2, 10.4), (-7.5, 10.4), (-7.5, 11.2), (2.8, 11.2), (2.5, 7.2), (5.4, 7.2)])]
    mark = ['.......#...',
            '......###..',
            '..#..#####.',
            '.#########.',
            '###########',
            '#.#.#######',
            '###.#######',
            '#.#.#.....#',
            '###.#.#.#.#',
            '#.#.#.#.#.#']
    # From the street, looking north-east: the hall's gable with the smithy beyond it.
    return {'o': o, 'p': p, 'v': 35, 'g': mark}
