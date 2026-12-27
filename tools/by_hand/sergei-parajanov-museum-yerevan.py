"""Sergei Parajanov Museum, Yerevan: a two-storey house of dark lava, pink stone and brick with carved timber balconies,
on the edge of the Hrazdan gorge. Three volumes stand in a row along the lane above the gorge, a small court opens on the
east side, and a walled terrace with an arched drinking fountain at its tip points north.

Sources: OpenStreetMap way 537461709 (outline), the Esri satellite view (which volumes the outline holds, roofs, terrace)
and photographs from the north, the lane and the east side (Flickr, eurasia.travel, armeniadiscovery.com). The satellite
view lies about 7 m south of the map here; the drawing keeps the map's place. No plan or published height was found.
Measured: the outline; from the satellite view, moved to match it: the divisions and the terrace. Estimated: every height,
from the doors, the storeys and the people in the photographs (roofs 8.0 to 9.2 m, terrace wall 3.6 m), and where along the
walls the balconies hang. The south end is seen only from above and its height is the least certain.
`along` runs north along the lane, `out` runs east, both from the house's north-west corner.
"""


def draw(h):
    s0 = h.site(340.9)
    lon, lat = s0.at(6.2, -6.3)
    s = h.site(340.9, lat, lon)
    def gable(ring, base, top, roof, across):
        q = h.part(ring, base, top, roof, 'gabled')
        q[6] = across
        return q
    def balcony(a0, a1, o0, o1, wall, across):
        out = max(o0, o1) if wall < max(o0, o1) else min(o0, o1)      # its open edge
        post = lambda a: h.part(s.box(a, a + 0.25, *sorted((out, out + (0.25 if out < wall else -0.25)))), 5.2, 7.2)
        return [h.part(s.box(a0, a1, o0, o1), 4.0, 5.2), post(a0), post(a1 - 0.25),
                gable(s.box(a0 - 0.2, a1 + 0.2, o0, o1), 7.2, 8.1, 0.7, across)]
    p = [
        h.part(s.ring([(-12.2, 0), (0, 0), (1.5, 10.4), (-9.8, 11.6), (-12.2, 11.6)]), 0, 8.8),         # north house
        h.part(s.ring([(-12.2, 0.4), (-0.5, 0.4), (0.9, 10.0), (-12.2, 11.2)]), 8.8, 9.0),              # its roof edge
        h.part(s.box(-24.4, -12.2, 0.15, 7.9), 0, 8.2),                                                 # pink middle with the door
        h.part(s.ring([(-15.0, 7.9), (-13.8, 15.4), (-9.5, 14.3), (-9.8, 11.6), (-12.2, 11.6), (-12.2, 7.9)]), 0, 7.4),  # east annex
        h.part(s.ring([(-24.2, 0), (-23.8, 18.9), (-32.1, 19.4), (-36.0, 0)]), 0, 9.2),                 # south house
        h.part(s.box(-23.0, -16.2, 7.9, 9.3), 3.6, 4.0),                                                # gallery on the court
        # walled terrace, and the fountain at its tip
        h.part(s.ring([(0.0, 0.2), (5.3, 1.3), (12.0, 3.4), (11.4, 10.0), (7.8, 10.9), (1.5, 10.3)]), 0, 3.6),
        h.part(s.ring([(12.0, 3.4), (17.2, 5.0), (16.7, 8.2), (11.4, 10.0)]), 0, 4.2),
        h.part(s.box(-17.6, -15.6, -0.9, 0.15), 0, 0.5),                                                # doorstep
    ]
    p += balcony(-6.4, -3.4, -1.7, 0, 0, 1)                 # over the lane
    p += balcony(-33.0, -30.0, -1.7, 0, 0, 1)
    p += balcony(-5.6, -2.8, 11.0, 12.7, 11.0, 1)           # east side
    o = s.ring([(0, 0), (1.5, 10.4), (-9.8, 11.6), (-9.5, 14.3), (-13.8, 15.4), (-15.0, 7.6), (-24.7, 7.9), (-23.8, 18.9), (-32.1, 19.4), (-36.0, 0)])
    return {'o': [o], 'p': p, 'v': 145, 'g': [
        '..########.',
        '..#......##',
        '..#.##.#.##',
        '..#.##...##',
        '..#......##',
        '######...#.',
        '##..######.',
        '#....#####.',
        '#....#####.',
        '#....#####.',
    ]}
