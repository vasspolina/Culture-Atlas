"""Kirishima Open-Air Museum, Yusui: the Art Hall, the one large building of a sculpture park, by Kunihiko Hayakawa (opened 2000).

A long white tube with rounded edges. Its west end is open and glazed, set back under the shell, and hangs over a slope;
the rest lies against a grass mound, with the entrance cut into the south side. From photographs of the west end and the
south side (museum.or.jp visitor report, koshikano-onsen.com, japan-experience.com) and two aerial pictures (the
Geospatial Information Authority of Japan and Esri), which agree on the plan, 79 by 23.5 m. OpenStreetMap's outline lies
about 8 m too far west, so the aerial position is used. The architect and the opening year are from museum.or.jp and
Wikipedia. The heights are estimated from the photographs: shell about 9.5 m deep, its underside 2.5 m over the lawn at
the west end, roof at 12 m. The ground is drawn flat at the level of that lawn. The low service annex at the east end was
seen only from above; its height is a guess. The sculptures are left out.
`along` runs east-south-east (107.3 degrees) with the tube, `out` runs south-south-west.
"""


def draw(h):
    s = h.site(107.3, 31.9396, 130.7787)
    w, e, n, t = -46, 32.5, -35, -11.5      # west and east ends, north and south sides
    glass, over = w + 5, w + 20             # where the glass stands, and how far the end hangs free
    p = [
        # The free end: floor, side walls and roof of the shell, its long edges rounded in steps.
        h.part(s.box(w, over, n + 1.3, t - 1.3), 2.5, 3),
        h.part(s.box(w, over, n + .4, t - .4), 3, 3.8),
        h.part(s.box(w, glass, n, n + 1), 3.8, 10.7),
        h.part(s.box(w, glass, t - 1, t), 3.8, 10.7),
        h.part(s.box(glass, over, n, t), 3.8, 10.7),
        # The part on the ground, with the entrance cut into its south side.
        h.part(s.ring([(over, n), (e, n), (e, t), (-16.5, t), (-16.5, t - 3.5), (-22, t - 3.5), (-22, t), (over, t)]), 0, 9),
        h.part(s.box(over, e, n, t), 9, 10.7),
        # The roof, over all.
        h.part(s.box(w, e, n + .4, t - .4), 10.7, 11.5),
        h.part(s.box(w, e, n + 1.3, t - 1.3), 11.5, 12),
        h.part(s.box(e, 43.5, -32, -25.5), 0, 4),
    ]
    o = s.ring([(w, n), (e, n), (e, -32), (43.5, -32), (43.5, -25.5), (e, -25.5), (e, t), (w, t)])
    mark = ['.#########.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.']
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
