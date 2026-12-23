"""Crow Museum of Asian Art, 2010 Flora Street, Dallas Arts District.

The museum fills the Pavilion of the Trammell Crow Center (Skidmore, Owings and Merrill, 1985): a separate two-storey
building north-west of the tower, on the Flora Street side of its plaza, rebuilt inside as galleries for the museum's
opening in December 1998. It holds the whole pavilion (galleries on both floors, a mezzanine and a skybridge under the
glass roof), not part of the tower, so it is drawn on its own; the tower and its podium are not drawn here.

Sources: OpenStreetMap (way 450893357, tagged with the museum's name, address and Wikidata Q7833157; it shares only a
wall with the tower's podium, way 1052121998), Esri World Imagery at zoom 19 (one long glazed hipped roof over the
whole building, hipped at both ends, inside a stone-coloured parapet frame, crossed by a bar about 30 m from the
Flora Street end), and Wikipedia (two floors, mezzanine, skybridge). The footprint is OpenStreetMap's, which agrees
with the aerial: a rectangle 68.5 by 18.2 m. No heights are published: walls about 9 m (two gallery floors), glass
roof rising to about 14 m, both estimated.

Frame: `along` runs with the long side, bearing 44.4 (from the south-west end towards Flora Street, NE), from the
west corner; `out` runs square to it, positive to the south-east (towards the tower).
"""


def draw(h):
    s = h.site(44.4, 32.7877468, -96.7999622)
    P = h.part
    L, W = 68.5, 18.2
    parts = [
        # two-storey stone box with its parapet frame
        P(s.box(0, L, 0, W), 0, 9.0),
        # the long glazed hipped roof inside the parapet
        P(s.box(1.6, L - 1.6, 1.6, W - 1.6), 9.0, 14.0, 5.0, 'hipped'),
        # the cross bar over the roof, about 30 m from the Flora Street end
        P(s.box(37.6, 39.0, 1.0, W - 1.0), 9.0, 11.5),
        # low entrance block at the south-west corner
        P(s.box(-2.5, 0, 12.0, 18.2), 0, 4.0),
    ]
    o = [s.ring([(0, 0), (L, 0), (L, W), (0, W)])]
    g = [
        '...........',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 134, 'g': g}
