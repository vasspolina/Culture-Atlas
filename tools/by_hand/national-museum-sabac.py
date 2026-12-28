"""National Museum of Šabac, Masarikova 13: built in 1856-57 as the town's semi-gymnasium by the contractor Karel Ščasny; the museum
has had the ground floor since 1954 and the whole building since 1961 (the museum's site).

A freestanding two-storey block on a street corner. The middle of the front stands slightly forward and higher, under a hipped roof
of its own; the tiled main roof is hipped towards the crossroads and ends in a gable at the other end; a short wing
of the same height runs back from the middle.

Measured: the length (32.4 m), depth and back wing from two dated Esri aerial pictures, allowing for their lean. OpenStreetMap's
outline has the same place and form but is 2.5 m shorter and brings the middle too far forward. Solved from three photographs
together against that plan: the eaves 9.7 m, the middle's cornice 10.5 m, the ridge 13.6 m (each about 0.4 m either way), and the
middle's place and shallow projection. The back wing is known from above only: its height and gable are read from the aerial pictures.

`along` runs with the front from south-west to north-east (bearing 41), `out` runs south-east, away from Masarikova.
"""


def draw(h):
    s = h.site(41, 44.75532, 19.69269)
    part, ring, box = h.part, s.ring, s.box
    a0, a1, o0, o1 = -16.4, 16.0, -6.3, 6.4
    m0, m1, mo, top = -8.1, 7.8, -6.9, 13.6     # the middle of the front, and the ridge
    e, f = 9.7, 10.5
    apex = ((m0 + m1) / 2, 0)

    def face(pts, base, falls):    # one plane of the middle's hipped roof
        q = part(ring(pts), 0, top, top - base, 'skillion')
        q[5] = falls
        return q
    p = [part(box(a0, 2, o0, o1), 0, top, top - e, 'hipped'),
         part(box(-6, a1, o0, o1), 0, top, top - e, 'gabled'),
         face([(m0, mo), (m1, mo), apex], f, 311),
         face([(m0, mo), apex, (m0, 0)], f, 221),
         face([(m1, mo), (m1, 0), apex], f, 41),
         part(box(-7.2, 3.9, 0, 11.8), 0, 13.0, 13.0 - e, 'gabled')]
    p[0][5], p[1][5], p[5][5] = 131, 131, 41
    outline = ring([(a0, o0), (m0, o0), (m0, mo), (m1, mo), (m1, o0), (a1, o0), (a1, o1), (3.9, o1), (3.9, 11.8),
                    (-7.2, 11.8), (-7.2, o1), (a0, o1)])
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 100, 'g': mark}
