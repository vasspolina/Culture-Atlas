"""Carnegie Museum of Art, Pittsburgh: the Sarah Mellon Scaife Galleries, 4400 Forbes Avenue (Edward Larrabee Barnes,
opened 1974; Sculpture Court with Dan Kiley).

The record's pin stands on the Scaife wing, which OpenStreetMap outlines as "Carnegie Museum of Art" (way 31899525,
part of the Carnegie Institute and Library relation); the 1895 and 1907 Carnegie Institute building to the west, where
the museum also has the Hall of Sculpture and Hall of Architecture, is mapped with the natural history museum and is
left out here. OpenStreetMap gives the Scaife wing no height. Sources: OpenStreetMap's outline, which fits the roof
in Esri World Imagery to within the photograph's offset; that aerial view (the long skylight ridges over the main
galleries, the lower flat wing with a sawtooth front along Forbes Avenue west of them, the courtyard and the green
glass roof south of it); and Wikimedia Commons photographs: "Carnegie Museum of Art Pittsburgh.jpg" (the Forbes Avenue
front from the north-west), "Carnegie Museum of Art.JPG" (the same front from the west), "Carnegie Art Museum rear
view.jpg" (the south side) and two views from inside into the Sculpture Court. The museum publishes the stone
(Norwegian larvikite) and the upper-floor, roof-lit galleries, but no heights. Every height here is an estimate:
from people in the photographs the glazed, recessed ground floor is about 4.5 m and the stone box tops out near
13.5 m, with a lower block set back at its east end (about 7.5 m); the shadows in the aerial view make the sawtooth
wing about 9.5 m; the skylight ridges and the glass roof are guesses from the aerial view and the rear photograph. `along` runs east-north-east with Forbes Avenue;
`out` runs south-south-east, away from the avenue: the front is at out = -37.6, the building from along = -71.6
(against the 1907 building) to 34.
"""


def draw(h):
    s = h.site(71.6)
    part = h.part
    p = []
    # The outline OpenStreetMap maps, in metres along and out: the sawtooth front of the west wing, the entrance notch,
    # the main block, and the L round the Sculpture Court (the court itself lies outside, between out -17.5 and 20.5).
    outline = [(-71.6, -37.2), (-64.7, -37.0), (-64.8, -34.2), (-55.2, -37.1), (-55.3, -34.3), (-45.8, -37.5),
               (-45.6, -34.5), (-36.3, -37.6), (-36.2, -34.8), (-26.6, -37.6), (-26.7, -27.8), (-22.4, -28.0),
               (-22.4, -37.6), (33.8, -37.6), (33.8, -4.9), (34.2, 35.9), (-21.6, 36.8), (-64.2, 36.0),
               (-64.3, 20.9), (-34.6, 20.5), (-34.7, -17.8), (-70.9, -17.1)]
    o = s.ring(outline)
    # The west wing along Forbes Avenue, in front of the court: lower, flat, its front in angled bays.
    wing = [(-71.6, -37.2), (-64.7, -37.0), (-64.8, -34.2), (-55.2, -37.1), (-55.3, -34.3), (-45.8, -37.5),
            (-45.6, -34.5), (-36.3, -37.6), (-36.2, -34.8), (-26.6, -37.6), (-26.7, -27.8), (-22.4, -28.0),
            (-22.4, -17.6), (-70.9, -17.1)]
    p.append(part(s.ring(wing), 0, 9.5))
    # The east side of the court, joining the wing to the south strip, at the wing's height.
    p.append(part(s.box(-34.7, -22.4, -17.7, 20.6), 0, 9.5))
    # The south strip under the green glass roof, between the court and the 1907 building's back.
    p.append(part(s.box(-64.2, -34.6, 20.6, 36.2), 0, 6.0))
    p.append(part(s.box(-63.0, -35.8, 21.8, 35.0), 6.0, 8.0, 2.0, 'hipped'))
    p.append(part(s.box(-34.6, -22.0, 20.6, 36.6), 0, 9.5))
    # The main block: the glazed ground floor, set back under the stone box on the Forbes Avenue front.
    p.append(part(s.box(-22.4, 26.0, -33.4, 36.4), 0, 4.5))
    # The stone gallery storey over it, to about 13.5 m.
    p.append(part(s.box(-22.4, 26.0, -37.6, 36.4), 4.5, 13.5))
    # The east end: a lower stone block, set back from the front, that the photograph from the north-west shows
    # beside the box.
    p.append(part(s.box(26.0, 34.0, -34.0, 36.0), 0, 7.5))
    # The roof lights: eight long glazed ridges over the upper galleries, running with the avenue.
    n, o0, o1 = 8, -33.0, 33.0
    w = (o1 - o0) / n
    for i in range(n):
        p.append(part(s.box(-19.0, 22.5, o0 + i * w + 0.4, o0 + (i + 1) * w - 0.4), 13.5, 15.3, 1.8, 'gabled'))
    # Its mark: the dark stone box held up over its glazed ground floor, the lower east block to its left.
    mark = ['....#######',
            '....#######',
            '....#######',
            '###.#######',
            '###.#######',
            '#.#.#..#..#',
            '###########']
    # Seen from across Forbes Avenue to the north-west, as in the photographs: the camera looks south-south-east.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
