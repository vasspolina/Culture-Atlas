"""Luang Prabang National Museum, the former Royal Palace (Haw Kham), Sisavangvong Road, Luang Prabang (built 1904 to
1909 for King Sisavang Vong, French beaux-arts plan under Lao roofs; a museum since 1976).

One tall storey on a terrace. A long front wing faces the avenue of palms, with the entrance pavilion and its gilded
pediment in the middle above a broad flight of steps; behind the pavilion the throne hall runs back under the golden
spire, added when the hall was rebuilt, to the block of the royal apartments at the rear.

Sources: OpenStreetMap (way 203194601, named, kept as the outline; Esri's aerial agrees within 2 m); six photographs
on Wikimedia Commons placed at the palace and named for it ("Haw Kham palace (August 2009)", "Haw Kham", "Haw Kham 1",
"Luang Prabang Royal Palace", "King's palace, Luang Prabang, Laos"): the front square on and from both sides, the
south-west end, the rear block from the side.
Heights are read from the photographs against the people on the steps, none is published: terrace 1.8, eaves 6.3,
ridge of the front wing 10.8, pediment 12, tip of the spire about 20 (it stands about one roof height above the ridge).
Estimated: the rear block's roofs (11 and 9.5), seen only at an angle. The ground falls behind the front wing, where
a basement of arches shows; a flat map cannot show that.

`along` runs north-east (bearing 52.2) along the front from the record's pin; `out` runs south-east, towards the road.
"""


def draw(h):
    s = h.site(52.2, 19.8922517, 102.135558)

    def B(a0, a1, o0, o1, b, t, r=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), b, t, r, shape)
        q[6] = across
        return q

    o = [(-21.9, -30.8), (-14.9, -30.8), (-15.0, -37.8), (5.6, -37.8), (5.5, -31.8), (12.3, -31.7), (12.2, -4.8),
         (5.2, -4.9), (5.2, 3.1), (22.0, 3.1), (21.9, 17.9), (-30.7, 17.9), (-30.7, 4.8), (-17.7, 4.9), (-17.7, -5.5),
         (-22.0, -5.6)]
    p = [
        B(-30.7, 21.9, 3.1, 19.5, 0, 1.8),                        # the terrace
        B(-13, 4, 19.5, 21.5, 0, 1.2), B(-13, 4, 21.5, 23.5, 0, 0.6),   # the steps
        B(-30.7, 21.9, 4.5, 16.5, 0, 10.8, 4.5, 'hipped'),        # the front wing
        B(-8.6, -0.4, 14, 19.5, 0, 12, 3, 'gabled', 1),           # the entrance pavilion
        B(-17.7, 5.2, -5.5, 4.5, 0, 11.5, 4.5, 'hipped'),         # the throne hall
        B(-6.3, -2.7, -2.3, 1.3, 11, 13.5),                       # the spire on its base
        h.part(s.circle(-4.5, -0.5, 1.6, 16), 13.5, 20, 6.5, 'cone'),
        B(-22, 12.2, -30.8, -5.5, 0, 11, 4, 'hipped'),            # the royal apartments
        B(-15, 5.5, -37.8, -30.8, 0, 9.5, 3, 'hipped'),
    ]
    return {'o': [s.ring(o)], 'p': p, 'v': 322, 'g': [
        '.....#.....',
        '.....#.....',
        '....###....',
        '....###....',
        '.#########.',
        '###########',
        '###########',
        '#.#.###.#.#',
        '###########']}
