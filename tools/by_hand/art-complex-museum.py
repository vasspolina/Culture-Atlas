"""Art Complex Museum, 189 Alden Street, Duxbury, Massachusetts.

Built for the Weyerhaeuser family's collection in 1971 (Richard Owen Abbott with the sculptor Ture Bengtz): one storey of
wood and glass under a laminated timber roof that rises and falls in waves along the long gallery wing. South of the
entrance the wing ends in three studio bays, each under its own curved roof that is high on the north side and falls to
the south.

Sources: OpenStreetMap way 212683705 (named for the museum) for the wall lines; Esri aerial for the three bays and the
run of the roof; photographs of the wavy front and the entrance from the museum's own site (artcomplex.org) and from the
architects of its 2019 entrance court (oudens-ello.com), and one from the forecourt (michioihara.com).
Heights are read from the photographs by a person at the entrance and by the single storey, none is published: roof
troughs 3.6, wave crests 5.8, the south bays 7 falling to 4.8, entrance link 4.2.
Estimated: three equal waves (the photographs show three crests on the long side).
Left out: the roof's deep overhang on the garden side, the entrance canopy, the tea hut in the garden.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 42.044, -70.6873)
    p = []
    a, b, c = (-22.9, -17.1), (-12.2, -27.8), (11.2, -5.4)
    d = (c[0] + a[0] - b[0], c[1] + a[1] - b[1])

    def on(p0, p1, t):
        return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)

    # gallery wing: three waves, each crest running across the wing
    for i in range(3):
        ring = [on(a, d, i / 3), on(b, c, i / 3), on(b, c, (i + 1) / 3), on(a, d, (i + 1) / 3)]
        p.append(h.part(s.ring(ring), 0, 5.8, 2.2, 'round'))
    # entrance link
    p.append(h.part(s.ring([(-7.5, -2.2), (-3.9, 6.1), (10.9, 6.1), (11.2, -5.4)]), 0, 4.2))
    # three south bays, high to the north
    for o0, o1 in ((6.1, 12.1), (12.1, 18.4), (18.4, 26.3)):
        q = h.part(s.box(-5.2, 12.6, o0, o1), 0, 7, 2.2, 'skillion')
        q[5] = 180
        p.append(q)
    o = [a, b, c, (11.2, 6.1), (12.6, 6.1), (12.6, 26.3), (-5.2, 26.3), (-5.2, 6.1), (-3.9, 6.1), (-7.5, -2.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 45, 'g': [
        '..##...##..',
        '.####.####.',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
