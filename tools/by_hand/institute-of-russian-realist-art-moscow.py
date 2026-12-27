"""Institute of Russian Realist Art (closed 2019), 7 Derbenevskaya Embankment, building 31, Moscow.

A red-brick house of the former Emil Tsindel cotton-printing works, L-shaped, with a green curb roof rounded like a vault,
a round-headed gable over the entrance and the old factory chimney standing in the inner corner of the yard.

Sources: OpenStreetMap way 56215890 (the outline, 3 storeys, "gambrel" roof, and the chimney's octagonal foot); a
photograph of the entrance corner (Afisha, 2011); Esri World Imagery, which leans and so shows the yard fronts too. The
use as the works' boiler house is from Afisha.
Measured: the outline. Heights come from the lean of the aerial picture and from the storeys in the photograph: eaves
9.6 m, roof about 14.6 m, chimney about 30 m (a few metres of doubt on the chimney). Estimated: the roof's exact curve,
the depth of the entrance gable. Plant on the roof is left out.

`along` runs up the yard front from the south corner (bearing 32); `out` is positive into the yard.
"""


def draw(h):
    c = h.site(0, 55.7232, 37.6513).at(-42.3, -15.4)
    s = h.site(32.2, c[1], c[0])
    P = h.part
    E = 9.6
    out = s.ring([(0, 0), (0, -22.6), (1.5, -22.6), (1.5, -24.4), (9.2, -24.4), (9.2, -22.8), (23.8, -22.8), (23.8, -25.2),
                  (31.4, -25.2), (31.4, -22.8), (66.5, -23.1), (67.0, -7.0), (67.0, -4.4), (68.6, -4.4), (68.6, 1.6),
                  (67.2, 1.6), (67.5, 13.6), (46.1, 13.6), (45.8, 0)])
    p = [P(out, 0, E)]
    # the two vault-like roofs, and the gable that crosses the first over the entrance
    p += [P(s.box(0, 58, -22.7, 0), E, 14.6, 5.0, 'round'), P(s.box(46, 67.2, -23.0, 13.6), E, 14.6, 5.0, 'round')]
    p += [P(s.box(22, 38, -0.2, 0.5), 0, E), P(s.box(22, 38, -17.5, 0.5), E, 14.0, 4.4, 'round')]
    # dormers by the inner corner
    p += [P(s.box(a, a + 1.3, -3.4, -0.5), E, 12.2) for a in (39.6, 42.6)]
    p.append(P(s.box(46.6, 49.6, 3.0, 4.4), E, 12.2))
    # the entrance: steps and an iron canopy
    p += [P(s.box(26.2, 33.2, 0.5, 3.4), 0, 1.0), P(s.box(26.2, 33.2, 0.5, 3.6), 4.7, 5.0),
          P(s.box(26.2, 26.6, 3.0, 3.4), 1.0, 4.7), P(s.box(32.8, 33.2, 3.0, 3.4), 1.0, 4.7)]
    # the chimney: an octagonal foot, a tapering shaft, a cap
    a, o = 43.0, 5.7
    p += [P(s.circle(a, o, 2.9, 8), 0, 7.0), P(s.circle(a, o, 3.1, 8), 7.0, 7.6)]
    for z0, z1, r in ((7.6, 13, 2.35), (13, 18.5, 2.15), (18.5, 24, 1.95), (24, 29, 1.8)):
        p.append(P(s.circle(a, o, r, 20), z0, z1))
    p.append(P(s.circle(a, o, 2.05, 20), 29, 30))
    return {
        'o': [out],
        'p': p,
        'v': 318,
        'g': ['........##.',
              '........##.',
              '........##.',
              '..###...##.',
              '.#####..##.',
              '##...#####.',
              '#.....####.',
              '###########',
              '#.#.#.####.',
              '#.#.#.#####',
              '#####.#####'],
    }
