"""Crow Museum of Asian Art, 2010 Flora Street, Dallas Arts District.

The museum fills the Pavilion of the Trammell Crow Center (Skidmore, Owings and Merrill, 1985): a separate two-storey
building north-west of the tower, on the Flora Street side of its plaza, rebuilt inside as galleries for the museum's
opening in December 1998. It holds the whole pavilion (galleries on both floors, a mezzanine and a skybridge under the
glass roof), not part of the tower, so it is drawn on its own; the tower and its podium are not drawn here.

It is a closed box of red-brown granite round a low glazed roof. In the middle of each long side an open frame in the
shape of a gable stands on the parapet, and a beam joins the two points across the roof. The museum's newer second
site, by Morphosis in Richardson, is another building.

Sources: OpenStreetMap (way 450893357, tagged with the museum's name, address and Wikidata Q7833157) for the place and the
width, 18.2 m. Its length, 68.5 m, takes in the steps at the ends: on the Esri World Imagery aerial (zoom 19) the building
is 59 to 60 m long, which is used here; the aerial also shows the glazed hipped roof, the beam and the two frames, about
15 m long. Photographs by Mary Ann Sullivan (Bluffton University) of the Flora Street side, the corner with the
museum's name and the plaza side; whichmuseum.com for the same corner.
Estimated: the parapet 10 m above Flora Street, scaled from the street door (the plaza side is a storey higher, and looks
about 6.5 m high); the frame's point 4.2 m above it, scaled from the plaza photograph; the glass roof 2 m, low because
the photograph shows only sky through the frame.

Frame: `along` runs with the long side, bearing 44.4, `out` square to it, positive to the south-east (towards the
tower); both from the west corner of the mapped outline.
"""


def draw(h):
    s = h.site(44.4, 32.7877468, -96.7999622)
    P = h.part
    A, B, W, c, top = 5.0, 64.5, 18.2, 34.8, 10.0      # the two ends, the width, the middle, the parapet
    parts = [
        P(s.box(A, B, 0, W), 0, top),
        # the low glazed roof inside the parapet
        P(s.box(A + 1.6, B - 1.6, 1.6, W - 1.6), top, top + 2, 2.0, 'hipped'),
        # the beam between the points of the two frames
        P(s.box(c - .6, c + .6, 1, W - 1), top + 3, top + 4.2),
    ]
    # the open gable frames on the two long parapets: a low block at each end, the rafters in steps
    for o0, o1 in ((0, 1.1), (W - 1.1, W)):
        for side in (-1, 1):
            parts.append(P(s.box(*sorted((c + side * 7.5, c + side * 4.2)), o0, o1), top, top + 1.5))
            for k in range(6):
                a0, a1, z = 4.2 - .7 * k, 3.5 - .7 * k, top + .45 * (k + 1)
                parts.append(P(s.box(*sorted((c + side * a0, c + side * a1)), o0, o1), z, z + 1.5))
    o = [s.box(A, B, 0, W)]
    g = [
        '.....#.....',
        '....#.#....',
        '..##...##..',
        '###########',
        '###########',
        '#...###...#',
        '#...###...#',
        '###########',
        '###########',
        '#.#.###.#.#',
    ]
    return {'o': o, 'p': parts, 'v': 134, 'g': g}
