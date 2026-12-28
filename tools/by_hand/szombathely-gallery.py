"""Szombathelyi Képtár (Szombathely Gallery), Rákóczi Ferenc utca 12, opened in 1985: a stone-faced slab 107 m long beside the Roman Iseum, its blind
upper gallery standing out over a strip of windows, a deep terrace band and an open ground floor on piers; behind it a wing, a higher stair and plant
block and a round bay in the angle.

Measured: outline from OpenStreetMap. Heights and the roofs behind from one oblique air photograph, whose camera was worked out from fifteen points of
the outline (they fit to about one pixel, or 0.1 m); the level of the ground from a street photograph solved the same way, so all heights
may be out together by about 0.5 m: roof 15.2 m, underside of the gallery 7.1 m, of its garden half 3.1 m, stair block 17.3 m, plant 19.8 m.
Estimated from photographs: terrace band (2.5 to 5.2 m), how far the lower walls stand back, number and place of the piers (they stand in shade).
Left out: the relief on the front, the garden walls and the stair to the terrace. The architect is not named in any source read.

`along` runs north-east to Rákóczi Ferenc utca (bearing 58), `out` runs away from the Iseum.
"""


def draw(h):
    s = h.site(58, 47.22810, 16.62215)
    r, b, part = s.ring, s.box, h.part
    H, L, G = 15.2, 7.1, 3.1
    p = [  # the two halves of the slab, corners cut, with a slot between them at each end
        part(r([(-54.4, -9.4), (-52.8, -11), (51.4, -11), (53, -9.4), (53, -4.0), (-54.4, -4.0)]), L, H),
        part(r([(-54.4, -1.7), (53, -1.7), (53, 3.7), (51.4, 5.2), (-52.8, 5.2), (-54.4, 3.7)]), G, H),
        part(b(-51.9, 50.5, -4.0, -1.7), G, H),
        # window wall under the gallery, terrace band, ground floor set back
        part(b(-51.0, 49.5, -8.6, -4.0), 5.2, L), part(b(-51.0, 48.5, -11.0, -4.0), 2.5, 5.2),
        part(b(-50.5, 50.0, -4.6, 4.2), 0, G), part(b(41.0, 49.5, -8.6, -4.6), 0, 5.2)]
    p += [part(b(a - 0.6, a + 0.6, -9.4, -8.2), 0, 2.5) for a in range(-46, 39, 8)]
    p += [  # wing behind, stair block, plant, box on the slab
        part(r([(-39.1, 5.2), (-21.5, 5.2), (-21.5, 26.0), (-39.4, 26.0), (-43.2, 22.2), (-43.2, 11.1), (-39.1, 11.1)]), 0, H),
        part(r([(-21.5, 5.2), (1.3, 5.2), (1.3, 11.9), (-2.8, 16.4), (-2.8, 26.0), (-21.5, 26.0)]), 0, 17.3),
        part(r([(-21.5, -4.9), (-12.0, -4.9), (-12.0, 1.6), (1.3, 1.6), (1.3, 5.2), (-21.5, 5.2)]), H, 17.3),
        part(b(-21.5, -14.0, 12.8, 26.0), 17.3, 19.8),
        part(b(21.2, 28.8, -5.0, -1.0), H, 17.3)]
    # round bay in the angle
    ring = [(1.3, 7.9), (3.2, 7.8), (4.6, 8.4), (5.8, 9.4), (6.5, 10.8), (6.7, 12.3), (6.4, 13.8), (5.3, 15.5), (4.0, 16.3), (2.5, 16.6), (-2.8, 16.5),
            (1.3, 11.9)]
    p += [part(r(ring), 0, 12.8), part(r([(1.3, 9.2), (3.0, 9.1), (4.6, 10.1), (5.4, 12.2), (4.6, 14.2), (2.6, 15.3), (-1.7, 15.2), (1.3, 11.9)]), 12.8, 14.6)]
    mark = ['...........',
            '...........',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '...........']
    o = [(-54.4, -9.4), (-52.8, -11), (51.4, -11), (53, -9.4), (53, 3.7), (51.4, 5.2), (1.3, 5.2)] + ring[:-1] + [
        (-2.8, 26.0), (-39.4, 26.0), (-43.2, 22.2), (-43.2, 11.1), (-39.1, 11.1), (-39.1, 5.2), (-52.8, 5.2), (-54.4, 3.7)]
    # The long front and the street end, as one comes along Rákóczi Ferenc utca.
    return {'o': [r(o)], 'p': p, 'v': 180, 'g': mark}
