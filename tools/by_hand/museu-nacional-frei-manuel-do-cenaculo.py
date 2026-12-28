"""Museu Nacional Frei Manuel do Cenaculo, Largo do Conde de Vila Flor, Evora: the former archbishops' palace beside the cathedral.

A plain white block of three storeys under one tiled roof, four ranges round a square court with a lower cloister on all its sides.
The sources date the palace to the 16th and early 17th centuries; OpenStreetMap credits its renewal as a museum to Raul Hestnes Ferreira.
Plan: OpenStreetMap's outline and court (38 m by 39 m). Ridges, slopes and the cloister roof are off the aerial (Esri, corrected for its
lean). Heights are estimated from photographs of the square's side by the storeys and the door: eaves 11 m, ridge 13.6 m. A guess: the
cloister roof at 7.5 m, seen only from above. The ground falls about a metre to the west corner; the drawing is level. Left out: the
small pediment over the door, the roof hatches, and the library next door, which touches it at the north-east.
`along` runs east-north-east along the front on the square (bearing 58.9), `out` runs away from the square, from the middle of the block.
"""

EAST, SOUTH, WEST, NORTH = 58.9, 148.9, 238.9, 328.9      # the way a slope falls


def draw(h):
    s = h.site(58.9, 38.572038, -7.90705735)
    p = []

    def corners(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    wall, ridge, eaves = corners(-18.9, 18.9, -19.5, 19.5), corners(-15.3, 14.8, -14.4, 15.1), corners(-11.8, 10.7, -9.3, 10.7)
    # Each range slopes both ways from its ridge, mitred at the corners
    for k, (fall, back) in enumerate(((NORTH, SOUTH), (EAST, WEST), (SOUTH, NORTH), (WEST, EAST))):
        n = (k + 1) % 4
        for low, way in ((wall, fall), (eaves, back)):
            q = h.part(s.ring([low[k], low[n], ridge[n], ridge[k]]), 0, 13.6, 2.6, 'skillion')
            q[5] = way
            p.append(q)
    # The cloister round the open court
    a0, a1, o0, o1 = -4.7, 7.8, -7.3, 4.8
    p += [h.part(s.box(-11.8, 10.7, -9.3, o0), 0, 7.5), h.part(s.box(-11.8, 10.7, o1, 10.7), 0, 7.5),
          h.part(s.box(-11.8, a0, o0, o1), 0, 7.5), h.part(s.box(a1, 10.7, o0, o1), 0, 7.5)]
    # The front on the square: three rows of windows and the door under its pediment.
    mark = ['.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#####.#####',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(wall), s.box(a0, a1, o0, o1)], 'p': p, 'v': 105, 'g': mark}
