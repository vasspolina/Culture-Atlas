"""The Rourke Art Gallery + Museum, 521 Main Avenue, Moorhead, Minnesota: the former federal courthouse and post office of 1915 (alamy.com's
caption), a brick block with a porch of six tall columns on Main Avenue.

Plan and heights: measured on the open USGS laser scans (North Dakota 2022 and the Minnesota state survey), checked against the aerial and
OpenStreetMap's outline (way 186248541), which lies about half a metre to the south-east. Metres above the pavement of Main Avenue: parapet 9.8,
roof from 9.3 up to a flat deck at 11.9, lower east end 9.5.
Scaled from a photograph square to the front (photographs: wmsm.co, exploreminnesota.com, homes.com, Concordia College): the
underside of the porch beam 7.6, column width 0.7. Estimated: the porch floor 0.8 and its steps.
Left out: chimney, railing and flagpole on the roof, cornice, windows, fire stair, garden walls, and a small lean-to at the back door that no
photograph shows.

`along` runs west with Main Avenue, `out` north to it; 0, 0 is 46.873602, -96.771273.
"""


def draw(h):
    s = h.site(270, 46.873602, -96.771273)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    a0, a1, o0, o1 = -11.6, 13.7, -8.8, 4.9
    e0, e1, u0, u1 = -11.2, 13.3, -8.4, 4.5      # foot of the roof, inside the parapet
    d0, d1, w0, w1 = -6.9, 9.0, -3.8, 0.1        # the flat deck on top

    def slope(pts, down):
        q = h.part(s.ring(pts), 9.3, 11.9, 2.6, 'skillion')
        q[5] = down
        return q

    p = [B(a0, a1, o0, o1, 0, 9.3), B(-13.8, a0, -7.6, 3.7, 0, 9.5),
         B(a0, a1, u1, o1, 9.3, 9.8), B(a0, a1, o0, u0, 9.3, 9.8), B(a0, e0, u0, u1, 9.3, 9.8), B(e1, a1, u0, u1, 9.3, 9.8),
         B(d0, d1, w0, w1, 9.3, 11.9),
         slope([(e0, u1), (e1, u1), (d1, w1), (d0, w1)], 0), slope([(e0, u0), (e1, u0), (d1, w0), (d0, w0)], 180),
         slope([(e1, u0), (e1, u1), (d1, w1), (d1, w0)], 270), slope([(e0, u0), (e0, u1), (d0, w1), (d0, w0)], 90),
         # The porch: beam and roof on six columns, floor and steps.
         B(-5.8, 9.5, o1, 7.7, 7.6, 9.8),
         B(-6.1, 9.8, o1, 7.9, 0, 0.8), B(-6.7, 10.4, o1, 8.5, 0, 0.5), B(-7.3, 11, o1, 9.1, 0, 0.25)]
    p += [h.part(s.circle(-5.35 + 2.88 * i, 7.25, 0.36, 12), 0.8, 7.6) for i in range(6)]
    return {'o': [s.ring([(a0, o0), (a0, -7.6), (-13.8, -7.6), (-13.8, 3.7), (a0, 3.7), (a0, o1), (-5.8, o1), (-5.8, 7.7), (9.5, 7.7), (9.5, o1),
                          (a1, o1), (a1, o0)])], 'p': p, 'v': 205,
            'g': ['..#######..',
                  '.#########.',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
