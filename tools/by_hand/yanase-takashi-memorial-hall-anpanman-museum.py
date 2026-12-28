"""Yanase Takashi Memorial Hall (Anpanman Museum), Kami, opened 21 July 1996; the Poem and Marchen Gallery followed on 10 August 1998.

A white cube with one deep opening on its north side, filled with glass, and across the road the long two-storey gallery, the
store beside it and the low annex. Which building is which comes from the plan in the museum's own leaflet
(anpanman-museum.net); the building with a round ramp west of the cube is a hotel and is left out. Shapes are from the
museum's photographs of the cube (north), the gallery (south-west) and the annex (north). Plans are OpenStreetMap's in
size; the gallery, the store and the annex are moved about 4 m to where the aerial picture of the Geospatial Information
Authority of Japan shows them. No height is published. Estimated: the cube 17 m, from its width in the photograph (21 m); the
gallery 7.6 m, the store 6 m and the annex 5 m, from doors and shadows. The curved bridge in front and the statues are left out.
`along` runs 62 degrees (east-north-east), `out` runs 152 degrees (away from the park); the ground is drawn flat.
"""


def draw(h):
    s = h.site(62, 33.6474, 133.7842)

    def frame(a, o, e):
        """A turned frame inside the site: x along the unit vector e from (a, o), y square to it, away from the park."""
        def box(x0, x1, y0, y1):
            return s.ring([(a + x * e[0] - y * e[1], o + x * e[1] + y * e[0]) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
        return box

    a0, a1, o0, o1 = -31.5, -10.5, -61.4, -35
    g = frame(15.5, 32.3, (.965, -.261))     # the gallery: x from the road, y negative toward the store
    n = frame(-7.5, 43.3, (.967, -.255))     # the annex
    p = [
        # The cube: its body, and the frame of the great opening.
        h.part(s.box(a0, a1, o0 + 2.4, o1), 0, 17),
        h.part(s.box(a0, -25.6, o0, o0 + 2.4), 0, 17),
        h.part(s.box(-12, a1, o0, o0 + 2.4), 0, 17),
        h.part(s.box(-25.6, -12, o0, o0 + 2.4), 14.6, 17),
        # The gallery: the ground floor with its open corner by the road, the upper floor a little behind it.
        h.part(g(4.2, 40.7, -8.1, 0), 0, 3.8),
        h.part(g(0, 4.2, -8.1, -3.2), 0, 3.8),
        h.part(g(0, .5, -3.2, 0), 0, 3.8),
        h.part(g(.5, 4.2, -3.2, 0), 3.4, 3.8),
        h.part(g(.4, 40.7, -8.1, -1.2), 3.8, 7.6),
        # The store.
        h.part(g(21.3, 40.7, -29.6, -9.5), 0, 6),
        # The annex: its body and the frame round the entrance.
        h.part(n(0, 14.3, 1.8, 18.7), 0, 5),
        h.part(n(0, .5, 0, 1.8), 0, 5),
        h.part(n(13.8, 14.3, 0, 1.8), 0, 5),
        h.part(n(.5, 13.8, 0, 1.8), 4.4, 5),
    ]
    mark = ['###########',
            '###########',
            '#.......###',
            '#.#.#.#.###',
            '#.......###',
            '#.#.#.#.###',
            '#.......###',
            '#.#.#.#.###',
            '#.......###',
            '###########']
    return {'o': [s.box(a0, a1, o0, o1), g(0, 40.7, -8.1, 0), g(21.3, 40.7, -29.6, -9.5), n(0, 14.3, 0, 18.7)], 'p': p, 'v': 135, 'g': mark}
