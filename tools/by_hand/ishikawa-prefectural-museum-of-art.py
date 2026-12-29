"""Ishikawa Prefectural Museum of Art, Kanazawa (1983): three tall galleries under green hipped roofs behind a low porch.

The museum's page on its history gives the dates (built 1981 to 1983, storerooms added in the works of 2007 to 2008) but no
architect. The outline is OpenStreetMap's, which agrees with the city's 3D model (Project PLATEAU); the roofs are placed by the
aerial picture of Japan's mapping agency and checked against the museum's floor maps. Photographs on artagenda.jp and
museum.or.jp show the entrance side only; the sides among the trees are known from above alone. The city model gives one
height for the whole: 13.6 m at the median and 16.8 m at the top. The height of each part is estimated within that: galleries
15.8 m with eaves at 11 m, lobby 11 m, stair block 13.5 m, entrance wing 10 m with eaves at 6.8 m.
`along` runs north-east (51.5 degrees), the way the porch faces; `out` runs south-east.
"""

def draw(h):
    s = h.site(51.5, 36.56016, 136.661152)

    def hall(a0, a1, o0, o1, eave, ridge, base=0):
        """Walls under a hipped roof with a small overhang."""
        return [h.part(s.box(a0 + 0.8, a1 - 0.8, o0 + 0.8, o1 - 0.8), base, eave - 0.3),
                h.part(s.box(a0, a1, o0, o1), eave - 0.4, ridge, round(ridge - eave, 2), 'hipped')]

    p = []
    # The three galleries, with the later storerooms on the north-west one.
    p += hall(-32, -1.2, -41.5, -10.3, 11, 15.8)
    p += hall(-27, 5.2, -3.8, 30, 11, 15.8)
    p += hall(20, 44, -34.6, 12.4, 11, 15.8)
    p += hall(-32, -1.2, -55.5, -41.5, 9.5, 12)
    # The flat roofs between and beside them.
    p += [
        h.part(s.box(-37, -31.2, -41.5, -26), 0, 6),
        h.part(s.box(20, 48.5, -40.2, -10.2), 0, 6.5),
        h.part(s.box(-1.9, 20.8, -40.6, -10.3), 0, 10),
        h.part(s.box(-0.5, 20, -46.8, -40.6), 0, 5),
        h.part(s.box(-32.8, 8.5, -10.8, -3), 0, 9.5),
        h.part(s.box(8.4, 22, -15.5, -1.5), 0, 13.5),
        h.part(s.box(4.4, 20.4, -3, 27.2), 0, 11),
    ]
    # The entrance wing and the hall beyond it, under one lower roof; the porch is cut into its front.
    p += [
        h.part(s.box(0.6, 12, 27.2, 48.6), 0, 7.6),
        h.part(s.box(11, 22.5, 26.5, 60.5), 0, 6.5),
        h.part(s.box(11, 26.8, 26.5, 61.3), 5, 6.5),
        h.part(s.box(22.5, 26.8, 26.5, 30), 0, 5),
        h.part(s.box(22.5, 26.8, 57.5, 61.3), 0, 5),
        h.part(s.box(10.5, 27.6, 25.8, 62), 6.4, 10, 3.2, 'hipped'),
    ]
    for i in range(1, 6):
        o = 30 + i * 27.5 / 6
        p.append(h.part(s.box(25.4, 26.8, o - 0.6, o + 0.6), 0, 5))
    p += hall(-8, 16.9, 48, 73.5, 6.8, 10)
    o = [(-32, -55.5), (-1.2, -55.5), (-1.2, -46.8), (20, -46.8), (20, -40.2), (48.5, -40.2), (48.5, -10.2), (44, -10.2), (44, 12.4), (20.4, 12.4), (20.4, 25.8),
         (27.6, 25.8), (27.6, 62), (16.9, 62), (16.9, 73.5), (-8, 73.5), (-8, 48), (0.6, 48), (0.6, 30), (-27, 30), (-27, -3), (-32.8, -3), (-32.8, -26), (-37, -26), (-37, -41.5), (-32, -41.5)]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 262, 'g': mark}
