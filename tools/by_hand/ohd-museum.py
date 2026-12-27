"""OHD Museum, Jalan Jenggala (Jenggolo) 14, Magelang: the black tobacco shed and the concrete passage beside it.

From a photograph of the street front and views inside the passage (Flickr), and Esri World Imagery from above. The
museum is a former tobacco store: one long shed with a low gable, its black street wall covered by Entang Wiharso's
aluminium relief, and at its north side a concrete portal that opens into a long covered passage.
The shed's length and width (44.5 x 12.5 m, to the eaves) are measured on the aerial view and agree with
OpenStreetMap's outline. The aerial view lies about 4.5 m west of OpenStreetMap's streets here; the shed is placed to
suit the streets. No height is published: eaves 6.5 m, ridge 8.1 m and portal 4.0 m are scaled from the front's width in
the photograph. The passage's length (28 m) is read from its roof and is uncertain; the relief is drawn as one shallow
panel. The museum's other, white two-storey house is not here and is not drawn.
`along` runs from the back to the street (east-southeast), `out` to the south, from the middle of the shed.
"""


def draw(h):
    s = h.site(102.2, h.pin[0] - 0.5 / 111320, h.pin[1] - 5.0 / 110370)
    part = h.part
    L, W = 22.2, 6.25
    p = [part(s.box(-L + 0.4, L - 1.0, -W + 0.6, W - 0.6), 0, 6.5),        # the walls
         part(s.box(-L, L, -W, W), 6.3, 8.1, 1.6, 'gabled'),               # the roof, its eaves standing out
         part(s.box(L - 1.0, L - 0.7, -W + 0.6, W - 0.6), 0, 0.5),         # the plinth of the street wall
         part(s.box(L - 1.0, L - 0.7, -5.4, 5.3), 1.4, 5.2)]               # the relief
    # The passage: two walls and a roof slab, open to the street through the portal.
    n0, n1, a0, a1 = -W - 4.6, -W - 0.1, -6.0, L
    p += [part(s.box(a0, a1, n0, n0 + 0.4), 0, 4.0),
          part(s.box(a0, a1, n1 - 0.4, n1), 0, 4.0),
          part(s.box(a0, a1, n0, n1), 3.5, 4.0)]
    o = [s.ring([(-L, -W), (a0, -W), (a0, n0), (L, n0), (L, W), (-L, W)])]
    # Its mark: the black gable with the pale relief across it.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.##.###.##',
            '#..#..#...#',
            '#.##.##..##',
            '###########',
            '###########']
    # Seen from the street, the portal to the right: the camera looks west-northwest.
    return {'o': o, 'p': p, 'v': 292, 'g': mark}
