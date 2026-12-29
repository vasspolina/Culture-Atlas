"""The National Transport Museum of Ireland, Howth: the Heritage Depot, one very wide corrugated shed in the demesne farmyard.

A single shallow gable, 40 m across and 32 m deep, white below and blue sheeting above, faces the yard on the south-east; a lower,
narrower shed is joined to its south-west side. Plan: OpenStreetMap's outline. The ridge in the middle of the width and the lower
shed's own roof are read off six dated aerials (Esri, 2016 to 2025). Estimated: ridge 8 m, from how far the front leans on the
2025 aerial; eaves 3.2 m, beside the vehicles parked before it in photographs; the lower shed 3 m, drawn flat. Left out: the
other farm sheds round the yard, which stand apart, and the vehicles. The photographs show only the west half of the front.
`along` runs with the front (bearing 76), `out` to the yard, from 53.386807 N, 6.081035 W.
"""


def draw(h):
    s = h.site(76, 53.386807, -6.081035)
    shed = h.part(s.box(-22.4, 17.3, -17.4, 14.2), 0, 8, 4.8, 'gabled')
    shed[6] = 1     # the ridge runs front to back, across the longer side
    p = [shed, h.part(s.box(-31, -22.4, -17.4, 6.2), 0, 3)]
    o = [(-31, -17.4), (17.3, -17.4), (17.3, 14.2), (-22.4, 14.2), (-22.4, 6.2), (-31, 6.2)]
    # The wide gable on the yard, two doors in it.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#..#####..#',
            '#..#####..#']
    return {'o': [s.ring(o)], 'p': p, 'v': 346, 'g': mark}
