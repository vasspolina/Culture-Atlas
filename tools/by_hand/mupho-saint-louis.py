"""Musée de la Photographie de Saint-Louis (MuPho), Rue Ibrahima Sarr: the corner house that is the first of its houses, called
La Villa on the museum's own map.

A dark two-storey town house on a street corner, with a parapet, an attic storey under a low tiled roof set back behind it,
three brick arches of a loggia over a long balcony on one street and a long balcony under its own tiled roof on the other.
The museum's sign and banner hang on it in the press photographs of the opening (Jeune Afrique, Afrique in visu, Radio-Canada).
The outline, an L of two wings round a small court, is OpenStreetMap's, which gives it the museum's name. The two street fronts,
measured in perspective on the photograph of the corner, are in the same proportion as the mapped 18.6 and 15.2 m, and the
places on them are read off it with those lengths.
Heights are measured against the camera's eye level, the door and the person standing in it: cornice 7.5 m, parapet
8.3 m, the attic's eaves 9.9 m. The ridge (11.1 m) cannot be seen from the street and is an estimate, and so are the walls to
the court: no photograph of the back was found.
`along` runs west to east along the front; `out` runs south, into the block. The middle of the frame is the record's pin.
"""


def draw(h):
    s = h.site(107, 16.0238866, -16.5052765)
    p = []
    W, E, N = -15.7, 2.9, -2.9

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The loggia's three arches lie between these two points; the rooms go round it.
    a0, a1 = -8.9, -2.7
    box(W, E, -1.3, 5.0, 0, 7.7)
    box(W, a0, N, -1.3, 0, 7.7)
    box(a1, E, N, -1.3, 0, 7.7)
    box(a0, a1, N, -1.3, 0, 4.0)
    box(a0, a1, N, -1.3, 6.8, 7.7)
    # the piers, and the arches stepped over them
    w = (a1 - a0) / 3
    for i in range(4):
        c = a0 + w * i
        for d, z in ((0.25, 4.0), (0.5, 6.0), (0.8, 6.45)):
            box(max(a0, c - d), min(a1, c + d), N, N + 0.45, z, 6.8)
    # The two wings behind: along the street to the east, and the short one to the west, a small court between them.
    box(W, -5.0, 5.0, 9.4, 0, 7.7)
    box(-2.45, E, 5.0, 12.2, 0, 7.7)
    # The parapet on the two streets.
    box(W, E, N, N + 0.35, 7.7, 8.3)
    box(E - 0.35, E, N, 12.2, 7.7, 8.3)
    # The attic storey, set back from the parapet, under its low roof.
    box(-8.9, 2.1, -2.1, 5.0, 7.7, 11.1, 1.2, 'hipped')
    box(-2.45, 2.1, 1.5, 7.3, 7.7, 10.7, 0.8, 'hipped')
    # The balcony before the loggia, and the long one round the corner, with its tiled roof on posts.
    box(-11.0, -1.6, N - 0.95, N, 3.8, 4.1)
    box(E, E + 1.1, -1.0, 7.3, 3.8, 4.1)
    p.append(h.part(s.box(E, E + 1.3, -1.2, 7.5), 6.5, 6.8))
    p.append(h.part(s.box(E, E + 0.7, -1.2, 7.5), 6.8, 7.1))
    for o in (-0.9, 1.8, 4.5, 7.2):
        box(E + 0.95, E + 1.1, o - 0.08, o + 0.08, 4.1, 6.5)
    # The front: the attic, the roof line, three arches over the balcony, the door to the right.
    mark = ['.#######...',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.#..#..#.#',
            '#.#.....#.#',
            '##.......##',
            '###########',
            '#.#.#.##..#',
            '#.#.#.##..#',
            '########..#']
    o = [s.ring([(W, N), (E, N), (E, 12.2), (-2.45, 12.2), (-2.45, 5.0), (-5.0, 5.0), (-5.0, 9.4), (W, 9.4)])]
    return {'o': o, 'p': p, 'v': 240, 'g': mark}
