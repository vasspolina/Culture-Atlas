"""Thorvaldsens Museum, Bertel Thorvaldsens Plads 2, Slotsholmen, Copenhagen (M. G. Bindesbøll, 1839-48).

A closed rectangle of two-storey wings round a courtyard (Thorvaldsen's grave), raised on the walls of Christiansborg's
old carriage house. From photographs on Wikimedia Commons: the front with its five tall tapering portals and the bronze
quadriga ("Thorvaldsens museum.jpg", from the square), the canal side with the front block standing higher than the
wing ("Thoraldsens Museum.jpg") and the plain north-east end and long side ("Thorvaldsens Museum back 01.jpg"); the
OpenStreetMap node "Quadriga" fixes the front at the south-west end, beside the round pool on the square.
The footprint and the courtyard are OpenStreetMap's (67.5 m by 37.7 m; court 32.7 m by 14.8 m), which match the
photographs. No heights are published; all are estimated from the photographs against the 37.7 m front: the front block
about 15 m to the cornice, the wings about 13 m, low zinc roofs (drawn as flat steps), the quadriga about 3 m on its
plinth. The depth of the higher front block (9 m) is estimated. Christiansborg and its chapel next door are separate buildings, left out.
`along` runs from the front (south-west, along = 0) to the north-east end (67.5); `out` runs square to it, from the
canal side (out = -18.9) to the Prins Jørgens Gård side (+18.9).
"""


def draw(h):
    s = h.site(56.9, 55.676585, 12.577952)
    part = h.part
    L, W = 67.5, 18.9                 # length, half width
    c0, c1, i0, i1 = 18.4, 51.2, -7.6, 7.2   # the courtyard
    fb = 9.0                          # depth of the higher front block
    p = []

    def court(grow, base, top):
        """The wings round the courtyard as one ring, both its walls moved outward from the wing by `grow`."""
        outer = s.box(fb - 0.5, L + grow, -W - grow, W + grow)
        inner = s.ring([(c0 + grow, i0 + grow), (c0 + grow, i1 - grow), (c1 - grow, i1 - grow), (c1 - grow, i0 + grow)])
        return [[outer, inner], base, top, 0, 'flat', None, 0]
    # The wings round the courtyard: two storeys to a cornice at about 13 m, then the low zinc roof, drawn as a step
    # set in from both edges.
    p.append(court(0, 0, 12.4))
    p.append(court(0.3, 12.4, 13.0))
    p.append(court(-1.6, 13.0, 14.3))
    # The front block across the south-west end, its cornice about 2 m higher, with a low roof behind the parapet.
    p.append(part(s.box(0, fb, -W, W), 0, 14.2))
    p.append(part(s.box(-0.4, fb + 0.4, -W - 0.4, W + 0.4), 14.2, 15.0))
    p.append(part(s.box(0.8, fb - 0.8, -W + 0.8, W - 0.8), 15.0, 15.9, 0.9, 'hipped'))
    # The broad flight of steps along the front.
    p.append(part(s.box(-2.4, 0, -W + 1.5, W - 1.5), 0, 0.45))
    p.append(part(s.box(-1.2, 0, -W + 1.5, W - 1.5), 0.45, 0.9))
    # The quadriga (Victory in her chariot) on its plinth over the middle of the front.
    p.append(part(s.box(0.4, 4.4, -2.8, 2.8), 15.0, 16.4))
    p.append(part(s.box(1.0, 3.8, -2.0, 2.0), 16.4, 17.8))
    p.append(part(s.box(1.8, 3.0, -0.6, 0.6), 17.8, 19.2))
    # OpenStreetMap's outline and courtyard, as measured in this frame.
    o = [s.ring([(0, -W), (L, -W), (L, W), (0, W)]), s.ring([(c0, i0), (c0, i1), (c1, i1), (c1, i0)])]
    # Its mark: the front with its five portals and the quadriga over the middle.
    mark = ['....#.#....',
            '....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the square in front, a little from the canal side: the camera looks north-east.
    return {'o': o, 'p': p, 'v': 70, 'g': mark}
