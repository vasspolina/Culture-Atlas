"""Pyongyang Grand Theatre, Sungri Street, Pyongyang (Pyongyang Urban Design Institute, opened 1960; about 2,200 seats).

OpenStreetMap maps the footprint well, as 13 overlapping parts, but every one at 8 m and with no roof, so it stood as a
low slab. The plan here is taken from those parts (their corners are written out below in metres, so the file does not
read the model it replaces); the heights and roofs are from photographs of the front and its two front quarters
(Wikimedia Commons: "Pyongyang Grand Theatre - 02", "- 03", "front view", "in rainy day", and two by Laika ac). No view
of the sides or the back was found, and no published height: every height is estimated, scaled from the doors and the
people on the forecourt. Published: the year and the seats only.

What the photographs show: a stone base about 12.5 m high with a colonnade set back between two corner pavilions, each
carrying an open kiosk under a tiled roof; above the foyer a set-back upper storey under a broad hipped-and-gabled roof,
ridge parallel to the front; behind it, further roofs of the same kind, the last and tallest over the stage house.
The auditorium roof and everything behind the stage house are the least certain.

The theatre faces north-north-east, up Sungri Street. `along` runs with the facade, east-south-east; `out` runs to the
back, south-south-west: the front pavilions stand at out = -62, the back wall at out = 78.
"""


def draw(h):
    s = h.site(103.3)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def paljak(a0, a1, o0, o1, eave, hip, ridge):
        """A hipped-and-gabled roof: the hipped skirt on the whole box, the gabled top on its middle."""
        box(a0, a1, o0, o1, eave, hip, hip - eave, 'hipped')
        da, do = (a1 - a0) * 0.16, (o1 - o0) * 0.3
        box(a0 + da, a1 - da, o0 + do, o1 - do, eave + (hip - eave) * 0.55, ridge, ridge - eave - (hip - eave) * 0.55, 'gabled')

    # The ground it covers, as mapped.
    outline = s.ring([(21, -47), (21, -58), (28, -58), (28, -62), (39, -62), (39, -50), (37, -50), (37, -22.5), (33, -22.5),
                      (33, 22.7), (39.7, 22.7), (39.7, 50.3), (30.8, 50.3), (30.8, 57.1), (32.5, 57.1), (32.5, 73.7),
                      (20.2, 73.7), (20.2, 78.2), (-18.9, 78.2), (-18.9, 73.7), (-31.6, 73.7), (-31.6, 57.1), (-30, 57.1),
                      (-30, 50.2), (-38, 50.2), (-38, 22.6), (-33, 22.6), (-33, -22.5), (-36.2, -22.5), (-36.2, -50),
                      (-37.6, -50), (-37.6, -62), (-25.9, -62), (-25.9, -58), (-19.4, -58), (-19.4, -47)])

    # The foyer block: the stone base, its colonnade set back in the middle of the front.
    p.append(part(s.ring([(-36.2, -22.5), (-36.2, -58), (-19.4, -58), (-19.4, -47), (21, -47), (21, -58), (37, -58), (37, -22.5)]), 0, 12.5))
    # The two corner pavilions: a little above the base, then the open kiosk and its tiled roof.
    for a0, a1 in ((-37.6, -25.9), (28, 39)):
        box(a0, a1, -62, -50, 0, 13.5)
        box(a0 + 2.5, a1 - 2.5, -59.5, -52.5, 13.5, 17.5)
        box(a0 - 1, a1 + 1, -63, -49, 17.5, 21.5, 4, 'pyramidal')
    # The low tiled roofs to either side of the upper storey.
    box(-28, 30, -40, -24, 12.5, 16, 2.5, 'hipped')
    # The upper storey of the foyer, set back behind its balcony, and its hipped-and-gabled roof.
    box(-15.6, 17.7, -40.3, -13.7, 12.5, 21)
    paljak(-18.6, 20.7, -43.3, -10.7, 21, 25.5, 28.5)

    # The auditorium: low aisles either side, the hall between them, a roof across it.
    box(-33, -18, -22.5, 22.6, 0, 12)
    box(19.7, 33, -22.5, 22.7, 0, 12)
    box(-18, 19.7, -22.5, 22.6, 0, 20)
    paljak(-23.5, 25.5, -8, 22.7, 20, 24, 26.5)

    # The stage house, the tallest, with the side stages low around it.
    box(-38, 39.7, 22.6, 50.3, 0, 14)
    box(-20.8, 22.2, 22.6, 57.1, 0, 29)
    paljak(-23.8, 25.2, 19.6, 60.1, 29, 33, 35.5)

    # The back of the house, stepping down.
    box(-30, 30.8, 50.2, 64.6, 0, 14)
    box(-31.6, 32.5, 57.1, 73.7, 0, 11)
    box(-18.9, 20.2, 73.7, 78.2, 0, 8)

    # Its mark: the front, the great roof between the two roofed kiosks, the colonnade below.
    mark = ['...#####...',
            '.#########.',
            '...#.#.#...',
            '.#.#####.#.',
            '###.....###',
            '.#.......#.',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from the forecourt on Sungri Street, looking south-south-west at the front.
    return {'o': [outline], 'p': p, 'v': 193, 'g': mark}
