"""Musée Westercamp, 10 rue du Chapitre, Wissembourg (Alsace): since its move, the former sub-prefecture, once the deanery
of the abbey church that stands opposite. (The half-timbered houses at 1-3 rue du Musée are the museum's old home.)

Two storeys of sandstone and render under a tall mansard roof, a raised middle on the street, a flat-roofed addition at
the south end and two low wings round the court behind.

Sources: IGN LiDAR HD (surface less terrain) for heights; OpenStreetMap way 167267904, named for the museum, for the walls (the scan
agrees); the IGN aerial; photographs of the street front with the museum's banners (visit.alsace, dna.fr, Panoramax 16 September 2026).
Measured: cornice about 10.8, break of the mansard 15.1, ridge 19.1; middle of the front 16.4; south addition 10.7; wings
3.9 on the court to 7.1 on the outside; lean-to 2.3 to 3.3. The far end of the south wing is under trees: its length is the map's.
Left out: chimneys, windows, balconies, the small windows in the roof, the vaulted passage at the door.

`along` runs north along rue du Chapitre, `out` east towards the street and the church, from the pin at the middle of the front.
"""


def draw(h):
    s = h.site(10.2, 49.0370105, 7.9412825)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    A, B, N, S = -16.6, 15, -13.4, 0.2
    a, b, n, t = -14.9, 13.3, -11.9, -1.3
    box(A, B, N, S, 10.8)
    # the mansard: four steep faces round a core, then the upper hipped roof
    box(a, b, n, t, 15.1, 10.8)
    p.append(s.slope([(A, S), (B, S)], [(a, t), (b, t)], 10.8, 15.1))
    p.append(s.slope([(A, N), (B, N)], [(a, n), (b, n)], 10.8, 15.1))
    p.append(s.slope([(A, N), (A, S)], [(a, n), (a, t)], 10.8, 15.1))
    p.append(s.slope([(B, N), (B, S)], [(b, n), (b, t)], 10.8, 15.1))
    p.append(h.part(s.box(a, b, n, t), 15.1, 19.1, 4.0, 'hipped'))
    # the raised middle of the front, the south addition
    box(-4.7, 4.3, -2.6, 0.4, 16.4)
    box(-24.2, A, -13.2, 0.2, 10.7)
    # the two wings on the court and the lean-to, each with a single slope
    box(9.1, 14.8, -28, N, 3.9)
    p.append(s.slope([(9.1, -28), (9.1, N)], [(14.8, -28), (14.8, N)], 3.9, 7.0))
    box(-15.6, -9.7, -28, N, 3.8)
    p.append(s.slope([(-9.7, -28), (-9.7, N)], [(-15.6, -28), (-15.6, N)], 3.8, 7.2))
    box(-19, -15.6, -18.9, -13.2, 2.3)
    p.append(s.slope([(-19, -18.9), (-19, -13.2)], [(-15.6, -18.9), (-15.6, -13.2)], 2.3, 3.3))
    o = [(-24.2, S), (B, S), (B, N), (14.8, -28), (9.1, -28), (9.1, N), (-9.7, N), (-9.7, -28), (-15.6, -28), (-15.6, -18.9), (-19, -18.9), (-19, -13.2), (-24.2, -13.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 285, 'g': [
        '..#######..',
        '.#########.',
        '.###...###.',
        '####...####',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '#####.#####',
    ]}
