"""Zornmuseet, Vasagatan 36, Mora: Ragnar Ostberg's brick museum for Anders Zorn's collection (opened 1939), with the
later white and red gallery building and glazed entrance behind it.

No open measured heights reach Mora (Lantmateriet's surface model needs an account), so the heights are worked out from
photographs whose cameras were solved against the mapped corners. Two visitors' photographs from the lawn give the brick
eaves as 9.5 and 8.8 m and the front of the gallery building as 8.7 and 8.3; two frontal ones, scaled on its mapped
width, give that front 9.0 and the brick eaves 0.3 to 0.4 more. Drawn: brick eaves 9.2, ridge 14.8, gallery front 8.8,
the low rear part and the entrance link 7.0. Take them as good to about half a metre.
Plan: OpenStreetMap, set against the satellite picture (hipped roof, gallery roof in shade).
The gallery's roof is highest at the front and falls back to the level of the link: seen on the slanted entrance side
and at its east end. ESTIMATED: that everything behind that slope is one flat level; no photograph shows the back.
Chimneys, the steps at the south end and the statue on the lawn are left out.
`along` runs across the brick building, about east (bearing 75); `out` runs down its length to Vasagatan, about south.
"""


def draw(h):
    s = h.site(75, 61.006944, 14.538056)
    brick = [(-11.9, -21), (-0.3, -21), (-0.5, 17.2), (-12.1, 17.2)]
    front = [(2.4, -20.8), (15.7, -21.2), (15.6, -24.9), (-0.9, -24.5)]
    rear = [(-14.7, -24.4), (-0.9, -24.5), (15.6, -24.9), (15.4, -38.7), (-15, -38.2)]
    link = [(-10.2, -24.4), (-6, -24.4), (-5.9, -21), (-10.2, -21)]
    slope = h.part(s.ring(front), 0, 8.8, 1.8, 'skillion')
    slope[5] = 345      # the roof falls away from the lawn, to the north
    P = [h.part(s.ring(brick), 0, 14.8, 5.6, 'hipped'), slope, h.part(s.ring(rear), 0, 7), h.part(s.ring(link), 0, 7)]
    o = s.ring([(-12.1, 17.2), (-0.5, 17.2), (-0.3, -21), (-5.9, -21), (-6, -24.4), (-0.9, -24.5), (2.4, -20.8), (15.7, -21.2),
                (15.4, -38.7), (-15, -38.2), (-14.7, -24.4), (-10.2, -24.4), (-10.2, -21), (-11.9, -21)])
    return {'o': [o], 'p': P, 'v': 325, 'g': [
        '...#.......',
        '..###......',
        '.#####.....',
        '#######....',
        '#.#.#.#####',
        '#.#.#.#.#.#',
        '#######.#.#',
        '#######.###',
        '#######.###']}
