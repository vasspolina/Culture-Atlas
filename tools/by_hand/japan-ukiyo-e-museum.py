"""Japan Ukiyo-e Museum, Matsumoto (1982): a low bent box of plain concrete and glass standing in open fields.

By Kazuo Shinohara, enlarged in 1995 by Kuniharu Haba (Wikipedia). Outlines and heights are those of the city's 3D model
(Project PLATEAU, 2020): main block 8.2 to 8.6 m, the later wing 6.8 to 7.3 m. The sunk plant yard in the north end is placed
by two aerial pictures; the photographs of visitmatsumoto.com, japan.travel and the museum show the south and east sides, with
the recessed entrance. Estimated: the height of the recess (4.2 m), the link (6 m) and the floor of the yard (6 m).
`along` runs east (88.2 degrees), `out` runs south.
"""

def draw(h):
    s = h.site(88.2, 36.231896, 137.934615)
    w, e = (-13.1, 17.5), (9.9, 11.7)              # the ends of the south wall
    dx, dy = (e[0] - w[0]) / 23.7, (e[1] - w[1]) / 23.7

    def south(t, d):                               # t metres along the south wall from its west end, d metres into the block
        return (w[0] + dx * t + dy * d, w[1] + dy * t - dx * d)

    rest = [e, (19.1, -10.3), (11.6, -13.1), (7.8, -4), (-17, 2.3)]
    yard = [(12.1, -12.1), (17.9, -9.9), (14.2, -1.2), (8.7, -3.9)]
    porch = [south(7.4, 0), south(7.4, 3.5), south(11.4, 3.5), south(11.4, 0)]

    def pierced(ring, base, top):
        return [[s.ring(ring), s.ring(yard)], base, top, 0, '', None, 0]

    wing = [(-23, 21), (-14.8, 20.6), (-9.9, 25), (-12.8, 31.7), (-20.8, 28.2)]
    link = [(-23.4, 14.3), (-14.4, 12.3), (-13.1, 17.5), (-13.8, 20.6), (-14.8, 20.6), (-23, 21)]
    p = [
        pierced([w] + porch + rest, 0, 4.2),
        pierced([w] + rest, 4.2, 8.4),
        h.part(s.ring(yard), 0, 6),
        h.part(s.ring(wing), 0, 7.2),
        h.part(s.ring(link), 0, 6),
    ]
    mark = ['###########',
            '##.##..####',
            '#..##.###.#',
            '...##.##..#',
            '...#..#...#',
            '...#..#...#']
    return {'o': [s.ring([w] + rest), s.ring([(-23.4, 14.3), (-14.4, 12.3), (-13.1, 17.5), (-13.8, 20.6), (-9.9, 25), (-12.8, 31.7), (-20.8, 28.2), (-23, 21)])],
            'p': p, 'v': 330, 'g': mark}
