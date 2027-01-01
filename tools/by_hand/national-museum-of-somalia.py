"""National Museum of Somalia (Matxafka Qaranka), Mogadishu, beside the National Theatre; reopened in 2020.

A long oval of four storeys round a narrow open court, every storey an arcaded gallery, with a taller square block
of five storeys in the middle of the south side, where the entrance canopy is. From photographs of the gate with its
sign "The National Museum of Somalia" and the block behind it (awe-inspiringplaces.com), of the curved front with the
block from the south-west (Tripadvisor's page for the museum, Wikipedia's article), of the court from inside, and
Esri's aerial view, from which the plan is measured: about 78 m by 42 m, the court about 45 m by 9 m. OpenStreetMap
does not map it. No height is published: 15 m for the oval (four storeys and a parapet) and 18.5 m for the block
(five storeys) are read from the storeys in the photographs. A white roof that touches the east end in the aerial
view is left out: no photograph shows it, and it may be a neighbour.
`along` runs with the oval's long axis to the east-north-east; `out` runs to the south-south-east, to the entrance.
"""
import math


def draw(h):
    s = h.site(63, 2.0376903, 45.3380929)
    part = h.part
    R, r, L, H = 21.0, 4.3, 18.0, 15.0
    p = [part(s.box(-L, L, -R, -r), 0, H),
         part(s.box(-L, L, r, R), 0, H),
         part(s.arc(L, 0, r, R, -90, 90), 0, H),
         part(s.arc(-L, 0, r, R, 90, 270), 0, H),
         # The entrance block on the south side with its canopy.
         part(s.box(-11.5, 9.5, 15, 32.5), 0, 18.5),
         part(s.box(-6, 4, 32.5, 36), 4.3, 5.1)]
    cap = lambda a, d0, d1: [(a + R * math.cos(math.radians(d)), R * math.sin(math.radians(d)))
                             for d in range(d0, d1 + 1, 15)]
    o = [s.ring(cap(L, -90, 90) + cap(-L, 90, 270)), s.box(-11.5, 9.5, 15, 32.5)]
    # Its mark: the curved front, tier over tier of arches.
    mark = ['..#######..',
            '.#########.',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 333, 'g': mark}
