"""Alexandria Museum of Art, Louisiana: a dark brick hall with a drum of pale panels carried on columns over its door, joined to the old
stone-fronted bank on the corner of Second and Murray Streets.

Measured: the plan and every roof height come from the open USGS laser survey of 2018 (LA_Sabine_River_Lidar_A4_2018), read in this
frame: hall 14.7 m, drum 13.1 m, old bank 10.7 m with its street parapet at 12 m, rooflight 19.4 m, side porch 6.6 m, lean-to 4.4 m.
The OpenStreetMap outline agrees to about a metre, but leaves out the porch and the lean-to. Heights are above the forecourt.
Estimated from photographs: the underside of the drum (7.1 m), the underside of the small bay on the river side (8 m), the four
columns' places, the glass walls of the rooflight.

`along` runs north-east (toward the river), `out` south-east (away from the forecourt); zero is the record's pin of December 2026.
"""
import math


def draw(h):
    s = h.site(45, 31.3122, -92.4442)
    p = []
    add = lambda ring, base, top, roof=0, shape='': p.append(h.part(ring, base, top, roof, shape))
    # the new hall
    add(s.box(-12.3, 14.9, -14.6, 2.9), 0, 14.7)
    add(s.box(-3.6, 10.2, -10, 1.4), 14.7, 16, 1.2, 'hipped')
    add(s.box(-0.6, 4.4, -7, -1.6), 14.7, 17.6)
    add(s.box(-0.6, 4.4, -7, -1.6), 17.6, 19.4, 1.8, 'pyramidal')
    # the drum over the door: a piece of a circle on a chord 21 m wide
    a = math.degrees(math.asin(10.4 / 12.2))
    c = -14.6 + math.sqrt(12.2 ** 2 - 10.4 ** 2)
    front = [(1 + 12.2 * math.sin(math.radians(t)), c - 12.2 * math.cos(math.radians(t))) for t in [-a + 2 * a * i / 20 for i in range(21)]]
    drum = s.ring(front)
    add(drum, 7.1, 13.1)
    for x, y in ((-7.4, -15.9), (-2.2, -19), (4.2, -19), (9.4, -15.9)):
        add(s.circle(x, y, 0.55, 12), 0, 7.1)
    # the old bank, and its parapet along Second Street
    add(s.box(-12.6, 10.9, 2.9, 20), 0, 10.7)
    add(s.box(-12.6, -11.3, 2.9, 20), 10.7, 12)
    # river side: lean-to, vaulted porch, upper bay
    add(s.box(10.9, 14.6, 2.9, 17.3), 0, 4.4)
    add(s.box(18.3, 19.6, -14.3, -13.3), 0, 4.8)
    add(s.box(18.3, 19.6, -7.2, -6.2), 0, 4.8)
    add(s.box(14.9, 19.6, -14.3, -6.2), 4.8, 6.6, 1.8, 'round')
    p[-1][6] = 1    # the vault runs out from the wall
    add(s.box(14.9, 16.6, -2.4, 1.4), 8, 12.7)
    o = s.ring([(-12.6, 20), (-12.6, 2.9), (-12.3, 2.9), (-12.3, -14.6)] + front + [(14.9, -14.6), (14.9, 2.9), (14.6, 17.3), (10.9, 17.3), (10.9, 20)])
    return {'o': [o], 'p': p, 'v': 135, 'g': [
        '....###....',
        '###########',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.........#',
        '##.#####.##',
        '##.##.##.##',
        '##.#...#.##',
        '##.#...#.##']}
