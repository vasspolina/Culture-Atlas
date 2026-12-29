"""Hunter Museum of American Art, Chattanooga: a mansion of columns between a zinc-roofed wing with a leaf-shaped roof and a low concrete wing, on a bluff over the river.

Measured: every height and the plan come from the open USGS laser survey of 2015 (TN_27County_blk4_2015), read in this frame; it
agrees with OpenStreetMap to about a metre. Heights are above the entrance plaza on the south-west: concrete wing 8.3 m, its
river terrace 4.2 m, mansion cornice 13.3 m and roof 16.6 m, west wing 11.8 m, the crossing metal roofs up to 15 m. The bluff
falls away behind, so the lower floors seen from the river are not drawn. Estimated from photographs: how far the glass walls stand back
under the metal roofs, the depth of the portico's entablature and its six columns. Left out: the clear-topped event tent that photographs show
on the terrace, the plant on the west roof, and the opening in the front of the concrete wing.

`along` runs south-east along the bluff, `out` south-west to the plaza; the zero is 35.0558, -85.3062.
"""
import math

B = 121


def draw(h):
    s = h.site(B, 35.0558, -85.3062)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    def tilt(pts, base, low, high, da, do):
        """A roof plane falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    # concrete wing and the terrace roof along the river
    deck = [(-25, -26), (29.8, -26), (29.8, -18), (26, -18), (26, -2), (18.7, -2.5), (18.7, -7.8), (-10, -7.8), (-10, -5), (-25, -5)]
    east = [(26, -18), (57.3, -16.5), (56.5, 11.2), (31, 10.6), (31.3, -1.5), (26, -1.5)]
    add(deck, 0, 4.2)
    add(east, 0, 8.3)
    add([(42, -20), (60.4, -19.2), (60.2, -10), (57, -10), (57.3, -16.5), (42, -17.2)], 0, 4.3)
    p.append(h.part(s.circle(39, -20.6, 3.2, 20), 0, 4.6))
    add(box(-20.5, -15.5, -13.5, -7.5), 4.2, 7)

    # the mansion
    add(box(-10, 18.6, -7.8, 11.4), 0, 13.3)
    a0, a1, o0, o1 = -9.6, 17.8, -2.8, 11.2
    b0, b1, c0, c1 = -4, 13, 1.2, 7
    tilt([(a0, o0), (a1, o0), (b1, c0), (b0, c0)], 13.3, 13.35, 16.6, 0, -1)
    tilt([(a0, o1), (b0, c1), (b1, c1), (a1, o1)], 13.3, 13.35, 16.6, 0, 1)
    tilt([(a0, o0), (b0, c0), (b0, c1), (a0, o1)], 13.3, 13.35, 16.6, -1, 0)
    tilt([(a1, o0), (a1, o1), (b1, c1), (b1, c0)], 13.3, 13.35, 16.6, 1, 0)
    add(box(b0, b1, c0, c1), 13.3, 16.6)
    add(box(-14, -10, -2.3, 9.2), 0, 8.5)
    add(box(18.6, 22.4, 4.4, 10.4), 0, 8.5)
    # its round portico
    p.append(h.part(s.arc(4.3, 11.4, 0.01, 6.4, 0, 180, 18), 0, 3.4))
    for k in range(6):
        t = math.radians(9 + 162 * k / 5)
        p.append(h.part(s.circle(4.3 + 4.6 * math.cos(t), 11.4 + 4.6 * math.sin(t), .45, 10), 3.4, 11.3))
    p.append(h.part(s.arc(4.3, 11.4, 0.01, 5.2, 0, 180, 18), 11.3, 13.4))

    # west wing: the stone block, the terrace on its river side, the glass hall
    add(box(-67, -34, -5, 11.2), 0, 11.8)
    add(box(-60, -53, 11.2, 13.6), 0, 10.9)
    add([(-56.3, -16.8), (-45.5, -20.8), (-45, -9.5), (-55.5, -9.5)], 0, 5)
    add([(-43.5, -20.5), (-36, -22.3), (-25, -20.5), (-24.6, -5), (-66, -5), (-66, -8.7), (-43.5, -8.7)], 0, 10.4)
    add(box(-34, -24.6, -5, 9), 0, 8.6)
    # its metal roofs
    tilt([(-67.5, -10.3), (-44, -10.3), (-44, -4.6), (-60, -4.8), (-66.5, -6.3)], 10.4, 12.7, 14.5, 0, -1)
    tilt([(-44, -11), (-24, -22), (-23, -14), (-23.5, -6.5), (-28, -4), (-35, -3), (-44, -4.6)], 10.4, 11.2, 15, 0, -1)
    tilt([(-44.3, -26.8), (-34, -23.3), (-28.6, -21.7), (-31, -16), (-35, -11.8), (-42, -7), (-44.3, -12), (-45.6, -19)], 9.9, 10.4, 15.4, -.55, -.83)
    tilt([(-34, -3.2), (-28, -4), (-24, -5.8), (-23.8, 7), (-34, 7)], 8.6, 8.8, 11.9, 0, 1)
    tilt([(-34, 7), (-23.8, 7), (-21.8, 10), (-34, 14.2)], 8.4, 8.8, 10.8, -.45, -.9)
    add([(-24.6, -5.4), (-10, -5), (-22, 1.3), (-24.6, 1)], 0, 7.4)

    o = s.ring([(-67, -9.5), (-55.5, -9.5), (-56.3, -16.8), (-45.5, -20.8), (-36, -23), (-25, -26), (29.8, -26), (29.8, -18), (35.8, -20), (39, -23.8), (42, -20),
                (60.4, -19.2), (60.2, -10), (57, -10), (56.5, 11.2), (31, 10.6), (31.3, -1.5), (22.4, -1.5), (22.4, 10.4), (18.6, 11.4), (10.7, 11.4),
                (8.8, 15.9), (4.3, 17.8), (-.2, 15.9), (-2.1, 11.4), (-10, 11.4), (-14, 9.2), (-14, -2.9), (-22, 1.3), (-24.6, 9), (-34, 14.2), (-34, 11.2),
                (-53, 11.2), (-53, 13.6), (-60, 13.6), (-60, 11.2), (-67, 11.2)])
    return {'o': [o], 'p': p, 'v': 18, 'g': [
        '....###....',
        '...#####...',
        '...#####...',
        '...#####...',
        '...#.#.#...',
        '####.#.####',
        '####.#.####',
        '###########']}
