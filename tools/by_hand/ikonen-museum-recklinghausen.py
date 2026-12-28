"""Ikonen-Museum, Recklinghausen, Kirchplatz 2a: the former Turmschule beside St Peter's church, a baroque school of 1795-98, the
museum since July 1956 (recklinghausen.de city leaflets), with a flat-roofed white and gold-clad extension holding the lift behind it.

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model. Heights are above the church
square in front: break of the mansard roof 11.1 m, ridge 15 m, extension 11.2 m with an 11.8 m edge, lift 12.9 m, skylight box
12.2 m. The square on the other side lies about 1 m lower. Photographs seen: front, both ends, the gold extension from the square
and from the lane. Estimated from them: eaves 7.8 m, size of the pediment and of the dormers. Left out: gutters, small roof vents,
the low canopy beside the extension.

Frame: h.site(10.2) at the record's pin, which stands on the building: `along` runs north with the front, `out` runs east to the
church square, so the front stands at out = 8.4.
"""


def draw(h):
    A = 10.2
    s = h.site(A)
    b, r = s.box, s.ring

    def lean(ring, low, high, to):         # a steep slope of the mansard, falling towards the bearing given
        q = h.part(r(ring), 7.6, high, high - low, 'skillion')
        q[5] = to % 360
        return q
    a0, a1, o0, o1 = -4.7, 14.6, -5.4, 8.9                    # eaves
    i0, i1, j0, j1 = -3.5, 13.4, -4.4, 7.7                    # break of the roof
    E, B = 7.8, 11.1
    P = [h.part(b(-4.2, 14.1, -5.1, 8.4), 0, 7.8),
         h.part(b(i0, i1, j0, j1), 7.8, 15, 3.9, 'hipped'),
         lean([(a0, o1), (i0, j1), (i1, j1), (a1, o1)], E, B, A + 90),
         lean([(a0, o0), (i0, j0), (i1, j0), (a1, o0)], E, B, A - 90),
         lean([(a0, o0), (a0, o1), (i0, j1), (i0, j0)], E, B, A + 180),
         lean([(a1, o0), (a1, o1), (i1, j1), (i1, j0)], E, B, A)]
    P += [h.part(b(x, x + 1.5, 6.5, 8.5), 8.3, B) for x in (-2.3, .1, 8.5, 10.9)]           # dormers of the front
    P += [h.part(b(-4.4, -2.5, -2.9, 5.2), 8.3, B), h.part(b(12.4, 14.3, -2.7, 5), 8.3, B)]  # long dormers of the ends
    ped = h.part(b(1.5, 8.6, 4.5, 9), 7.8, 10.8, 2.7, 'gabled')                            # pediment
    ped[5] = A
    P += [ped,
          h.part(r([(-1, -5.1), (-1, -10), (4.6, -9.9), (4.6, -9.5), (14.1, -9.5), (14.1, -5.1)]), 0, 11.2),    # extension
          h.part(b(-1, -.6, -10, -5.4), 11.2, 11.8),                                          # its raised edges
          h.part(b(13.7, 14.1, -9.5, -5.4), 11.2, 11.8),
          h.part(b(-.6, 13.7, -9.8, -9.4), 11.2, 11.8),
          h.part(b(1.4, 4.4, -9.6, -6.4), 11.2, 12.9),                                        # lift
          h.part(b(7.7, 10.3, -8.1, -5), 11.2, 12.2)]
    return {
        'o': [r([(-4.2, -5.1), (-1, -5.1), (-1, -10), (4.6, -9.9), (4.6, -9.5), (14.1, -9.5), (14.1, 8.4), (-4.2, 8.4)])],
        'p': P,
        'v': 310,
        'g': ['..#######..',
              '.#########.',
              '#.#.###.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#####.#####'],
    }
