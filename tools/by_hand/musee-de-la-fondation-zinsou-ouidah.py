"""Musée de la Fondation Zinsou, Ouidah: the Villa Ajavon, an Afro-Brazilian house of 1922, restored by the
Fondation Zinsou and opened in 2013 as its museum of contemporary African art. Two floors: a pavilion at each end
under a small attic with a red pyramid roof, and between them a loggia on both floors with a curved gable over its
middle. The pavilion at the street corner holds the entrance.

The ground is OpenStreetMap's way 481180739, which the pin stands on and Esri World Imagery (zoom 18, coarse) bears
out: a red roof 24 m long running north-west to south-east. The front comes from photographs with the red "Le Musée"
signs on the corner pavilion (the foundation's own site, RFI, Tripadvisor, a Flickr view). Nothing is published for
the heights. Read from the photographs: two tall floors and a parapet, 9.5 m (people at the door); the loggia's floor
at 4.3 m; the attics about 1.2 m of wall with a low pyramid. Estimated: the roofs behind the parapets (1.5 m), the
depth of the loggia (2.6 m), how far back the attics reach.

`along` runs with the front (bearing 146, south-east, to the street corner), `out` runs to the front, south-west; both
from the west corner of the building.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(146, lat + 5.0 / 111320, lon - 19.6 / 110635)
    p = []

    def add(pts, z0, z1, roof=0, shape=''):
        p.append(h.part(s.ring(pts), z0, z1, roof, shape))

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        add([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], z0, z1, roof, shape)

    west = [(0, 0.1), (6.7, 0.1), (6.7, -14.6), (0, -14.6)]
    east = [(17.0, 0.4), (23.6, 0.4), (28.3, -15.4), (21.6, -17.4), (20.5, -12.2), (17.0, -12.2)]
    # The two pavilions, with a hipped roof behind the parapet and the attic over the front.
    add(west, 0, 9.5)
    add(east, 0, 9.5)
    box(.8, 5.9, -13.8, -6.2, 9.5, 11, 1.5, 'hipped')
    add([(18.2, -6.2), (25.0, -6.2), (27.0, -14.6), (22.2, -16.0), (21.2, -11.4), (18.2, -11.4)], 9.5, 11, 1.5, 'hipped')
    box(.9, 5.8, -5.4, -.7, 9.5, 12, 1.3, 'pyramidal')
    box(17.9, 23.0, -5.2, -.5, 9.5, 12, 1.3, 'pyramidal')
    # The middle: the wall behind, the loggia of four bays on both floors, the gable over it.
    box(6.7, 17.0, -12.2, -3.5, 0, 9)
    box(7.3, 16.4, -11.6, -4.1, 9, 10.5, 1.5, 'hipped')
    box(6.7, 17.0, -3.5, -.9, 4.0, 4.5)
    box(6.7, 17.0, -3.5, -.9, 8.4, 9)
    for a in (9.1, 11.7, 14.3):
        box(a - .25, a + .25, -1.4, -.9, 0, 8.4)
    box(10.4, 13.3, -1.3, -.9, 9, 10.3)

    outline = [s.ring([(0, 0.1), (6.7, 0.1), (6.7, -.9), (17.0, -.9), (17.0, 0.4), (23.6, 0.4), (28.3, -15.4),
                       (21.6, -17.4), (20.5, -12.2), (6.7, -12.2), (6.7, -14.6), (0, -14.6)])]
    # Two pavilions under their pyramid caps, the loggia and its gable between.
    mark = ['.#.......#.',
            '###..#..###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
