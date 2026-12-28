"""The Sand Museum, Tottori: the exhibition hall of 2012, one great shed on the hill with a wide low gable, its glazed
end looking west to the dunes under a roof that runs out to a point at the north corner.

Year from the visitors' pages (Japan Experience, Kanpai). Outline from OpenStreetMap (which names the hall) set against the
aerial picture of Japan's mapping agency; the west end from two photographs taken in the car park and the roof from
inside (Wikimedia Commons).
Estimated: the heights, worked out from the car-park photograph with the ground heights of Japan's mapping agency:
eaves about 8 m, ridge about 14 m above the ground at the west end. The city's 3D model has no building here.
The hill is drawn flat, so the concrete entrance at the foot of it, 5 m lower, is left out, with the shop in the car
park, which is a building of its own. The other sides were seen only from above. No source named the architect.
`along` runs south-east (127 degrees) with the ridge, `out` runs to the south-west side.
"""


def draw(h):
    s = h.site(127, 35.5396, 134.2383)

    def slope(pts, bearing):
        q = h.part(s.ring(pts), 7.8, 14.2, 6, 'skillion')
        q[5] = bearing
        return q

    p = [
        # The walls: the glazed west end stands back under the roof.
        h.part(s.ring([(-27.5, 7.8), (34, 8), (31.5, -20.5), (-24, -21), (-30.5, -17)]), 0, 7.8),
        # The two slopes, and the point of the roof at the north corner.
        slope([(-31.8, -6), (35.6, -6), (36.2, 9.6), (-30.5, 8.6)], 217),
        slope([(-31.8, -6), (35.6, -6), (34, -22), (-36.8, -22), (-35.2, -17)], 37),
        h.part(s.ring([(-36.8, -22), (-26, -22), (-26, -23), (-40.5, -27.4)]), 7.8, 8.3),
    ]
    o = s.ring([(-30.5, 8.6), (36.2, 9.6), (34, -22), (-26, -23), (-40.5, -27.4), (-35.2, -17), (-31.8, -6)])
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.']
    return {'o': [o], 'p': p, 'v': 95, 'g': mark}
