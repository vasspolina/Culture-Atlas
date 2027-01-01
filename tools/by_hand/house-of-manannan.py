"""The House of Manannan, Peel: the museum of 1997 on the quay, built onto Peel's old railway station; a square stone tower,
a white gable with one great arched window, and slate roofs round a small court.

Plan: OpenStreetMap's outline (way 59700879, from the island government's aerial imagery), 73 by 36 m, with the Esri aerial
for the roofs; the aerial is in deep shadow, so the split into roofs is partly estimated.
No height is published. Read from the photographs taken in the court, against the doors and the people: the arched gable about
8.5 m to its point, the low range beside it 3 m to the eaves, the two-storey block on the quay about 7 m to the eaves and
10 m with its set-back top, the hall behind about 12.5 m to the ridge, the tower about 14 m to the eaves and 16.5 m to the
top of its cap, the old station about 7.5 m to its ridges. Estimated from the aerial alone: the ranges along Mill Road and the
south-west end (7 to 8 m).
Left out: the sculpture of the boat crew in the court, the flagpoles, the station's porch canopy and the tower's oriel windows.
`along` runs north-east (bearing 35.5) with the quay, `out` runs south-east to Mill Road; the court is at the north corner.
"""


def draw(h):
    s = h.site(35.5)

    def roof(a0, a1, o0, o1, base, top, rise, shape, across=0):
        return [[s.box(a0, a1, o0, o1)], base, top, rise, shape, None, across]
    p = [
        roof(-24, 13.4, -5, 8, 0, 12.5, 3.5, 'gabled'),              # the hall, its gable end to the court
        h.part(s.box(-28.6, 13.4, -17.8, -5), 0, 7),                 # the block along the quay
        roof(-26, 11, -16, -6, 7, 10, 1.2, 'hipped'),                # its set-back top
        roof(13.4, 16.6, -14.5, -5, 0, 8.5, 3, 'gabled', 1),         # the arched gable
        h.part(s.box(9.5, 14, 0.5, 5), 0, 14),                       # the tower
        roof(9.1, 14.4, 0.1, 5.4, 14, 16.5, 2.5, 'gabled'),
        roof(15.9, 26, 0, 8, 0, 5.5, 2.5, 'skillion'),               # the low range at the back of the court
        roof(-32.2, 38.9, 8, 17.8, 0, 7, 3, 'gabled'),               # the range along Mill Road
        roof(-32.3, -24, -13.6, 8, 0, 8, 3, 'hipped'),               # the south-west end
        roof(25.9, 38.9, -5.9, 8, 0, 7.5, 3.5, 'hipped'),            # the old station
        roof(35.1, 40.7, -8.5, 1.4, 0, 7.5, 3, 'gabled'),            # its gable to the street
    ]
    p[6][5] = 305.5     # the low range's roof falls to the court
    o = [(-28.6, -17.8), (13.4, -17.8), (13.4, -15.5), (15.9, -15.4), (15.9, 0.1), (25.9, 0.0), (25.9, -5.9), (35.1, -5.9),
         (35.1, -8.5), (40.2, -8.5), (40.8, 1.4), (38.8, 1.4), (38.9, 17.6), (-32.2, 18.2), (-32.4, -13.6)]
    # The tower behind the arched gable.
    mark = ['.###.......',
            '.###.......',
            '.#.#.......',
            '.###...#...',
            '.###..###..',
            '.###.#####.',
            '####.##.##.',
            '####.#...#.',
            '####.#...#.',
            '####.#...#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 215, 'g': mark}
